#!/usr/bin/env python3
"""Repository-owned Pages handoff for an unchanged, owner-verified export.

Relay owns static export validation; Hygiene owns surface declarations. This
adapter selects their exact sources, authenticates a retained review artifact,
and owns this repository's publication/recovery boundary only.
"""
from __future__ import annotations

import argparse
from contextlib import ExitStack, contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import tempfile
import tempfile
import types
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]
TARGET = {"origin": "https://egohygiene.github.io", "base_path": "/.github/"}
PUBLICATION = "organization-intelligence-publication.json"
MAXIMUM = 80 * 1024 * 1024
HEX40 = re.compile(r"[a-f0-9]{40}")
HEX64 = re.compile(r"[a-f0-9]{64}")
DENIED = "Organization Intelligence Pages admission denied"


RESTORE_PHASES = frozenset({
    "current-selection", "restore-selection", "navigation", "controller", "output-path",
    "relay-owner", "hygiene-owner", "declaration", "recovery-repository-transport",
    "recovery-repository-admission", "recovery-run-transport", "recovery-run-admission",
    "recovery-jobs-transport", "recovery-jobs-admission", "recovery-job-admission",
    "recovery-step-admission", "recovery-artifact-transport", "recovery-artifact-admission",
    "recovery-lifetime-admission", "recovery-archive-transport", "recovery-archive-admission",
    "recovery-archive-digest", "recovery-archive-structure", "prior-metadata-admission",
    "prior-owners-admission", "recovery-inventory-admission", "recovery-site-bytes",
    "write-restore-handoff", "controller-stability",
})
_restore_phase = None


def restore_stage(phase):
    global _restore_phase
    if _restore_phase is not None:
        require(phase in RESTORE_PHASES)
        _restore_phase = phase


class RecoveryTransportFailure(ValueError):
    def __init__(self, failure, *, http_status=None, exit_code=None):
        super().__init__(DENIED)
        self.failure = failure
        self.http_status = http_status
        self.exit_code = exit_code


def restore_diagnostic(error):
    """Only closed source-owned categories and bounded numeric status escape."""
    require(_restore_phase in RESTORE_PHASES)
    value = {"phase": _restore_phase, "failure": "admission-rejected" if isinstance(error, ValueError)
             else "local-io-unavailable" if isinstance(error, OSError) else "internal-error"}
    if isinstance(error, RecoveryTransportFailure):
        require(error.failure in {"transport-http", "transport-exit", "transport-timeout"})
        value["failure"] = error.failure
        if type(error.http_status) is int and 100 <= error.http_status <= 599:
            value["http_status"] = error.http_status
        if type(error.exit_code) is int and -255 <= error.exit_code <= 255:
            value["exit_code"] = error.exit_code
    return value


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, response, code, message, headers, destination):
        return None


def urlopen(request, *, timeout):
    return build_opener(NoRedirect()).open(request, timeout=timeout)


def require(value):
    if not value:
        raise ValueError(DENIED)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()


def document(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result)
            result[key] = value
        return result
    return json.loads(raw.decode("utf-8", errors="strict"), object_pairs_hook=pairs,
                      parse_constant=lambda _: require(False))


def closed(value, keys):
    require(type(value) is dict and set(value) == set(keys))
    return value


def local(value):
    path = Path(value).absolute()
    require(".." not in path.parts and ".git" not in path.parts
            and all(not part.is_symlink() for part in (path, *path.parents)))
    return path


def relative(value):
    require(type(value) is str and re.fullmatch(r"[A-Za-z0-9_.-][A-Za-z0-9._/-]{0,239}", value)
            and all(part not in {"", ".", "..", ".git"} for part in value.split("/")))
    return value


def read(path, maximum=1024 * 1024):
    path = local(path)
    require(path.is_file() and 0 < path.stat().st_size <= maximum)
    raw = path.read_bytes()
    require(0 < len(raw) <= maximum)
    return raw


def write(path, raw):
    path = local(path)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with path.open("xb") as target:
        target.write(raw)
    path.chmod(0o600)


def instant(value):
    require(type(value) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,7})?Z", value))
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def source_revision(source):
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=source, timeout=10, text=True).strip()
    require(HEX40.fullmatch(head) and not subprocess.check_output(
        ["git", "--no-optional-locks", "status", "--porcelain", "--untracked-files=all"], cwd=source, timeout=10))
    return head


