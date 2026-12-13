# Copyright 2026 Ego Hygiene
# SPDX-License-Identifier: MIT
"""Exact retained recovery admission; synthetic provider responses and local bytes."""
import argparse
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import os
from pathlib import Path
import tempfile
import textwrap
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("organization_recovery", ROOT / "scripts/organization_intelligence_pages.py")
PAGES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PAGES)


class RetainedRecovery(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        body = b"<!doctype html><title>Retained synthetic predecessor</title>"
        self.prior = {"schema": "egohygiene.github.organization-intelligence-pages/v1", "target": PAGES.TARGET,
            "consumer_revision": "a" * 40, "review": {}, "owners": {name: {"revision": char * 40,
                "files": {"tools/synthetic.py": "b" * 64}} for name, char in (("relay", "c"), ("hygiene", "d"))},
            "declaration_sha256": "e" * 64, "files": [
                {"path": ".nojekyll", "sha256": PAGES.digest(b""), "size_bytes": 0},
                {"path": "index.html", "sha256": PAGES.digest(body), "size_bytes": len(body)}],
            "routes": [{"path": "/", "canonical_path": "/", "file": "index.html", "id": "home"}],
            "export_as_of": "2026-12-01T00:00:00Z", "acquisition": "github-read-only"}
        self.raw = PAGES.encoded(self.prior)
        self.record = PAGES.encoded({"state": "retained-prior-site", "prior_publication_sha256": PAGES.digest(self.raw)})
        self.files = {"site/" + PAGES.PUBLICATION: self.raw, "site/.nojekyll": b"", "site/index.html": body,
            "recovery.json": self.record}
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, raw in self.files.items(): archive.writestr(name, raw)
        self.archive = stream.getvalue()
        self.selected = {"run_id": 1, "run_attempt": 1, "controller_revision": "f" * 40, "artifact_id": 2,
            "archive_sha256": PAGES.digest(self.archive), "prior_publication_sha256": PAGES.digest(self.raw),
            "prior_consumer_revision": self.prior["consumer_revision"], "recovery_record_sha256": PAGES.digest(self.record),
            "site_inventory_sha256": PAGES.digest(PAGES.encoded(self.prior["files"])), "site_file_count": 3}
        self.plan = {"schema": "egohygiene.github.organization-intelligence-recovery-selection/v1", "target": PAGES.TARGET,
            "operation": "restore", "assessment_at": "2026-12-10T00:00:00Z", "current_selection_sha256": "1" * 64,
            "recovery": self.selected}

    def write_plan(self, value=None):
        path = self.root / "recovery-selection.json"
        raw = PAGES.encoded(self.plan if value is None else value); path.write_bytes(raw)
        return path, PAGES.digest(raw)

    def test_exact_old_publication_metadata_and_every_byte_survive_preparation(self):
        result = PAGES.restored_site(self.root / "prepared", self.files, {"site"}, self.selected)
        self.assertEqual(result, self.prior)
        self.assertEqual((self.root / "prepared/publication.json").read_bytes(), self.raw)
        self.assertEqual((self.root / "prepared/site" / PAGES.PUBLICATION).read_bytes(), self.raw)
        args = argparse.Namespace(site=str(self.root / "prepared/site"), publication_sha256=PAGES.digest(self.raw),
            consumer_revision=self.prior["consumer_revision"])
        self.assertEqual(PAGES.checked_site(args), self.prior)
        args.consumer_revision = "f" * 40
        with self.assertRaises(ValueError): PAGES.checked_site(args)

    def test_closed_selector_current_binding_and_operation_separation(self):
        path, checksum = self.write_plan()
        with patch.object(PAGES, "ROOT", self.root):
            self.assertEqual(PAGES.recovery_selection(path, checksum, "1" * 64), self.plan)
            with self.assertRaises(ValueError): PAGES.recovery_selection(path, checksum, "2" * 64)
        for change in ("extra", "future", "target", "source", "count"):
            value = copy.deepcopy(self.plan)
            if change == "extra": value["authority"] = "invented"
            if change == "future": value["assessment_at"] = "2099-01-01T00:00:00Z"
            if change == "target": value["target"] = {"origin": "https://example.invalid", "base_path": "/"}
            if change == "source": value["recovery"]["controller_revision"] = "main"
            if change == "count": value["recovery"]["site_file_count"] = True
            path, checksum = self.write_plan(value)
            with self.subTest(change=change), patch.object(PAGES, "ROOT", self.root), self.assertRaises(ValueError):
                PAGES.recovery_selection(path, checksum, "1" * 64)
        args = argparse.Namespace(operation="publish", recovery_selection_sha256="3" * 64)
        with self.assertRaises(ValueError): PAGES.operation(args)
        args.recovery_selection_sha256 = ""
        self.assertIsNone(PAGES.operation(args))

    def test_crossed_prior_hash_revision_record_inventory_count_or_missing_file_denied(self):
        for field in ("prior_publication_sha256", "prior_consumer_revision", "recovery_record_sha256",
                "site_inventory_sha256", "site_file_count"):
            value = dict(self.selected); value[field] = 4 if field == "site_file_count" else "0" * (40 if field.endswith("revision") else 64)
            with self.subTest(field=field), self.assertRaises(ValueError):
                PAGES.restored_site(self.root / field, self.files, {"site"}, value)
            self.assertFalse((self.root / field).exists())
        for change in ("missing", "extra", "drift", "directory", "first"):
            files = dict(self.files); directories = {"site"}
            if change == "missing": del files["site/index.html"]
            if change == "extra": files["site/unreviewed.js"] = b"forbidden"
            if change == "drift": files["site/index.html"] += b"changed"
            if change == "directory": directories.add("unreviewed")
            if change == "first": files["recovery.json"] = PAGES.encoded({"state": "first-deployment", "prior_publication_sha256": None})
            with self.subTest(change=change), self.assertRaises(ValueError):
                PAGES.restored_site(self.root / change, files, directories, self.selected)
            self.assertFalse((self.root / change).exists())

    def test_case_collisions_control_files_and_local_unverified_metadata_are_denied(self):
        for change in ("case", "cname", "local", "owner"):
            prior = copy.deepcopy(self.prior); files = dict(self.files)
            if change in {"case", "cname"}:
                name = "INDEX.HTML" if change == "case" else "CNAME"
                prior["files"].append({"path": name, "sha256": PAGES.digest(b""), "size_bytes": 0})
                files["site/" + name] = b""
            if change == "local": prior["acquisition"] = "local-unverified"
            if change == "owner": prior["owners"]["relay"]["revision"] = "main"
            raw = PAGES.encoded(prior); record = PAGES.encoded({"state": "retained-prior-site", "prior_publication_sha256": PAGES.digest(raw)})
            files.update({"site/" + PAGES.PUBLICATION: raw, "recovery.json": record})
            selected = {**self.selected, "prior_publication_sha256": PAGES.digest(raw), "recovery_record_sha256": PAGES.digest(record),
                "site_inventory_sha256": PAGES.digest(PAGES.encoded(prior["files"])), "site_file_count": len(prior["files"]) + 1}
            with self.subTest(change=change), self.assertRaises(ValueError):
                PAGES.restored_site(self.root / change, files, {"site"}, selected)
            self.assertFalse((self.root / change).exists())

    def provider(self, mutate=None):
        prefix = "/repos/egohygiene/.github"
        values = {prefix: {"full_name": "egohygiene/.github", "private": False, "visibility": "public", "default_branch": "main"},
            prefix + "/actions/runs/1/attempts/1": {"id": 1, "run_attempt": 1, "head_sha": "f" * 40, "head_branch": "main",
                "head_repository": {"full_name": "egohygiene/.github"}, "event": "workflow_dispatch", "status": "completed",
                "conclusion": "success", "path": ".github/workflows/organization-intelligence-pages.yml",
                "run_started_at": "2026-12-10T00:00:00Z", "updated_at": "2026-12-10T00:02:00Z"},
            prefix + "/actions/artifacts/2": {"id": 2, "expired": False, "name": "organization-intelligence-pages-recovery-1-1",
                "digest": "sha256:" + PAGES.digest(self.archive), "workflow_run": {"id": 1, "head_sha": "f" * 40},
                "size_in_bytes": len(self.archive), "created_at": "2026-12-10T00:01:00Z", "expires_at": "2099-01-01T00:00:00Z"},
            prefix + "/actions/artifacts/2/zip": self.archive}
        steps = []
        for index, name in enumerate(("Recheck every file at the deployment boundary", "Require the exact GitHub project target",
                "Capture and verify the prior site before deployment", "Retain the recovery point before deployment")):
            steps.append({"name": name, "number": index + 1, "status": "completed", "conclusion": "success",
                "started_at": f"2026-12-10T00:00:{index * 10:02d}Z",
                "completed_at": "2026-12-10T00:01:00Z" if index == 3 else f"2026-12-10T00:00:{index * 10 + 5:02d}Z"})
        values[prefix + "/actions/runs/1/attempts/1/jobs?per_page=100"] = {"total_count": 1, "jobs": [
            {"name": "deploy", "run_id": 1, "run_attempt": 1, "head_sha": "f" * 40,
                "status": "completed", "conclusion": "success", "steps": steps}]}
        if mutate: mutate(values, prefix)
        def request(command, *, stdout, **kwargs):
            self.assertEqual(command[:6], ["gh", "api", "--hostname", "github.com", "--method", "GET"])
            value = values[command[6]]
            stdout.write(value if isinstance(value, bytes) else PAGES.encoded(value))
        return request

    def test_authenticated_same_repository_run_artifact_and_raw_archive(self):
        output = self.root / "authenticated"; output.mkdir()
        with patch.object(PAGES.subprocess, "run", side_effect=self.provider()):
            path = PAGES.acquire_recovery(output, self.selected)
        self.assertEqual(path.read_bytes(), self.archive)

    def test_failed_or_cancelled_run_needs_successful_exact_predeployment_steps(self):
        for conclusion in ("failure", "cancelled"):
            def completed(values, prefix):
                values[prefix + "/actions/runs/1/attempts/1"]["conclusion"] = conclusion
                values[prefix + "/actions/runs/1/attempts/1/jobs?per_page=100"]["jobs"][0]["conclusion"] = conclusion
            output = self.root / conclusion; output.mkdir()
            with patch.object(PAGES.subprocess, "run", side_effect=self.provider(completed)):
                PAGES.acquire_recovery(output, self.selected)
            self.assertEqual(json.loads((output / "recovery-acquisition.json").read_bytes())["run_conclusion"], conclusion)
        for field, replacement in (("run_attempt", 2), ("head_sha", "0" * 40), ("name", "unrelated")):
            def wrong_job(values, prefix): values[prefix + "/actions/runs/1/attempts/1/jobs?per_page=100"]["jobs"][0][field] = replacement
            output = self.root / field; output.mkdir()
            with self.subTest(field=field), patch.object(PAGES.subprocess, "run", side_effect=self.provider(wrong_job)), self.assertRaises(ValueError):
                PAGES.acquire_recovery(output, self.selected)
        for index in range(4):
            def unsuccessful_step(values, prefix):
                values[prefix + "/actions/runs/1/attempts/1"]["conclusion"] = "failure"
                values[prefix + "/actions/runs/1/attempts/1/jobs?per_page=100"]["jobs"][0]["steps"][index]["conclusion"] = "cancelled"
            output = self.root / ("step" + str(index)); output.mkdir()
            with self.subTest(step=index), patch.object(PAGES.subprocess, "run", side_effect=self.provider(unsuccessful_step)), self.assertRaises(ValueError):
                PAGES.acquire_recovery(output, self.selected)

    def test_recovery_cli_state_and_config_match_the_existing_private_normal_profile(self):
        output = self.root / "private-cli"; output.mkdir()
        request = self.provider()
        seen = []
        def scoped(command, **kwargs):
            environment = kwargs["env"]; seen.append(dict(environment))
            for name, child in (("GH_CONFIG_DIR", "gh-config"), ("XDG_STATE_HOME", "gh-state")):
                path = Path(environment[name])
                self.assertTrue(path.is_absolute())
                self.assertEqual(path, output / child)
                self.assertNotEqual(path, ROOT)
                self.assertNotIn(ROOT, path.parents)
            self.assertNotIn("HOME", environment)
            self.assertNotIn("GITHUB_TOKEN", environment)
            self.assertNotIn("PRIVATE_UNRELATED_CREDENTIAL", environment)
            self.assertEqual(environment["GH_TOKEN"], "synthetic-current-token")
            self.assertEqual(environment["GH_HOST"], "github.com")
            self.assertEqual(environment["GH_PROMPT_DISABLED"], "1")
            self.assertEqual(environment["GH_PAGER"], "cat")
            self.assertEqual(environment["LANG"], "C.UTF-8")
            self.assertEqual(environment["HTTPS_PROXY"], "http://proxy.example.invalid")
            self.assertEqual(environment["SSL_CERT_FILE"], "/synthetic/ca.pem")
            return request(command, **kwargs)
        with patch.dict(os.environ, {"GH_TOKEN": "synthetic-current-token", "GITHUB_TOKEN": "not-forwarded",
                "HOME": "/synthetic/home", "PRIVATE_UNRELATED_CREDENTIAL": "not-forwarded",
                "HTTPS_PROXY": "http://proxy.example.invalid", "SSL_CERT_FILE": "/synthetic/ca.pem"}), \
                patch.object(PAGES.subprocess, "run", side_effect=scoped):
            PAGES.acquire_recovery(output, self.selected)
        self.assertEqual(len(seen), 5)
        self.assertTrue(all(value == seen[0] for value in seen))

    def test_provider_source_attempt_lifetime_namespace_or_digest_cannot_cross(self):
        cases = [("repo", "private", True), ("run", "head_sha", "0" * 40), ("run", "run_attempt", 2),
            ("run", "path", ".github/workflows/unrelated.yml"), ("run", "conclusion", "timed_out"),
            ("artifact", "expired", True), ("artifact", "expires_at", "2000-01-01T00:00:00Z"),
            ("artifact", "created_at", "2099-01-01T00:00:00Z"), ("artifact", "name", "unrelated"),
            ("artifact", "size_in_bytes", len(self.archive) + 1), ("artifact", "digest", "sha256:" + "0" * 64)]
        for index, (kind, field, replacement) in enumerate(cases):
            def change(values, prefix):
                endpoint = prefix + ({"repo": "", "run": "/actions/runs/1/attempts/1", "artifact": "/actions/artifacts/2"}[kind])
                values[endpoint][field] = replacement
            output = self.root / str(index); output.mkdir()
            with self.subTest(kind=kind, field=field), patch.object(PAGES.subprocess, "run", side_effect=self.provider(change)), self.assertRaises(ValueError):
                PAGES.acquire_recovery(output, self.selected)
            self.assertFalse((output / "site").exists())
        output = self.root / "archive"; output.mkdir()
        def changed_archive(values, prefix): values[prefix + "/actions/artifacts/2/zip"] = b"changed archive"
        with patch.object(PAGES.subprocess, "run", side_effect=self.provider(changed_archive)), self.assertRaises(ValueError):
            PAGES.acquire_recovery(output, self.selected)


class RecoveryAdmissionDiagnostics(unittest.TestCase):
    def setUp(self):
        self.fixture = RetainedRecovery()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)

    def test_failed_transport_reports_only_closed_request_phase_and_http_status(self):
        prefix = "/repos/egohygiene/.github"
        cases = [(prefix, "recovery-repository-transport"),
            (prefix + "/actions/runs/1/attempts/1", "recovery-run-transport"),
            (prefix + "/actions/runs/1/attempts/1/jobs?per_page=100", "recovery-jobs-transport"),
            (prefix + "/actions/artifacts/2", "recovery-artifact-transport"),
            (prefix + "/actions/artifacts/2/zip", "recovery-archive-transport")]
        for index, (endpoint, phase) in enumerate(cases):
            original = self.fixture.provider()
            def failed(command, **kwargs):
                if command[6] == endpoint:
                    kwargs["stderr"].write(b"gh: PROTECTED_DIAGNOSTIC_CANARY path=/private/cache signed-url=hidden (HTTP 403)\n")
                    raise subprocess.CalledProcessError(1, command)
                return original(command, **kwargs)
            output = self.fixture.root / ("diagnostic" + str(index)); output.mkdir()
            with self.subTest(phase=phase), patch.object(PAGES, "_restore_phase", "current-selection"), \
                    patch.object(PAGES.subprocess, "run", side_effect=failed):
                with self.assertRaises(PAGES.RecoveryTransportFailure) as caught:
                    PAGES.acquire_recovery(output, self.fixture.selected)
                diagnostic = PAGES.restore_diagnostic(caught.exception)
            self.assertEqual(diagnostic, {"phase": phase, "failure": "transport-http", "http_status": 403, "exit_code": 1})
            self.assertNotIn("PROTECTED", json.dumps(diagnostic))
            self.assertNotIn("private", json.dumps(diagnostic))
            self.assertFalse((output / "site").exists())

    def test_stderr_status_scan_is_bounded_and_unknown_failure_has_no_payload(self):
        def failed(command, **kwargs):
            kwargs["stderr"].write(b"X" * 8192 + b"(HTTP 404) PRIVATE_MARKER")
            raise subprocess.CalledProcessError(17, ["PRIVATE_MARKER"])
        output = self.fixture.root / "bounded"; output.mkdir()
        with patch.object(PAGES, "_restore_phase", "current-selection"), patch.object(PAGES.subprocess, "run", side_effect=failed):
            with self.assertRaises(PAGES.RecoveryTransportFailure) as caught:
                PAGES.acquire_recovery(output, self.fixture.selected)
            diagnostic = PAGES.restore_diagnostic(caught.exception)
        self.assertEqual(diagnostic, {"phase": "recovery-repository-transport", "failure": "transport-exit", "exit_code": 17})
        with patch.object(PAGES, "_restore_phase", "relay-owner"):
            self.assertEqual(PAGES.restore_diagnostic(ValueError("PRIVATE_MARKER")), {"phase": "relay-owner", "failure": "admission-rejected"})
            self.assertEqual(PAGES.restore_diagnostic(OSError("PRIVATE_MARKER")), {"phase": "relay-owner", "failure": "local-io-unavailable"})

    def test_actual_cli_emits_sanitized_restore_phase_and_preserves_normal_generic_denial(self):
        arguments = ["pages", "prepare", "--selection", "PRIVATE_PATH", "--selection-sha256", "0" * 64,
            "--relay-source", "PRIVATE_PATH", "--hygiene-source", "PRIVATE_PATH", "--output", "PRIVATE_PATH"]
        def owner_denied(args, owners):
            PAGES.restore_stage("relay-owner")
            raise ValueError("PRIVATE_DIAGNOSTIC_CANARY")
        for operation in ("restore", "publish"):
            output = io.StringIO()
            with self.subTest(operation=operation), patch.object(PAGES, "_restore_phase", None), \
                    patch.object(sys, "argv", arguments + ["--operation", operation]), \
                    patch.object(PAGES, "prepare_with_owners", side_effect=owner_denied), contextlib.redirect_stderr(output):
                self.assertEqual(PAGES.main(), 1)
            lines = output.getvalue().splitlines()
            self.assertEqual(lines[0], PAGES.DENIED)
            self.assertEqual(len(lines), 2 if operation == "restore" else 1)
            if operation == "restore":
                diagnostic = json.loads(lines[1].removeprefix("Restore admission diagnostic: "))
                self.assertEqual(diagnostic, {"phase": "relay-owner", "failure": "admission-rejected"})
            self.assertNotIn("PRIVATE", output.getvalue())


