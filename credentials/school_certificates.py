"""Issue a coded school's certificate from its verified, moderated examination."""

from base64 import b64decode
from binascii import Error as Base64Error
from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.urls import reverse
from PIL import Image, ImageChops, UnidentifiedImageError

from learning.school_finals import GRADED_EVENT, certificate_eligible
from learning.models import SchoolFinalAttempt, SchoolFinalReview
from learning.school_releases import access_for, reviewer_allowed

from .generator import render_signed_school_certificate
from .models import Certificate, SchoolCertificateIssuance

FOUNDER = "Prof. Mina Ogbanga"
PUBLIC_ORIGIN = "https://sweepacademy.org"
ISSUE_PERMISSION = "credentials.issue_school_certificate"


class CertificateIssuanceError(ValueError):
    """The attempt or release configuration does not permit issuance."""


@dataclass(frozen=True)
class Signatory:
    name: str
    role: str
    image: Image.Image
    digest: str


def _signatory(name, role, encoded):
    if not encoded or len(encoded) > 96_000:
        raise CertificateIssuanceError(f"A compact, approved PNG for {role} is required.")
    try:
        original = b64decode(encoded, validate=True)
        with Image.open(BytesIO(original), formats=["PNG"]) as image:
            if image.width > 1200 or image.height > 480 or getattr(image, "is_animated", False):
                raise CertificateIssuanceError(f"The approved {role} image must fit 1200 by 480 pixels.")
            rgba = image.convert("RGBA")
    except (Base64Error, UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
        raise CertificateIssuanceError(f"The approved {role} PNG could not be read.") from exc
    white = Image.new("RGBA", rgba.size, "white")
    composed = Image.alpha_composite(white, rgba).convert("RGB")
    ink = ImageChops.difference(composed, white.convert("RGB")).getbbox()
    if ink is None:
        raise CertificateIssuanceError(f"The approved {role} image is blank.")
    return Signatory(name, role, rgba.crop(ink), sha256(original).hexdigest())


def load_approved_signatories():
    version = settings.SWEEP_CERTIFICATE_SIGNATORY_VERSION
    head_name = settings.SWEEP_CERTIFICATE_HEAD_OF_LEARNING
    if not version or len(version) > 100 or not head_name or len(head_name) > 120:
        raise CertificateIssuanceError("An approved signatory version and Head of Learning name are required.")
    founder = _signatory(FOUNDER, "Founder", settings.SWEEP_CERTIFICATE_FOUNDER_SIGNATURE_PNG)
    head = _signatory(head_name, "Head of Learning", settings.SWEEP_CERTIFICATE_HEAD_SIGNATURE_PNG)
    if founder.digest == head.digest:
        raise CertificateIssuanceError("Founder and Head of Learning require separate approved signatures.")
    return version, founder, head


def issuance_open(attempt):
    enrollment = attempt.enrollment
    release = access_for(enrollment.user, enrollment.school)
    return bool(release and release.certificate_issuance_open and release.exam_id == attempt.provider_exam_id
                and release.curriculum.version == attempt.curriculum_version)


@transaction.atomic
def issue_school_certificate(*, attempt_id, actor):
    if not actor.is_active or not actor.is_staff or not actor.has_perm(ISSUE_PERMISSION):
        raise PermissionDenied("You do not have permission to issue school certificates.")
    attempt = SchoolFinalAttempt.objects.select_for_update().get(pk=attempt_id)
    enrollment = attempt.enrollment
    if actor.pk == enrollment.user_id:
        raise PermissionDenied("You cannot issue your own certificate.")
    if not issuance_open(attempt):
        raise CertificateIssuanceError("Certificate issuance is closed for this attempt.")
    if not reviewer_allowed(access_for(enrollment.user, enrollment.school), actor, "issuers"):
        raise PermissionDenied("You are not assigned to issue certificates for this school.")
    if not certificate_eligible(attempt) or not attempt.events.filter(kind=GRADED_EVENT).exists():
        raise CertificateIssuanceError("A signed passing result, independent approval and all required course passes are needed.")
    existing = SchoolCertificateIssuance.objects.select_related("certificate").defer("png_bytes", "pdf_bytes").filter(
        attempt=attempt,
    ).first()
    if existing:
        if existing.certificate.status != "active":
            raise CertificateIssuanceError("This certificate is no longer active. Staff must review its issuance record.")
        return existing.certificate, False
    latest = attempt.reviews.order_by("-id").first()
    if not latest or latest.kind not in {SchoolFinalReview.Kind.APPROVED, SchoolFinalReview.Kind.UPHELD}:
        raise CertificateIssuanceError("Independent academic approval is required.")
    version, founder, head = load_approved_signatories()
    user, school = enrollment.user, enrollment.school
    if Certificate.objects.filter(user=user, school=school).exists():
        raise CertificateIssuanceError("A certificate already exists for this learner and school. Review that record before issuing.")
    holder = (user.get_full_name() or user.get_username()).strip()
    if not holder or len(holder) > 200:
        raise CertificateIssuanceError("The learner's certificate name must have 1 to 200 characters.")
    certificate = Certificate.objects.create(
        user=user, school=school, issued_to_name=holder, issuer_name="SWEEP Academy",
        credential_title=f"{school.name} certificate of completion",
        is_pilot_test=attempt.is_pilot_test,
    )
    url = PUBLIC_ORIGIN + reverse("verify_credential", args=[certificate.uid])
    png, pdf = render_signed_school_certificate(
        holder=holder, school_name=school.name, awarded_at=certificate.awarded_at,
        verification_url=url, signatories=(founder, head), is_pilot_test=certificate.is_pilot_test,
    )
    SchoolCertificateIssuance.objects.create(
        certificate=certificate, attempt=attempt, approved_review=latest, issued_by=actor,
        signatory_version=version, head_of_learning_name=head.name, founder_signature_sha256=founder.digest,
        head_signature_sha256=head.digest, png_bytes=png, pdf_bytes=pdf,
    )
    return certificate, True


def school_certificate_verification(certificate):
    """Return (issuance, verified) without loading the certificate binaries."""
    issuance = SchoolCertificateIssuance.objects.select_related("attempt").defer("png_bytes", "pdf_bytes").filter(
        certificate=certificate,
    ).first()
    verified = bool(
        issuance and certificate.status == "active" and certificate_eligible(issuance.attempt)
    )
    return issuance, verified


def school_certificate_status(certificate):
    """Describe a coded-school certificate using its current issuance and result."""
    if certificate.status != "active":
        return certificate.status
    issuance, verified = school_certificate_verification(certificate)
    if verified:
        return "verified"
    return "under_review" if issuance else "unavailable"