@contextmanager
def owner_source(path, selected, module_name, entry):
    """Execute the retained checked bytes with their exact resource snapshot."""
    path = local(path)
    require(source_revision(path) == selected["revision"])
    require(type(selected["files"]) is dict and selected["files"])
    retained = {}
    for name, expected in selected["files"].items():
        raw = read(path / relative(name), MAXIMUM)
        require(HEX64.fullmatch(expected) and digest(raw) == expected)
        retained[name] = raw
    require(entry in retained)
    with tempfile.TemporaryDirectory(prefix="organization-pages-owner-") as temporary:
        snapshot = Path(temporary)
        for name, raw in retained.items():
            write(snapshot / name, raw)
        # Native helpers import other selected helpers. A fresh private tree
        # excludes caller bytecode; clear only the selected helper module names
        # while the owner runs, then restore the caller's import state.
        names = {module_name, *(Path(name).stem for name in retained if name.endswith(".py"))}
        prior_modules = {name: sys.modules[name] for name in names if name in sys.modules}
        prior_path = list(sys.path)
        for name in names:
            sys.modules.pop(name, None)
        module = types.ModuleType(module_name)
        module.__file__ = str(snapshot / entry)
        sys.modules[module_name] = module
        sys.path.insert(0, str(snapshot / "tools"))
        try:
            exec(compile(retained[entry], module.__file__, "exec"), module.__dict__)
            yield module, snapshot
        finally:
            sys.path[:] = prior_path
            for name in names:
                sys.modules.pop(name, None)
            sys.modules.update(prior_modules)


def selection(path, expected):
    path = local(path)
    require(ROOT in path.parents and HEX64.fullmatch(expected))
    raw = read(path, 65536)
    require(digest(raw) == expected)
    value = document(raw)
    required = {"schema", "target", "review", "owners", "declaration", "assessment_at"}
    require(type(value) is dict and required <= set(value) <= required | {"navigation"})
    require(value["schema"] == "egohygiene.github.organization-intelligence-pages-selection/v1"
            and value["target"] == TARGET and instant(value["assessment_at"]) <= datetime.now(timezone.utc))
    review = closed(value["review"], {"run_id", "run_attempt", "consumer_revision", "artifact_id", "archive_sha256",
        "manifest_sha256", "producer_revision", "intake_receipt_sha256", "selection_receipt_sha256"})
    for key in ("run_id", "run_attempt", "artifact_id"):
        require(type(review[key]) is int and 1 <= review[key] <= 9007199254740991)
    for key in ("consumer_revision", "producer_revision"):
        require(HEX40.fullmatch(review[key]))
    for key in ("archive_sha256", "manifest_sha256", "intake_receipt_sha256", "selection_receipt_sha256"):
        require(HEX64.fullmatch(review[key]))
    owners = closed(value["owners"], {"relay", "hygiene"})
    for owner in owners.values():
        closed(owner, {"revision", "files"})
        require(HEX40.fullmatch(owner["revision"]))
    declaration = closed(value["declaration"], {"path", "sha256"})
    require(HEX64.fullmatch(declaration["sha256"]))
    relative(declaration["path"])
    if "navigation" in value:
        navigation_inputs(value)
    return value


def navigation_inputs(value):
    """Retain independently reviewed owner projections, never candidate files."""
    if "navigation" not in value:
        return {}
    selected = closed(value["navigation"], {"directory", "publications", "assessed_at"})
    require(instant(selected["assessed_at"]) <= datetime.now(timezone.utc))
    result = {"navigation_as_of": selected["assessed_at"]}
    for kind, repository in (("directory", "egohygiene/.github"), ("publications", "egohygiene/egohygiene.io")):
        source = closed(selected[kind], {"repository", "revision", "path", "local_path", "sha256"})
        require(source["repository"] == repository and type(source["revision"]) is str
                and HEX40.fullmatch(source["revision"]) and type(source["sha256"]) is str
                and HEX64.fullmatch(source["sha256"]))
        relative(source["path"])
        name = relative(source["local_path"])
        # These are committed controller inputs, separate from any downloaded
        # archive, review output or temporary owner checkout.
        require(name == "docs/intelligence/repository-directory.json" if kind == "directory"
                else name.startswith("publication/sources/"))
        raw = read(ROOT / name, 16 * 1024 * 1024)
        require(digest(raw) == source["sha256"])
        result["navigation_" + kind] = raw
        result["navigation_" + kind + "_sha256"] = source["sha256"]
    return result