class RecoverySchedulingCondition(unittest.TestCase):
    def test_skipped_ancestor_prerequisite_uses_cancellable_status_condition(self):
        workflow = (ROOT / ".github/workflows/organization-intelligence-recovery-scheduling.yml").read_text()
        prerequisite = workflow.split("\n  select_operation:\n", 1)[1].split("\n  guarded_downstream:\n", 1)[0]
        self.assertTrue(prerequisite.startswith("    needs: skipped_ancestor\n"))
        # An explicit status function permits the skipped-ancestor fixture;
        # !cancelled() also becomes false when cancellation is reevaluated.
        self.assertIn("\n    if: ${{ !cancelled() }}\n", prerequisite)
        self.assertNotIn("always()", prerequisite)

    def test_actual_fixture_denial_block_limits_cancelled_result_to_cancel_case(self):
        workflow = (ROOT / ".github/workflows/organization-intelligence-recovery-scheduling.yml").read_text()
        block = workflow.split("\n  denial_evidence:\n", 1)[1]
        source = textwrap.dedent(block.split("          python3 - <<'PY'\n", 1)[1].split("\n          PY", 1)[0])

        def execute(event, scenario, allowed, selected, downstream):
            environment = {"FIXTURE_EVENT": event, "FIXTURE_SCENARIO": scenario,
                "FIXTURE_ALLOWED": allowed, "ANCESTOR_RESULT": "skipped",
                "SELECT_RESULT": selected, "DOWNSTREAM_RESULT": downstream}
            with patch.dict(os.environ, environment), contextlib.redirect_stdout(io.StringIO()):
                exec(compile(source, "recovery-fixture-denial", "exec"), {})

        for downstream in ("skipped", "cancelled"):
            execute("workflow_dispatch", "cancel", "true", "cancelled", downstream)
        for arguments in (("workflow_dispatch", "success", "true", "success", "success"),
                ("workflow_dispatch", "failure", "true", "failure", "skipped"),
                ("pull_request", "success", "", "success", "skipped"),
                ("workflow_dispatch", "success", "false", "success", "skipped")):
            execute(*arguments)
        for arguments in (("workflow_dispatch", "cancel", "true", "failure", "cancelled"),
                ("workflow_dispatch", "cancel", "true", "cancelled", "success"),
                ("workflow_dispatch", "failure", "true", "failure", "cancelled"),
                ("pull_request", "success", "", "success", "cancelled"),
                ("workflow_dispatch", "success", "false", "success", "cancelled")):
            with self.subTest(arguments=arguments), self.assertRaises(AssertionError):
                execute(*arguments)


if __name__ == "__main__": unittest.main()
