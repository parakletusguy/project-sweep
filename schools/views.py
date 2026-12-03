from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.http import Http404

from core.legacy_catalogue import LEGACY_SCHOOL_REDIRECTS
from .models import School
from .catalogue import successor_codes
from credentials.school_certificates import school_certificate_status
from learning.school_finals import ReviewKind, certificate_eligible, enrollment_ready
from learning.school_releases import access_for


def school_list(request):
    """Browse current schools, including planned pathways."""
    query = request.GET.get("q", "").strip()
    schools = School.objects.filter(is_active=True)

    if query:
        schools = schools.filter(
            Q(code__icontains=query) | Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(tagline__icontains=query)
        )

    enrolled_school_ids = set()
    if request.user.is_authenticated:
        enrolled_school_ids = set(
            request.user.school_enrollments.values_list("school_id", flat=True)
        )

    context = {
        "schools": schools,
        "query": query,
        "enrolled_school_ids": enrolled_school_ids,
        "open_school_count": sum(school.accepts_enrollment for school in schools),
    }
    return render(request, "schools/school_list.html", context)


def school_detail(request, slug):
    """
    Show a school's overview, its courses, the user's enrollment/progress
    state, and — once every course is complete — the certification exam.
    """
    legacy_destination = LEGACY_SCHOOL_REDIRECTS.get(slug)
    if legacy_destination:
        return redirect(legacy_destination, permanent=True)

    school = get_object_or_404(School, slug=slug)
    if not school.is_active:
        if not school.is_historical:
            raise Http404
        enrolled = request.user.is_authenticated and school.enrollments.filter(user=request.user).exists()
        if not enrolled:
            return render(request, "schools/school_transition.html", {
                "school": school,
                "successors": School.objects.filter(code__in=successor_codes(school.name), is_active=True),
            })
    courses = school.active_courses

    is_enrolled = False
    course_progress_map = {}
    completed_course_count = 0
    certificate = None
    certificate_status = None
    exam_attempt = None
    final_attempt = None
    final_review = None
    final_ready = False
    final_eligible = False
    final_appealable = False
    release = access_for(request.user, school)

    if request.user.is_authenticated:
        is_enrolled = school.enrollments.filter(user=request.user).exists()

        from learning.models import CourseProgress
        from credentials.models import Certificate
        from learning.models import SchoolExamAttempt

        enrollment = school.enrollments.filter(user=request.user).first()
        required_course_ids = list(enrollment.curriculum_requirements.values_list("course_id", flat=True)) if enrollment else []
        if enrollment:
            from courses.models import Course
            courses = Course.objects.filter(id__in=required_course_ids).order_by("order", "id")
        progresses = CourseProgress.objects.filter(user=request.user, course__in=courses)
        course_progress_map = {p.course_id: p for p in progresses}
        completed_course_count = sum(
            1 for p in course_progress_map.values() if p.status == CourseProgress.Status.COMPLETED
        )
        certificate = Certificate.objects.filter(user=request.user, school=school).first()
        if certificate:
            certificate_status = school_certificate_status(certificate) if school.code else "verified"
        exam_attempt = (
            SchoolExamAttempt.objects.filter(user=request.user, school=school)
            .order_by("-submitted_at")
            .first()
        )
        if enrollment and school.code:
            attempts = enrollment.final_attempts.order_by("-created_at")
            if release:
                final_ready = enrollment_ready(enrollment, release.curriculum)
                final_attempt = attempts.filter(provider_exam_id=release.exam_id).first()
            final_attempt = final_attempt or attempts.first()
            if final_attempt:
                final_review = final_attempt.reviews.order_by("-id").values_list("kind", flat=True).first()
                final_eligible = certificate_eligible(final_attempt)
                final_appealable = final_review == ReviewKind.APPROVED and not final_attempt.result_disputed

    all_courses_completed = bool(courses) and completed_course_count == courses.count()

    course_rows = []
    for course in courses:
        progress = course_progress_map.get(course.id)
        course_rows.append(
            {
                "course": course,
                "progress": progress,
                "is_completed": bool(progress and progress.status == "completed"),
            }
        )

    context = {
        "school": school,
        "courses": courses,
        "course_rows": course_rows,
        "is_enrolled": is_enrolled,
        "course_progress_map": course_progress_map,
        "completed_course_count": completed_course_count,
        "all_courses_completed": all_courses_completed,
        "certificate": certificate,
        "certificate_status": certificate_status,
        "exam_attempt": exam_attempt,
        "has_exam_questions": not school.code and school.exam_question_count > 0,
        "final_access": release is not None,
        "pilot_enrollment": bool(release and release.mode == "pilot"),
        "final_attempt": final_attempt,
        "final_review": final_review,
        "final_ready": final_ready,
        "final_eligible": final_eligible,
        "final_appealable": final_appealable,
    }
    return render(request, "schools/school_detail.html", context)