def acquire(work, selected):
    transport = work / "transport"
    transport.mkdir(mode=0o700)
    environment = {"PATH": os.environ.get("PATH", ""), "GH_TOKEN": os.environ.get("GH_TOKEN", ""),
        "GH_HOST": "github.com", "GH_PROMPT_DISABLED": "1", "GH_PAGER": "cat", "LANG": "C.UTF-8",
        "GH_CONFIG_DIR": str(work / "gh-config"), "XDG_STATE_HOME": str(work / "gh-state")}
    for key in ("HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "NO_PROXY", "https_proxy", "http_proxy",
                "all_proxy", "no_proxy", "SSL_CERT_FILE", "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE",
                "CURL_CA_BUNDLE", "NODE_EXTRA_CA_CERTS"):
        if key in os.environ:
            environment[key] = os.environ[key]
    def capture(endpoint, name):
        path = transport / name
        def limit():
            resource.setrlimit(resource.RLIMIT_FSIZE, (MAXIMUM, MAXIMUM))
        with path.open("xb") as output:
            subprocess.run(["gh", "api", "--hostname", "github.com", "--method", "GET", endpoint],
                stdout=output, stderr=subprocess.DEVNULL, env=environment, check=True, timeout=90, preexec_fn=limit)
        return read(path, MAXIMUM)
    prefix = "/repos/egohygiene/.github"
    repository = document(capture(prefix, "repository.json"))
    require(repository.get("full_name") == "egohygiene/.github" and repository.get("private") is False
            and repository.get("visibility") == "public" and repository.get("default_branch") == "main")
    run = document(capture(prefix + f"/actions/runs/{selected['run_id']}/attempts/{selected['run_attempt']}", "run.json"))
    require(run.get("id") == selected["run_id"] and run.get("run_attempt") == selected["run_attempt"]
            and run.get("head_sha") == selected["consumer_revision"] and run.get("head_branch") == "main"
            and run.get("head_repository", {}).get("full_name") == "egohygiene/.github"
            and run.get("event") == "workflow_dispatch" and run.get("status") == "completed"
            and run.get("conclusion") == "success" and run.get("path") == ".github/workflows/organization-intelligence-review.yml")
    artifact = document(capture(prefix + f"/actions/artifacts/{selected['artifact_id']}", "artifact.json"))
    require(artifact.get("id") == selected["artifact_id"] and artifact.get("expired") is False
            and artifact.get("name") == f"organization-intelligence-review-{selected['run_id']}-{selected['run_attempt']}"
            and artifact.get("digest") == "sha256:" + selected["archive_sha256"]
            and artifact.get("workflow_run", {}).get("id") == selected["run_id"]
            and artifact.get("workflow_run", {}).get("head_sha") == selected["consumer_revision"]
            and type(artifact.get("size_in_bytes")) is int and 0 < artifact["size_in_bytes"] <= MAXIMUM)
    now = datetime.now(timezone.utc)
    require(instant(run["run_started_at"]) <= instant(artifact["created_at"]) <= instant(run["updated_at"]) <= now
            and instant(artifact["expires_at"]) > now)
    raw = capture(prefix + f"/actions/artifacts/{selected['artifact_id']}/zip", "review.zip")
    require(len(raw) == artifact["size_in_bytes"] and digest(raw) == selected["archive_sha256"])
    return transport / "review.zip"


def review_export_profile(files, relay_owner):
    """Select only a matching, independently hash-bound review contract pair."""
    manifest = document(files["export-manifest.json"])
    selected = {"egohygiene.website.organization-intelligence-export/v1": "v1",
                "egohygiene.website.organization-intelligence-export/v2": "v2"}.get(manifest.get("schema"))
    require(selected is not None)
    companion = document(files["model-selection-receipt.json"])
    intake = document(files["intake-receipt.json"])
    require(companion.get("schema") == "egohygiene.website.organization-intelligence-model-selection-receipt/" + selected
            and intake.get("schema") == "egohygiene.relay.organization-intelligence-static-intake/" + selected)
    resources = {"actions/repository-intelligence-static-intake/contracts/" + name for name in (
        "export-owner." + selected + ".lock.json", "organization-intelligence-export." + selected + ".schema.json",
        "static-intake-receipt." + selected + ".schema.json")}
    require(resources <= set(relay_owner["files"]))
    # The historical v1 owner has no export_profile argument. Keep its native
    # invocation unchanged while the new owner explicitly selects its v2 seam.
    return {"export_profile": "v2"} if selected == "v2" else {}


def recovery_selection(path, expected, current_selection_sha256):
    path = local(path)
    require(ROOT in path.parents and HEX64.fullmatch(expected))
    raw = read(path, 65536)
    require(digest(raw) == expected)
    value = closed(document(raw), {"schema", "target", "operation", "assessment_at", "current_selection_sha256", "recovery"})
    require(value["schema"] == "egohygiene.github.organization-intelligence-recovery-selection/v1"
            and value["target"] == TARGET and value["operation"] == "restore"
            and value["current_selection_sha256"] == current_selection_sha256
            and instant(value["assessment_at"]) <= datetime.now(timezone.utc))
    selected = closed(value["recovery"], {"run_id", "run_attempt", "controller_revision", "artifact_id", "archive_sha256",
        "prior_publication_sha256", "prior_consumer_revision", "recovery_record_sha256", "site_inventory_sha256", "site_file_count"})
    for key in ("run_id", "run_attempt", "artifact_id"):
        require(type(selected[key]) is int and 1 <= selected[key] <= 9007199254740991)
    require(type(selected["site_file_count"]) is int and 2 <= selected["site_file_count"] <= 257)
    for key in ("controller_revision", "prior_consumer_revision"):
        require(type(selected[key]) is str and HEX40.fullmatch(selected[key]))
    for key in ("archive_sha256", "prior_publication_sha256", "recovery_record_sha256", "site_inventory_sha256"):
        require(type(selected[key]) is str and HEX64.fullmatch(selected[key]))
    return value


