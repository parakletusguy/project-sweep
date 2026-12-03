"""Fail-closed transport for ParaLearn CBT's documented external API."""

from __future__ import annotations

import hashlib
import hmac
import json
import re
from dataclasses import dataclass
from http.client import HTTPException
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from django.conf import settings
from django.urls import reverse


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


urlopen = build_opener(NoRedirects()).open


class ParaLearnError(Exception):
    """Base integration error safe to present as a generic learner message."""


class ParaLearnConfigurationError(ParaLearnError):
    """The deployment has not supplied the required workspace credentials."""


class ParaLearnRequestError(ParaLearnError):
    """The configured provider could not complete a request."""


class ParaLearnResultNotFoundError(ParaLearnRequestError):
    """ParaLearn has not created a result slip for this attempt yet."""


class ParaLearnProtocolError(ParaLearnError):
    """A provider response does not satisfy the documented CBT contract."""


@dataclass(frozen=True)
class LaunchResponse:
    provider_candidate_id: str
    launch_url: str


def launch_is_configured() -> bool:
    """Require a real workspace key before an outbound provision request."""
    return bool(
        settings.PARALEARN_API_BASE_URL
        and settings.PARALEARN_API_KEY
        and settings.PARALEARN_API_KEY_HEADER
    )


def result_reconciliation_is_configured() -> bool:
    """Polling needs the same authenticated workspace configuration as launch."""
    return launch_is_configured() and bool(settings.PARALEARN_RESULT_PATH_TEMPLATE)


def webhook_is_configured() -> bool:
    """Webhooks need only the workspace's HMAC secret and known HMAC scheme."""
    return bool(
        settings.PARALEARN_WEBHOOK_SIGNING_SECRET
        and settings.PARALEARN_WEBHOOK_SIGNATURE_HEADER
        and settings.PARALEARN_WEBHOOK_SIGNATURE_ALGORITHM == "hmac-sha256"
    )


