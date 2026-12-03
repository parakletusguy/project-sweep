from django import forms
from django.contrib import admin, messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path, reverse
from django.views.decorators.http import require_POST

from credentials.school_certificates import (
    ISSUE_PERMISSION, CertificateIssuanceError, issuance_open, issue_school_certificate,
)
from .assessment_services import AssessmentResultError
from .school_finals import (
    available_review_choices, certificate_eligible, grade_for_reconciliation, reconcile_grade, review_result,
)
from .school_releases import SchoolReleaseError, configured_releases, release_for, reviewer_allowed

from .models import (
    CourseEnrollment,
    CourseAssessmentAttempt,
    CourseProgress,
    ParaLearnLearnerIdentity,
    ParaLearnWebhookEvent,
    QuizAttempt,
    SchoolEnrollment,
    SchoolExamAttempt,
    SchoolFinalAttempt,
    SchoolFinalReview,
)


@admin.register(SchoolEnrollment)
class SchoolEnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "school", "enrolled_at")
    list_filter = ("school",)
    search_fields = ("user__username", "user__email")


@admin.register(CourseEnrollment)
class CourseEnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "via_school_enrollment", "enrolled_at")
    list_filter = ("course__school",)
    search_fields = ("user__username", "user__email")


@admin.register(CourseProgress)
class CourseProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "status", "best_score", "attempts_count", "completed_at")
    list_filter = ("status", "course__school")
    search_fields = ("user__username",)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "course", "score", "passed", "submitted_at")
    list_filter = ("passed", "course__school")
    search_fields = ("user__username",)