def operation(args):
    selected = getattr(args, "operation", "publish")
    recovery_hash = getattr(args, "recovery_selection_sha256", "")
    require(selected in {"publish", "restore"})
    if selected == "publish":
        require(not recovery_hash)
        return None
    require(recovery_hash)
    return recovery_selection(args.recovery_selection, recovery_hash, args.selection_sha256)


def acquire_recovery(output, selected):
    transport = output / "restore-transport"
    transport.mkdir(mode=0o700)
    # Match the existing normal-acquisition profile: gh state/config must never
    # fall back to the checked-out source when HOME is intentionally absent.
    environment = {"PATH": os.environ.get("PATH", ""), "GH_TOKEN": os.environ.get("GH_TOKEN", ""),
        "GH_HOST": "github.com", "GH_PROMPT_DISABLED": "1", "GH_PAGER": "cat", "LANG": "C.UTF-8",
        "GH_CONFIG_DIR": str(output / "gh-config"), "XDG_STATE_HOME": str(output / "gh-state")}
    for key in ("HTTPS_PROXY", "HTTP_PROXY", "ALL_PROXY", "NO_PROXY", "https_proxy", "http_proxy",
                "all_proxy", "no_proxy", "SSL_CERT_FILE", "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE",
                "CURL_CA_BUNDLE", "NODE_EXTRA_CA_CERTS"):
        if key in os.environ:
            environment[key] = os.environ[key]
    def capture(endpoint, name):
        path = transport / name
        def limit():
            resource.setrlimit(resource.RLIMIT_FSIZE, (MAXIMUM, MAXIMUM))
        categories = {"repository.json": "recovery-repository", "run.json": "recovery-run",
                      "jobs.json": "recovery-jobs", "artifact.json": "recovery-artifact",
                      "recovery.zip": "recovery-archive"}
        restore_stage(categories[name] + "-transport")
        # Raw stderr never enters a public log or handoff. Read only a bounded
        # prefix to recognize gh's numeric HTTP status, then discard the file.
        with path.open("xb") as destination, tempfile.TemporaryFile() as errors:
            try:
                subprocess.run(["gh", "api", "--hostname", "github.com", "--method", "GET", endpoint],
                    stdout=destination, stderr=errors, env=environment, check=True, timeout=90, preexec_fn=limit)
            except subprocess.CalledProcessError as error:
                errors.seek(0)
                status = re.search(rb"\(HTTP ([1-5][0-9]{2})\)", errors.read(8192))
                raise RecoveryTransportFailure("transport-http" if status else "transport-exit",
                    http_status=int(status[1]) if status else None, exit_code=error.returncode) from None
            except subprocess.TimeoutExpired:
                raise RecoveryTransportFailure("transport-timeout") from None
        restore_stage(categories[name] + "-admission")
        return read(path, MAXIMUM)
    prefix = "/repos/egohygiene/.github"
    repository = document(capture(prefix, "repository.json"))
    require(repository.get("full_name") == "egohygiene/.github" and repository.get("private") is False
            and repository.get("visibility") == "public" and repository.get("default_branch") == "main")
    run = document(capture(prefix + f"/actions/runs/{selected['run_id']}/attempts/{selected['run_attempt']}", "run.json"))
    require(run.get("id") == selected["run_id"] and run.get("run_attempt") == selected["run_attempt"]
            and run.get("head_sha") == selected["controller_revision"] and run.get("head_branch") == "main"
            and run.get("head_repository", {}).get("full_name") == "egohygiene/.github"
            and run.get("event") == "workflow_dispatch" and run.get("status") == "completed"
            and run.get("conclusion") in {"success", "failure", "cancelled"}
            and run.get("path") == ".github/workflows/organization-intelligence-pages.yml")
    jobs = document(capture(prefix + f"/actions/runs/{selected['run_id']}/attempts/{selected['run_attempt']}/jobs?per_page=100", "jobs.json"))
    require(type(jobs.get("jobs")) is list and type(jobs.get("total_count")) is int
            and jobs["total_count"] == len(jobs["jobs"]) and 1 <= len(jobs["jobs"]) <= 32)
    candidates = [job for job in jobs["jobs"] if job.get("name") == "deploy"]
    require(len(candidates) == 1)
    job = candidates[0]
    restore_stage("recovery-job-admission")
    require(job.get("run_id") == selected["run_id"] and job.get("run_attempt") == selected["run_attempt"]
            and job.get("head_sha") == selected["controller_revision"] and job.get("status") == "completed"
            and job.get("conclusion") in {"success", "failure", "cancelled"}
            and type(job.get("steps")) is list and 1 <= len(job["steps"]) <= 64)
    admitted_steps = []
    restore_stage("recovery-step-admission")
    for name in ("Recheck every file at the deployment boundary", "Require the exact GitHub project target",
                 "Capture and verify the prior site before deployment", "Retain the recovery point before deployment"):
        matches = [step for step in job["steps"] if step.get("name") == name]
        require(len(matches) == 1)
        step = matches[0]
        require(step.get("status") == "completed" and step.get("conclusion") == "success"
                and type(step.get("number")) is int and step["number"] > 0
                and instant(run["run_started_at"]) <= instant(step["started_at"]) <= instant(step["completed_at"]) <= instant(run["updated_at"]))
        require(not admitted_steps or admitted_steps[-1]["number"] < step["number"]
                and instant(admitted_steps[-1]["completed_at"]) <= instant(step["started_at"]))
        admitted_steps.append({key: step[key] for key in ("name", "number", "status", "conclusion", "started_at", "completed_at")})
    artifact = document(capture(prefix + f"/actions/artifacts/{selected['artifact_id']}", "artifact.json"))
    require(artifact.get("id") == selected["artifact_id"] and artifact.get("expired") is False
            and artifact.get("name") == f"organization-intelligence-pages-recovery-{selected['run_id']}-{selected['run_attempt']}"
            and artifact.get("digest") == "sha256:" + selected["archive_sha256"]
            and artifact.get("workflow_run", {}).get("id") == selected["run_id"]
            and artifact.get("workflow_run", {}).get("head_sha") == selected["controller_revision"]
            and type(artifact.get("size_in_bytes")) is int and 0 < artifact["size_in_bytes"] <= MAXIMUM)
    now = datetime.now(timezone.utc)
    restore_stage("recovery-lifetime-admission")
    require(instant(run["run_started_at"]) <= instant(artifact["created_at"]) <= instant(run["updated_at"]) <= now
            and instant(artifact["expires_at"]) > now
            and instant(admitted_steps[-1]["started_at"]) <= instant(artifact["created_at"]) <= instant(admitted_steps[-1]["completed_at"]))
    raw = capture(prefix + f"/actions/artifacts/{selected['artifact_id']}/zip", "recovery.zip")
    restore_stage("recovery-archive-digest")
    require(len(raw) == artifact["size_in_bytes"] and digest(raw) == selected["archive_sha256"])
    write(output / "recovery-acquisition.json", encoded({
        "schema": "egohygiene.github.organization-intelligence-recovery-acquisition/v1", "repository": "egohygiene/.github",
        "run_id": selected["run_id"], "run_attempt": selected["run_attempt"], "controller_revision": selected["controller_revision"],
        "run_conclusion": run["conclusion"], "artifact_id": selected["artifact_id"], "archive_sha256": selected["archive_sha256"],
        "created_at": artifact["created_at"], "expires_at": artifact["expires_at"], "successful_predeployment_steps": admitted_steps}))
    return transport / "recovery.zip"


