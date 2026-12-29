from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.cache import never_cache

from . import generator
from .models import Badge, Certificate
from .school_certificates import FOUNDER, school_certificate_status, school_certificate_verification
from .services import get_certificate_score


@login_required
@never_cache
def my_credentials(request):
    """Where a user views and downloads all their badges and certificates."""
    badges = Badge.objects.filter(user=request.user).select_related("course", "course__school")
    certificates = list(Certificate.objects.filter(user=request.user).select_related("school"))
    for certificate in certificates:
        certificate.display_status = school_certificate_status(certificate) if certificate.school.code else "verified"

    context = {
        "badges": badges,
        "certificates": certificates,
    }
    return render(request, "credentials/credentials_list.html", context)


# --------------------------------------------------------------------------
# On-demand artwork serving.
#
# These views render the PNG/PDF directly into the HTTP response instead of
# reading a file that was saved to disk when the badge/certificate was
# awarded. That sidesteps two problems on Render (and any host with an
# ephemeral or per-instance filesystem):
#   1. A file written by one gunicorn worker/instance may not exist on the
#      instance that later handles the download request.
#   2. Anything written to local disk is wiped on every redeploy.
# Rendering is deterministic (same user + course/school always produces the
# same image) and cheap, so generating it fresh per request is simpler and
# more reliable than trying to keep a persisted copy in sync.
# --------------------------------------------------------------------------

@login_required
@never_cache
def badge_png(request, uid):
    badge = get_object_or_404(
        Badge.objects.select_related("course", "course__school"), uid=uid, user=request.user
    )
    data = generator.render_badge_png_bytes(badge.user, badge.course, is_pilot_test=badge.is_pilot_test)
    return HttpResponse(data, content_type="image/png")


@login_required
@never_cache
def badge_pdf(request, uid):
    badge = get_object_or_404(
        Badge.objects.select_related("course", "course__school"), uid=uid, user=request.user
    )
    data = generator.render_badge_pdf_bytes(badge.user, badge.course, is_pilot_test=badge.is_pilot_test)
    response = HttpResponse(data, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{badge.course.slug}-badge.pdf"'
    return response


@login_required
@never_cache
def certificate_png(request, uid):
    certificate = get_object_or_404(Certificate.objects.select_related("school"), uid=uid, user=request.user)
    data = _certificate_artwork(certificate, "png")
    return HttpResponse(data, content_type="image/png")


@login_required
@never_cache
def certificate_pdf(request, uid):
    certificate = get_object_or_404(Certificate.objects.select_related("school"), uid=uid, user=request.user)
    data = _certificate_artwork(certificate, "pdf")
    response = HttpResponse(data, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{certificate.school.slug}-certificate.pdf"'
    return response


def _certificate_artwork(certificate, file_format):
    if certificate.school.code:
        issuance, verified = school_certificate_verification(certificate)
        if not verified:
            raise Http404
        return bytes(issuance.pdf_bytes if file_format == "pdf" else issuance.png_bytes)
    renderer = generator.render_certificate_pdf_bytes if file_format == "pdf" else generator.render_certificate_png_bytes
    return renderer(
        certificate.user, certificate.school, score=get_certificate_score(certificate.user, certificate.school),
        awarded_at=certificate.awarded_at, issued_to_name=certificate.issued_to_name, credential_id=certificate.uid,
    )


@never_cache
def verify_credential(request, uid):
    """Public verification by high-entropy credential ID; never exposes accounts."""
    badge = Badge.objects.filter(uid=uid).select_related("course", "course__school").first()
    certificate = Certificate.objects.filter(uid=uid).select_related("school").first()
    credential = badge or certificate
    if credential is None or (credential.is_pilot_test and credential.user_id != request.user.pk):
        return render(request, "credentials/verify.html", {"verified": False}, status=404)
    verified = credential.status == "active"
    issuance = None
    if badge:
        title = credential.credential_title or f"{credential.course.title} completion badge"
        issuer = credential.issuer_name or credential.course.school.name
    else:
        title = credential.credential_title or f"{credential.school.name} certificate of completion"
        issuer = credential.issuer_name or credential.school.name
        if credential.school.code:
            issuance, verified = school_certificate_verification(credential)
    return render(request, "credentials/verify.html", {
        "verified": verified, "credential": credential,
        "under_review": bool(issuance and credential.status == "active" and not verified),
        "founder": FOUNDER if verified and issuance else "",
        "head_of_learning": issuance.head_of_learning_name if verified and issuance else "",
        "title": title, "issuer": issuer,
        "holder": (credential.issued_to_name or credential.user.get_full_name() or credential.user.get_username())
        if verified else "",
    })