@admin.register(CourseAssessmentAttempt)
class CourseAssessmentAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "id", "user", "course", "provider", "status", "score", "passed",
        "provider_candidate_id", "provider_attempt_id", "created_at", "result_verified_at",
    )
    list_filter = ("provider", "status", "passed", "course__school")
    search_fields = (
        "id", "user__username", "user__email", "course__title", "provider_candidate_id",
        "provider_attempt_id", "provider_result_id",
    )
    readonly_fields = (
        "id", "launch_idempotency_key", "provider_candidate_id", "provider_attempt_id", "provider_result_id", "status", "score", "passed",
        "launch_count", "reconciliation_count", "launched_at", "result_received_at", "result_verified_at", "completed_at",
        "last_reconciled_at", "last_launch_error", "last_reconciliation_error", "result_payload", "created_at", "updated_at",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        # Provider callbacks and reconciliation services are the authority;
        # staff may inspect but must not hand-edit a verified result.
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ParaLearnWebhookEvent)
class ParaLearnWebhookEventAdmin(admin.ModelAdmin):
    list_display = ("event_id", "attempt", "received_at", "signature_verified_at", "processed_at", "has_error")
    search_fields = ("event_id", "attempt__id", "attempt__user__username")
    readonly_fields = (
        "event_id", "attempt", "payload_sha256", "payload", "received_at", "signature_verified_at", "processed_at", "processing_error",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @admin.display(boolean=True, description="Processing error")
    def has_error(self, obj):
        return bool(obj.processing_error)


@admin.register(ParaLearnLearnerIdentity)
class ParaLearnLearnerIdentityAdmin(admin.ModelAdmin):
    list_display = ("user", "external_id", "created_at")
    search_fields = ("user__username", "user__email", "external_id")
    readonly_fields = ("user", "external_id", "created_at")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(SchoolExamAttempt)
class SchoolExamAttemptAdmin(admin.ModelAdmin):
    list_display = ("user", "school", "score", "passed", "submitted_at")
    list_filter = ("passed", "school")
    search_fields = ("user__username",)


class SchoolFinalDecisionForm(forms.Form):
    kind = forms.ChoiceField(label="Decision", choices=SchoolFinalReview.Kind.choices)
    reason = forms.CharField(
        label="Reason and evidence reference", max_length=2000, widget=forms.Textarea,
        help_text="Use a rubric, moderation or appeal reference. Keep learner answers in the authorised examiner system.",
    )


class SchoolFinalCorrectionForm(forms.Form):
    event_id = forms.CharField(max_length=200, widget=forms.HiddenInput)
    reason = forms.CharField(label="Reason and evidence reference", max_length=2000, widget=forms.Textarea)


class SchoolFinalReviewInline(admin.TabularInline):
    model = SchoolFinalReview
    fields = ("kind", "actor", "reason", "source_event_id", "created_at")
    readonly_fields = fields
    extra = 0
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

    @admin.display(description="Signed event")
    def source_event_id(self, obj):
        return obj.source_event.event_id if obj.source_event_id else None


@admin.register(SchoolFinalAttempt)
class SchoolFinalAttemptAdmin(admin.ModelAdmin):
    list_display = ("id", "enrollment", "submitted_at", "graded_at", "score", "result_disputed")
    search_fields = ("id", "enrollment__user__username", "provider_attempt_id")
    inlines = (SchoolFinalReviewInline,)
    change_form_template = "admin/learning/schoolfinalattempt/change_form.html"

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def get_queryset(self, request):
        queryset = super().get_queryset(request).select_related("enrollment__user", "enrollment__school")
        if request.user.is_superuser:
            return queryset
        try:
            releases = configured_releases()
        except SchoolReleaseError:
            return queryset.none()
        school_codes = [
            code for code, release in releases.items()
            if any(reviewer_allowed(release, request.user, role) for role in ("examiners", "moderators", "issuers"))
        ]
        return queryset.filter(enrollment__school__code__in=school_codes)

    def get_urls(self):
        return [
            path("<uuid:attempt_id>/review/", self.admin_site.admin_view(self.review),
                 name="learning_schoolfinalattempt_review"),
            path("<uuid:attempt_id>/issue/", self.admin_site.admin_view(require_POST(self.issue)),
                 name="learning_schoolfinalattempt_issue"),
            *super().get_urls(),
        ]

    def review(self, request, attempt_id):
        attempt = get_object_or_404(self.get_queryset(request), pk=attempt_id)
        if not self.has_view_permission(request, attempt):
            raise PermissionDenied
        release = release_for(attempt.enrollment.school.code)
        can_mark = request.user.has_perm("learning.attest_school_final_marks") and reviewer_allowed(
            release, request.user, "examiners",
        )
        can_moderate = request.user.has_perm("learning.moderate_school_final") and reviewer_allowed(
            release, request.user, "moderators",
        )
        can_issue = request.user.has_perm(ISSUE_PERMISSION) and reviewer_allowed(release, request.user, "issuers")
        if not (can_mark or can_moderate or can_issue) or request.user.pk == attempt.enrollment.user_id:
            raise PermissionDenied
        if request.method == "POST" and not (can_mark or can_moderate):
            raise PermissionDenied
        data = request.POST if request.method == "POST" else None
        correction = grade_for_reconciliation(attempt) if attempt.result_disputed else None
        correction_form = None
        if attempt.result_disputed and can_moderate:
            correction_form = SchoolFinalCorrectionForm(data, initial={"event_id": correction.event_id if correction else ""})
            if data is not None and correction_form.is_valid():
                try:
                    reconcile_grade(attempt_id=attempt.id, reviewer=request.user, **correction_form.cleaned_data)
                except AssessmentResultError as exc:
                    correction_form.add_error(None, str(exc))
                else:
                    self.message_user(request, "Signed grade reconciled. Record new marking and independent moderation.",
                                      messages.SUCCESS)
                    return redirect("admin:learning_schoolfinalattempt_change", attempt.id)
        form = SchoolFinalDecisionForm(data)
        role_choices = [
            (kind, label) for kind, label in SchoolFinalReview.Kind.choices
            if (can_mark and kind == SchoolFinalReview.Kind.MARKED)
            or (can_moderate and kind not in {SchoolFinalReview.Kind.MARKED, SchoolFinalReview.Kind.CORRECTED})
        ]
        form.fields["kind"].choices = role_choices
        if not attempt.result_disputed and request.method == "POST" and form.is_valid():
            try:
                review_result(attempt_id=attempt.id, reviewer=request.user, **form.cleaned_data)
            except AssessmentResultError as exc:
                form.add_error(None, str(exc))
            else:
                self.message_user(request, "School final decision recorded.", messages.SUCCESS)
                return redirect("admin:learning_schoolfinalattempt_change", attempt.id)
        latest = attempt.reviews.order_by("-id").first()
        choices = available_review_choices(attempt, request.user, role_choices, latest)
        form.fields["kind"].choices = [("", "Select a decision"), *choices] if len(choices) > 1 else choices
        eligible = certificate_eligible(attempt)
        return render(request, "admin/learning/schoolfinalattempt/review.html", {
            **self.admin_site.each_context(request),
            "opts": self.model._meta,
            "title": "Review school final",
            "attempt": attempt,
            "latest_review": latest,
            "eligible": eligible,
            "form": form if choices else None,
            "decision_errors": form.errors if data is not None and not choices and not attempt.result_disputed else None,
            "correction_form": correction_form,
            "correction": correction,
            "can_issue": can_issue and eligible and issuance_open(attempt),
            "attempt_url": reverse("admin:learning_schoolfinalattempt_change", args=[attempt.id]),
        })

    def issue(self, request, attempt_id):
        attempt = get_object_or_404(self.get_queryset(request), pk=attempt_id)
        if not self.has_view_permission(request, attempt):
            raise PermissionDenied
        try:
            _, created = issue_school_certificate(attempt_id=attempt_id, actor=request.user)
        except CertificateIssuanceError as exc:
            self.message_user(request, str(exc), messages.ERROR)
        else:
            self.message_user(request, "School certificate issued." if created else "School certificate already issued.",
                              messages.SUCCESS)
        return redirect("admin:learning_schoolfinalattempt_review", attempt_id)