def restored_site(output, files, directories, selected):
    """Verify the complete retained site, preserving its original native metadata."""
    restore_stage("prior-metadata-admission")
    require("recovery.json" in files and "site/" + PUBLICATION in files)
    record = closed(document(files["recovery.json"]), {"state", "prior_publication_sha256"})
    require(record == {"state": "retained-prior-site", "prior_publication_sha256": selected["prior_publication_sha256"]}
            and digest(files["recovery.json"]) == selected["recovery_record_sha256"]
            and digest(files["site/" + PUBLICATION]) == selected["prior_publication_sha256"])
    prior = document(files["site/" + PUBLICATION])
    require(prior.get("consumer_revision") == selected["prior_consumer_revision"]
            and digest(encoded(prior.get("files"))) == selected["site_inventory_sha256"])
    # Original owner identities are kept intact and never rebound to current
    # owner code. Recovery survives expiration of the separate short-lived
    # review artifact; the authenticated recovery stores every exact old byte.
    restore_stage("prior-owners-admission")
    owners = closed(prior.get("owners"), {"relay", "hygiene"})
    for owner in owners.values():
        closed(owner, {"revision", "files"})
        require(type(owner["revision"]) is str and HEX40.fullmatch(owner["revision"])
                and type(owner["files"]) is dict and 1 <= len(owner["files"]) <= 64)
        for name, checksum in owner["files"].items():
            relative(name)
            require(type(checksum) is str and HEX64.fullmatch(checksum))
    restore_stage("recovery-inventory-admission")
    rows = prior.get("files")
    require(type(rows) is list and len(rows) + 1 == selected["site_file_count"])
    names = [relative(row["path"]) for row in rows]
    require(len(names) == len(set(name.casefold() for name in names))
            and all(name.casefold() not in {"cname", PUBLICATION.casefold()} for name in names))
    expected = {"recovery.json", "site/" + PUBLICATION} | {"site/" + name for name in names}
    parents = {str(parent) for name in expected for parent in Path(name).parents if str(parent) != "."}
    require(set(files) == expected and directories <= parents
            and not set(files) & parents
            and len({name.casefold() for name in set(files) | directories}) == len(set(files) | directories))
    # Validate target, acquisition, closed inventory/routes and all bytes before
    # any recovered content enters the staged deployment site.
    restore_stage("recovery-site-bytes")
    with tempfile.TemporaryDirectory(prefix="organization-recovery-check-") as temporary:
        checked = Path(temporary) / "site"
        for name in sorted(expected - {"recovery.json"}):
            write(checked / name.removeprefix("site/"), files[name])
        check(checked, deployable=True)
    restore_stage("write-restore-handoff")
    for name in sorted(expected - {"recovery.json"}):
        write(output / name, files[name])
    write(output / "publication.json", files["site/" + PUBLICATION])
    return prior


