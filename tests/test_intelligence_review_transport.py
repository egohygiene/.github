# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Execute the review workflow's actual read-only transport admission code."""
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import textwrap
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/organization-intelligence-review.yml"


class ReviewTransportProfiles(unittest.TestCase):
    def admit(self, profile, *, crossed=False, private=False):
        source = WORKFLOW.read_text().split("          python - <<'PY'\n", 1)[1].split("\n          PY", 1)[0]
        source = textwrap.dedent(source)
        version = "v2" if profile == "retained-models-v2" else "v1"
        retained = profile != "static"
        archive, companion = b"synthetic static archive", b"synthetic selection archive"
        archive_sha, companion_sha = (hashlib.sha256(raw).hexdigest() for raw in (archive, companion))
        producer = "a" * 40
        artifact = {"id": 20, "expired": False,
            "name": "organization-intelligence-static-" + ("v1" if crossed else version) + "-10-1",
            "digest": "sha256:" + archive_sha, "size_in_bytes": len(archive),
            "workflow_run": {"id": 10, "head_sha": producer},
            "created_at": "2026-12-10T00:01:00Z", "expires_at": "2099-01-01T00:00:00Z"}
        receipt = {**artifact, "id": 21,
            "name": "organization-intelligence-model-selection-" + version + "-10-1",
            "digest": "sha256:" + companion_sha, "size_in_bytes": len(companion)}
        run = {"id": 10, "run_attempt": 1, "head_sha": producer, "head_branch": "main",
            "event": "workflow_dispatch", "status": "completed", "conclusion": "success",
            "path": ".github/workflows/intelligence-model-artifacts-export.yml" if retained
                else ".github/workflows/intelligence-static-export.yml",
            "head_repository": {"full_name": "egohygiene/egohygiene.io"},
            "run_started_at": "2026-12-10T00:00:00Z", "updated_at": "2026-12-10T00:02:00Z"}
        prefix = "/repos/egohygiene/egohygiene.io"
        values = {prefix: {"full_name": "egohygiene/egohygiene.io", "private": private,
                "visibility": "private" if private else "public"},
            prefix + "/actions/runs/10" + ("/attempts/1" if retained else ""): run,
            prefix + "/actions/artifacts/20": artifact, prefix + "/actions/artifacts/20/zip": archive,
            prefix + "/actions/artifacts/21": receipt, prefix + "/actions/artifacts/21/zip": companion}
        calls = []
        def provider(command, *, stdout, **kwargs):
            self.assertEqual(command[:6], ["gh", "api", "--hostname", "github.com", "--method", "GET"])
            endpoint = command[6]; calls.append(endpoint)
            value = values[endpoint]
            stdout.write(value if isinstance(value, bytes) else json.dumps(value).encode())
        environment = {"REQUESTED_RUN_ID": "10", "REQUESTED_RUN_ATTEMPT": "1",
            "REQUESTED_PRODUCER_COMMIT": producer, "REQUESTED_ARTIFACT_ID": "20",
            "REQUESTED_ARCHIVE_SHA256": archive_sha, "REQUESTED_MANIFEST_SHA256": "b" * 64,
            "PRODUCER_PROFILE": profile, "SELECTION_ARTIFACT_ID": "21" if retained else "",
            "SELECTION_ARCHIVE_SHA256": companion_sha if retained else "",
            "SELECTION_RECEIPT_SHA256": "c" * 64 if retained else ""}
        with tempfile.TemporaryDirectory() as temporary:
            prior = Path.cwd()
            try:
                os.chdir(temporary)
                with patch.dict(os.environ, environment), patch("subprocess.run", side_effect=provider), \
                        patch("resource.setrlimit"), contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(source, str(WORKFLOW), "exec"), {"__name__": "synthetic_review_transport"})
                transport = Path(".cache/organization-intelligence/transport")
                self.assertEqual((transport / "export.zip").read_bytes(), archive)
                if retained: self.assertEqual((transport / "selection.zip").read_bytes(), companion)
            finally:
                os.chdir(prior)
        return calls

    def test_original_static_retained_v1_and_independent_v2_namespaces(self):
        for profile in ("static", "retained-models", "retained-models-v2"):
            with self.subTest(profile=profile): self.admit(profile)

    def test_v2_cannot_accept_a_v1_artifact_name(self):
        with self.assertRaisesRegex(ValueError, "Organization export transport admission denied"):
            self.admit("retained-models-v2", crossed=True)

    def test_private_producer_has_only_sanitized_transport_denial(self):
        with self.assertRaisesRegex(ValueError, "Organization export transport admission denied"):
            self.admit("retained-models-v2", private=True)


if __name__ == "__main__": unittest.main()