def payload_sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def verify_webhook_signature(payload: bytes, supplied_signature: str | None) -> bool:
    """Verify ParaLearn's documented ``sha256=<HMAC>`` against raw bytes."""
    if not webhook_is_configured() or not supplied_signature:
        return False
    prefix = settings.PARALEARN_WEBHOOK_SIGNATURE_PREFIX
    if prefix and not supplied_signature.startswith(prefix):
        return False
    candidate = supplied_signature[len(prefix):] if prefix else supplied_signature
    expected = hmac.new(
        settings.PARALEARN_WEBHOOK_SIGNING_SECRET.encode("utf-8"),
        payload,
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(candidate.strip().lower(), expected)


def _pilot_route_token(exam_id: str, attempt_id: str, student_id: str) -> str:
    message = json.dumps(["sweep-pilot-v1", exam_id, attempt_id, student_id], separators=(",", ":")).encode()
    return hmac.new(settings.PARALEARN_PILOT_WEBHOOK_KEY.encode(), message, hashlib.sha256).hexdigest()


def matches_pilot_webhook_route(payload: dict) -> bool:
    """Recognise only configured pilot candidates after verification of ParaLearn's signature."""
    if not settings.PARALEARN_PILOT_WEBHOOK_URL or not settings.PARALEARN_PILOT_WEBHOOK_KEY:
        return False
    exam_id, attempt_id, student_id = (payload.get(field) for field in ("examId", "externalAttemptId", "studentId"))
    if not all(isinstance(value, str) and value for value in (exam_id, attempt_id, student_id)):
        return False
    metadata = payload.get("metadata")
    token = metadata.get("sweepPilotRoute") if isinstance(metadata, dict) else None
    return bool(
        exam_id in settings.PARALEARN_PILOT_WEBHOOK_EXAM_IDS
        and isinstance(token, str) and re.fullmatch(r"[0-9a-f]{64}", token)
        and hmac.compare_digest(token, _pilot_route_token(exam_id, attempt_id, student_id))
    )


def relay_pilot_webhook(raw_payload: bytes, headers, *, source_host: str, event_id: str, replay=False) -> bool:
    """Relay original signed bytes to the configured preview and require its acknowledgement."""
    destination = settings.PARALEARN_PILOT_WEBHOOK_URL
    try:
        target = urlsplit(destination)
        host = target.hostname or ""
        if (target.scheme != "https" or not host.endswith((".vercel.app", ".sweepacademy.org"))
                or host in {"www.sweepacademy.org", source_host}
                or target.username is not None or target.password is not None
                or target.port not in (None, 443) or target.query or target.fragment
                or target.path != reverse("paralearn_result_webhook")):
            return False
        request_headers = {key: headers[key] for key in (
            settings.PARALEARN_WEBHOOK_SIGNATURE_HEADER, settings.PARALEARN_WEBHOOK_EVENT_HEADER,
            settings.PARALEARN_WEBHOOK_EVENT_ID_HEADER, settings.PARALEARN_WEBHOOK_TIMESTAMP_HEADER,
        )}
        request_headers["Content-Type"] = "application/json"
        if settings.PARALEARN_PILOT_VERCEL_BYPASS_SECRET and host.endswith(".vercel.app"):
            request_headers["x-vercel-protection-bypass"] = settings.PARALEARN_PILOT_VERCEL_BYPASS_SECRET
        request = Request(destination, data=raw_payload, headers=request_headers, method="POST")
        reply = _pilot_acknowledgement(request, event_id)
        if reply is None:
            return False
        if replay and reply["result_applied"]:
            duplicate = _pilot_acknowledgement(request, event_id)
            return duplicate is not None and duplicate["duplicate"]
        return True
    except (HTTPException, OSError, ValueError):
        return False


def _pilot_acknowledgement(request, event_id):
    with urlopen(request, timeout=5) as response:
        reply = json.loads(response.read(4096)) if response.status == 200 else None
    if not isinstance(reply, dict) or reply.get("event_id") != event_id:
        return None
    applied, duplicate = reply.get("result_applied"), reply.get("duplicate")
    if (applied is True and duplicate is False) or (applied is False and duplicate is True):
        return reply
    return None


class ParaLearnClient:
    """Client for candidate provisioning and result-slip retrieval.

    SWEEP supplies its local attempt UUID as ParaLearn's ``externalAttemptId``
    and a persisted opaque per-attempt candidate UUID as ``studentId``. Legacy
    attempts retain their original learner UUID. The
    provider returns a hosted Candidate Gate deep link; SWEEP never constructs
    that URL or handles the candidate PIN itself.
    """

    def _require_launch_configuration(self):
        if not launch_is_configured():
            raise ParaLearnConfigurationError(
                "ParaLearn launch is disabled until SWEEP has a workspace API key in its secret manager."
            )
        parsed = urlsplit(settings.PARALEARN_API_BASE_URL)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
            raise ParaLearnConfigurationError("ParaLearn API base URL must be an absolute HTTPS URL.")

    @staticmethod
    def _absolute_url(base_url: str, path: str) -> str:
        if not path.startswith("/"):
            raise ParaLearnConfigurationError("ParaLearn endpoint paths must start with '/'.")
        return urljoin(base_url.rstrip("/") + "/", path.lstrip("/"))

    @staticmethod
    def _required_text(payload: dict[str, Any], name: str) -> str:
        value = payload.get(name)
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 2000:
            raise ParaLearnProtocolError(f"ParaLearn response is missing a valid {name}.")
        return value.strip()

    @staticmethod
    def _redirect_url(request, location):
        target = urljoin(request.full_url, location)
        source, destination = urlsplit(request.full_url), urlsplit(target)
        safe_hosts = {source.netloc.lower()}
        if source.netloc.lower() in {"pln.ng", "www.pln.ng"}:
            safe_hosts.update({"pln.ng", "www.pln.ng"})
        if destination.scheme != "https" or destination.netloc.lower() not in safe_hosts:
            raise ParaLearnProtocolError("ParaLearn redirected outside the configured HTTPS API origin.")
        return target

    def _request_json(self, method: str, path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
        self._require_launch_configuration()
        data = json.dumps(body).encode("utf-8") if body is not None else None
        request = Request(self._absolute_url(settings.PARALEARN_API_BASE_URL, path), data=data, method=method)
        request.add_header("Accept", "application/json")
        request.add_header(
            settings.PARALEARN_API_KEY_HEADER,
            f"{settings.PARALEARN_API_KEY_PREFIX}{settings.PARALEARN_API_KEY}",
        )
        if data is not None:
            request.add_header("Content-Type", "application/json")
        try:
            with urlopen(request, timeout=settings.PARALEARN_HTTP_TIMEOUT_SECONDS) as response:  # nosec B310 - configured HTTPS URL
                response_body = response.read()
        except HTTPError as exc:
            if exc.code in (301, 302, 307, 308) and exc.headers.get("Location"):
                redirect_url = self._redirect_url(request, exc.headers["Location"])
                req2 = Request(redirect_url, data=data, method=method)
                req2.add_header("Accept", "application/json")
                req2.add_header(
                    settings.PARALEARN_API_KEY_HEADER,
                    f"{settings.PARALEARN_API_KEY_PREFIX}{settings.PARALEARN_API_KEY}",
                )
                if data is not None:
                    req2.add_header("Content-Type", "application/json")
                try:
                    with urlopen(req2, timeout=settings.PARALEARN_HTTP_TIMEOUT_SECONDS) as resp2:
                        response_body = resp2.read()
                except HTTPError as exc2:
                    if method == "GET" and exc2.code == 404:
                        raise ParaLearnResultNotFoundError("ParaLearn has not published a result slip yet.") from exc2
                    raise ParaLearnRequestError(f"ParaLearn returned HTTP {exc2.code}.") from exc2
                except (URLError, TimeoutError) as exc2:
                    raise ParaLearnRequestError("ParaLearn could not be reached.") from exc2
            elif method == "GET" and exc.code == 404:
                raise ParaLearnResultNotFoundError("ParaLearn has not published a result slip yet.") from exc
            else:
                raise ParaLearnRequestError(f"ParaLearn returned HTTP {exc.code}.") from exc
        except (URLError, TimeoutError) as exc:
            raise ParaLearnRequestError("ParaLearn could not be reached.") from exc
        try:
            decoded = json.loads(response_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ParaLearnProtocolError("ParaLearn returned invalid JSON.") from exc
        if not isinstance(decoded, dict):
            raise ParaLearnProtocolError("ParaLearn returned an unexpected JSON body.")
        return decoded

    def _validate_launch_url(self, launch_url: str) -> str:
        parsed = urlsplit(launch_url)
        allowed_hosts = {host.lower() for host in settings.PARALEARN_ALLOWED_LAUNCH_HOSTS}
        if not allowed_hosts:
            allowed_hosts.add(urlsplit(settings.PARALEARN_API_BASE_URL).hostname or "")
        for host in list(allowed_hosts):
            if host.startswith("www."):
                allowed_hosts.add(host[4:])
            elif host:
                allowed_hosts.add(f"www.{host}")
        if parsed.scheme != "https" or not parsed.hostname or parsed.hostname.lower() not in allowed_hosts:
            raise ParaLearnProtocolError("ParaLearn returned a launch URL outside the configured HTTPS hosts.")
        return launch_url

    def create_launch(self, *, attempt, learner_identity) -> LaunchResponse:
        """Provision one candidate and receive ParaLearn's hosted SSO deep link."""
        return self.provision_candidate(
            exam_id=attempt.course.paralearn_assessment_id, user=attempt.user,
            attempt_id=attempt.id, student_id=attempt.provider_student_id,
            learner_id=learner_identity.external_id,
        )

    def provision_candidate(self, *, exam_id, user, attempt_id, student_id, learner_id) -> LaunchResponse:
        """Provision one course or school candidate using persisted opaque identifiers."""
        student_ref = str(student_id or learner_id)
        metadata = {
            "sweepLearnerId": str(learner_id),
            "sweepAttemptId": str(attempt_id),
            **({"sweepCandidateId": str(student_id)} if student_id else {}),
        }
        if (settings.PARALEARN_PILOT_WEBHOOK_KEY and not settings.PARALEARN_PILOT_WEBHOOK_URL
                and exam_id in settings.PARALEARN_PILOT_WEBHOOK_EXAM_IDS
                and user.get_username() in settings.PARALEARN_PILOT_WEBHOOK_LEARNERS):
            metadata["sweepPilotRoute"] = _pilot_route_token(exam_id, str(attempt_id), student_ref)
        response = self._request_json(
            "POST",
            settings.PARALEARN_CANDIDATE_PROVISION_PATH,
            {
                "examId": exam_id,
                "candidateName": user.get_full_name() or user.get_username(),
                "studentId": student_ref,
                "externalAttemptId": str(attempt_id),
                "email": user.email,
                "metadata": metadata,
            },
        )
        return LaunchResponse(
            provider_candidate_id=self._required_text(response, "id"),
            launch_url=self._validate_launch_url(self._required_text(response, "launchUrl")),
        )

    def fetch_exam(self, exam_id: str) -> dict[str, Any]:
        """Read the current exam configuration and questions through the authenticated API."""
        return self._request_json("GET", f"/exams/{quote(exam_id, safe='')}")

    def fetch_result(self, *, attempt_reference: str) -> dict[str, Any]:
        """Fetch a result slip; current ParaLearn requires its internal attempt ID."""
        if not result_reconciliation_is_configured():
            raise ParaLearnConfigurationError(
                "ParaLearn result reconciliation is disabled until workspace credentials are configured."
            )
        path = settings.PARALEARN_RESULT_PATH_TEMPLATE
        if "{attempt_reference}" in path:
            path = path.replace("{attempt_reference}", quote(attempt_reference, safe=""))
        elif "{provider_attempt_id}" in path:
            # Support this former setting name for existing deployments. Both
            # ParaLearn's internal ID and SWEEP's external UUID are accepted
            # by the documented result-slip endpoint.
            path = path.replace("{provider_attempt_id}", quote(attempt_reference, safe=""))
        else:
            raise ParaLearnConfigurationError(
                "ParaLearn result path must contain the {attempt_reference} placeholder."
            )
        return self._request_json("GET", path)

    def resolve_attempt_id(self, *, exam_id, candidate_id, external_attempt_id, student_id):
        """Resolve a missed-webhook attempt through the authenticated exam monitor.

        Current v2 monitor participants omit externalAttemptId. Join only through
        the stored provider candidate ID and its PIN, checking both opaque SWEEP
        identifiers. PINs remain transient and are never returned or persisted.
        The fetched slip must still pass the independent result identity checks.
        """
        if not candidate_id:
            raise ParaLearnResultNotFoundError("No provider candidate has been provisioned.")
        monitor = self._request_json("GET", f"/exams/{quote(exam_id, safe='')}/monitor")
        if monitor.get("examId") != exam_id:
            raise ParaLearnProtocolError("ParaLearn monitor belongs to another exam.")
        candidates, participants = monitor.get("candidates"), monitor.get("participants")
        if not isinstance(candidates, list) or not isinstance(participants, list):
            raise ParaLearnProtocolError("ParaLearn monitor has invalid collections.")
        matches = [c for c in candidates if isinstance(c, dict) and c.get("id") == candidate_id]
        if not matches:
            raise ParaLearnResultNotFoundError("Provider candidate is not yet available.")
        if len(matches) != 1:
            raise ParaLearnProtocolError("ParaLearn candidate identity is ambiguous.")
        candidate = matches[0]
        if (candidate.get("examId"), candidate.get("externalAttemptId"), candidate.get("studentId")) != (
                exam_id, external_attempt_id, student_id):
            raise ParaLearnProtocolError("ParaLearn candidate correlation does not match SWEEP.")
        pin = self._required_text(candidate, "candidatePin")
        matching_attempts = [p for p in participants if isinstance(p, dict)
                             and p.get("candidatePin") == pin and p.get("studentId") == student_id]
        if not matching_attempts:
            raise ParaLearnResultNotFoundError("Candidate has not started an attempt yet.")
        if len(matching_attempts) != 1:
            raise ParaLearnProtocolError("ParaLearn attempt identity is ambiguous.")
        return self._required_text(matching_attempts[0], "attemptId")