def prepare_restore(args, value, selected, relay, output, revision):
    output.mkdir(mode=0o700)
    try:
        archive = acquire_recovery(output, selected["recovery"])
        restore_stage("recovery-archive-structure")
        files, directories = relay.input_archive(archive, selected["recovery"]["archive_sha256"])
        prior = restored_site(output, files, directories, selected["recovery"])
        restore_stage("controller-stability")
        require(source_revision(ROOT) == revision)
        restore_stage("write-restore-handoff")
        write(output / "selection.json", read(args.selection, 65536))
        write(output / "recovery-selection.json", read(args.recovery_selection, 65536))
        write(output / "operation.json", encoded({"schema": "egohygiene.github.organization-intelligence-pages-operation/v1",
            "operation": "restore", "controller_revision": revision, "represented_consumer_revision": prior["consumer_revision"],
            "selection_sha256": args.selection_sha256, "recovery_selection_sha256": args.recovery_selection_sha256,
            "publication_sha256": selected["recovery"]["prior_publication_sha256"], "acquisition": "github-read-only"}))
    except BaseException:
        import shutil
        shutil.rmtree(output)
        raise
    print("Exact retained predecessor prepared; no deployment or restore performed")


def prepare(args):
    global _restore_phase
    _restore_phase = "current-selection" if getattr(args, "operation", "publish") == "restore" else None
    with ExitStack() as owners:
        return prepare_with_owners(args, owners)


def prepare_with_owners(args, owners):
    value = selection(args.selection, args.selection_sha256)
    restore_stage("restore-selection")
    selected_operation = operation(args)
    restore_stage("navigation")
    navigation = navigation_inputs(value)
    restore_stage("controller")
    revision = source_revision(ROOT)
    restore_stage("output-path")
    output = local(args.output)
    require(ROOT not in output.parents and output not in ROOT.parents and output != ROOT
            and output.parent.is_dir() and not output.exists())
    restore_stage("relay-owner")
    relay, _ = owners.enter_context(owner_source(args.relay_source, value["owners"]["relay"], "pages_relay_intake",
                         "actions/repository-intelligence-static-intake/scripts/static_intake.py"))
    restore_stage("hygiene-owner")
    hygiene, hygiene_root = owners.enter_context(owner_source(args.hygiene_source, value["owners"]["hygiene"], "pages_hygiene_surfaces", "tools/organization_hosting.py"))
    restore_stage("declaration")
    declaration_raw = read(ROOT / value["declaration"]["path"])
    require(digest(declaration_raw) == value["declaration"]["sha256"])
    declaration = document(declaration_raw)
    registry = hygiene.load_json(hygiene_root / "catalog/public-site-surface-registry.json")
    require(not hygiene.validate_registry(registry) and not hygiene.validate_declaration(
        declaration, registry, expected_registry_revision=value["owners"]["hygiene"]["revision"]))
    require(declaration["synthetic"] is False and declaration["site"]["id"] == "egohygiene/.github"
        and declaration["site"]["publication_repository"] == "egohygiene/.github"
        and declaration["site"]["origin"] == TARGET["origin"] and declaration["site"]["base_path"] == TARGET["base_path"]
        and declaration["site"]["route_profile"] == "organization" and declaration["site"]["visibility"] == "public")
    if selected_operation is not None:
        require(not args.review_archive)
        return prepare_restore(args, value, selected_operation, relay, output, revision)
    output.mkdir(mode=0o700)
    archive = local(args.review_archive) if args.review_archive else acquire(output, value["review"])
    files, directories = relay.input_archive(archive, value["review"]["archive_sha256"])
    for name, key in (("intake-receipt.json", "intake_receipt_sha256"), ("model-selection-receipt.json", "selection_receipt_sha256")):
        require(name in files and digest(files[name]) == value["review"][key])
    export_profile = review_export_profile(files, value["owners"]["relay"])
    for name in ("intake-receipt.json", "model-selection-receipt.json"):
        del files[name]
    manifest, _ = relay.validate(files, directories, manifest_sha256=value["review"]["manifest_sha256"],
        producer_commit=value["review"]["producer_revision"], target_origin=TARGET["origin"], target_base=TARGET["base_path"],
        **navigation, **export_profile)
    paths = {row["path"] for row in manifest["routes"]}
    implemented = set()
    for row in declaration["surfaces"]:
        if row["publication"]["implementation_state"] == "implemented":
            require(row["canonical_route"] in paths and all(alias in paths for alias in row["aliases"]))
            require(row["publication"]["publication_state"] == "unpublished")
            require(row["renderer"]["version"] == value["review"]["producer_revision"])
            implemented.add(row["canonical_route"])
    require(paths <= implemented | {alias for row in declaration["surfaces"] for alias in row["aliases"]})
    require(source_revision(ROOT) == revision)
    # Producer bytes stay exact. Consumer-owned metadata is a separate file.
    for name, raw in files.items():
        if name.startswith("site/"):
            write(output / name, raw)
    publication = {"schema": "egohygiene.github.organization-intelligence-pages/v1", "target": TARGET,
        "consumer_revision": revision, "review": value["review"], "owners": value["owners"],
        "declaration_sha256": value["declaration"]["sha256"], "files": manifest["files"],
        "routes": manifest["routes"], "export_as_of": manifest["as_of"],
        "acquisition": "local-unverified" if args.review_archive else "github-read-only"}
    write(output / "site" / PUBLICATION, encoded(publication))
    write(output / "publication.json", encoded(publication))
    write(output / "export-manifest.json", files["export-manifest.json"])
    write(output / "declaration.json", declaration_raw)
    write(output / "selection.json", read(args.selection, 65536))
    print("Organization Intelligence site and declaration verified; no deployment performed")


def publication(site, *, deployable=False):
    site = local(site)
    value = closed(document(read(site / PUBLICATION)), {"schema", "target", "consumer_revision", "review", "owners",
        "declaration_sha256", "files", "routes", "export_as_of", "acquisition"})
    require(value["schema"] == "egohygiene.github.organization-intelligence-pages/v1" and value["target"] == TARGET
            and HEX40.fullmatch(value["consumer_revision"]) and value["acquisition"] in {"github-read-only", "local-unverified"})
    if deployable:
        require(value["acquisition"] == "github-read-only")
    names = set()
    total = 0
    require(type(value["files"]) is list and 1 <= len(value["files"]) <= 256)
    for row in value["files"]:
        closed(row, {"path", "sha256", "size_bytes"})
        name = relative(row["path"])
        require(name not in names and name not in {PUBLICATION, "CNAME"} and HEX64.fullmatch(row["sha256"])
                and type(row["size_bytes"]) is int and 0 <= row["size_bytes"] <= 16 * 1024 * 1024)
        names.add(name)
        total += row["size_bytes"]
    require(total <= 64 * 1024 * 1024)
    require(type(value["routes"]) is list and 1 <= len(value["routes"]) <= 256)
    route_files = set()
    for row in value["routes"]:
        closed(row, {"path", "canonical_path", "file", "id"})
        require(row["file"] in names and row["file"] not in route_files)
        route_files.add(row["file"])
        for key in ("path", "canonical_path"):
            route = row[key]
            require(type(route) is str and route.startswith("/") and route.endswith("/"))
            if route != "/":
                relative(route[1:-1])
    instant(value["export_as_of"])
    return value


def check(site, *, deployable=False):
    site = local(site)
    value = publication(site, deployable=deployable)
    expected = {row["path"] for row in value["files"]} | {PUBLICATION}
    actual = set()
    for path in site.rglob("*"):
        require(not path.is_symlink() and (path.is_dir() or path.is_file()))
        if path.is_file():
            actual.add(path.relative_to(site).as_posix())
    require(actual == expected)
    for row in value["files"]:
        path = local(site / row["path"])
        require(path.stat().st_size == row["size_bytes"])
        raw = path.read_bytes()
        require(len(raw) == row["size_bytes"] and digest(raw) == row["sha256"])
    return value


def checked_site(args):
    value = check(args.site, deployable=True)
    require(HEX64.fullmatch(args.publication_sha256) and HEX40.fullmatch(args.consumer_revision)
        and digest(read(local(args.site) / PUBLICATION)) == args.publication_sha256
        and value["consumer_revision"] == args.consumer_revision)
    return value


def public_file(value, name):
    # Request canonical directory URLs; Pages may redirect index.html spellings.
    return next((row["path"].lstrip("/") for row in value["routes"] if row["file"] == name), name)


def remote(path, *, missing=False):
    url = TARGET["origin"] + TARGET["base_path"] + path
    request = Request(url, headers={"User-Agent": "egohygiene-organization-intelligence-pages/1"})
    try:
        with urlopen(request, timeout=20) as response:
            require(response.geturl() == url and response.status == 200)
            raw = response.read(16 * 1024 * 1024 + 1)
    except HTTPError as error:
        require(error.geturl() == url)
        if missing and error.code == 404:
            return None
        # GitHub serves the declared custom 404 file with a 404 status.
        require(path == "404.html" and error.code == 404)
        raw = error.read(16 * 1024 * 1024 + 1)
    require(len(raw) <= 16 * 1024 * 1024)
    return raw


def capture_recovery(args):
    # Validate the prospective exact site before any remote or write operation.
    checked_site(args)
    output = local(args.output)
    require(not output.exists() and output.parent.is_dir() and output != ROOT and ROOT not in output.parents)
    raw = remote(PUBLICATION, missing=True)
    if raw is None:
        require(remote("", missing=True) is None)
        write(output / "recovery.json", encoded({"state": "first-deployment", "prior_publication_sha256": None}))
        return
    # A prior public manifest is data: validate its closed target/inventory first.
    write(output / "site" / PUBLICATION, raw)
    previous = publication(output / "site", deployable=True)
    for row in previous["files"]:
        content = b"" if row["path"] == ".nojekyll" else remote(public_file(previous, row["path"]))
        require(len(content) == row["size_bytes"] and digest(content) == row["sha256"])
        write(output / "site" / row["path"], content)
    check(output / "site", deployable=True)
    write(output / "recovery.json", encoded({"state": "retained-prior-site", "prior_publication_sha256": digest(raw)}))


def verify_live(args):
    value = checked_site(args)
    expected = read(local(args.site) / PUBLICATION)
    require(remote(PUBLICATION) == expected)
    for row in value["files"]:
        if row["path"] != ".nojekyll":
            raw = remote(public_file(value, row["path"]))
            require(len(raw) == row["size_bytes"] and digest(raw) == row["sha256"])
    receipt = {"schema": "egohygiene.github.organization-intelligence-pages-verification/v1", "target": TARGET,
        "consumer_revision": value["consumer_revision"], "publication_sha256": digest(expected),
        "review": value["review"], "verified_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "run_id": os.environ.get("GITHUB_RUN_ID"), "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "recovery": document(read(local(args.recovery) / "recovery.json")), "file_count": len(value["files"])}
    write(local(args.output), encoded(receipt))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prepare_parser = commands.add_parser("prepare")
    for name in ("selection", "selection-sha256", "relay-source", "hygiene-source", "output"):
        prepare_parser.add_argument("--" + name, required=True)
    prepare_parser.add_argument("--review-archive")
    for child in (prepare_parser,):
        child.add_argument("--operation", choices=("publish", "restore"), default="publish")
        child.add_argument("--recovery-selection", default="publication/organization-intelligence-recovery-selection.json")
        child.add_argument("--recovery-selection-sha256", default="")
    inspect_parser = commands.add_parser("inspect")
    inspect_parser.add_argument("--selection", required=True)
    inspect_parser.add_argument("--selection-sha256", required=True)
    inspect_parser.add_argument("--github-output", required=True)
    inspect_parser.add_argument("--operation", choices=("publish", "restore"), default="publish")
    inspect_parser.add_argument("--recovery-selection", default="publication/organization-intelligence-recovery-selection.json")
    inspect_parser.add_argument("--recovery-selection-sha256", default="")
    check_parser = commands.add_parser("check")
    check_parser.add_argument("--site", required=True)
    check_parser.add_argument("--publication-sha256", required=True)
    check_parser.add_argument("--consumer-revision", required=True)
    for command in ("capture-recovery", "verify-live"):
        child = commands.add_parser(command)
        child.add_argument("--site", required=True)
        child.add_argument("--publication-sha256", required=True)
        child.add_argument("--consumer-revision", required=True)
        child.add_argument("--output", required=True)
        if command == "verify-live":
            child.add_argument("--recovery", required=True)
    args = parser.parse_args()
    try:
        if args.command == "inspect":
            value = selection(args.selection, args.selection_sha256)
            operation(args)
            with local(args.github_output).open("a", encoding="utf-8") as output:
                for owner in ("relay", "hygiene"):
                    output.write(owner + "-revision=" + value["owners"][owner]["revision"] + "\n")
        elif args.command == "check":
            checked_site(args)
        else:
            {"prepare": prepare, "capture-recovery": capture_recovery, "verify-live": verify_live}[args.command](args)
    except Exception as error:
        print(DENIED, file=sys.stderr)
        if _restore_phase is not None:
            print("Restore admission diagnostic: " + json.dumps(restore_diagnostic(error), sort_keys=True), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
