"""Focused publisher boundaries; synthetic local data and mocked HTTPS only."""
import argparse
import importlib.util
import io
import json
import marshal
from pathlib import Path
import struct
import sys
import tempfile
import types
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("organization_pages", ROOT / "scripts/organization_intelligence_pages.py")
PAGES = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PAGES)


class PagesBoundaries(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="organization-pages-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.site = self.root / "site"
        self.site.mkdir()
        self.body = b"<!doctype html><title>Synthetic publisher boundary</title>"
        self.value = {"schema": "egohygiene.github.organization-intelligence-pages/v1", "target": PAGES.TARGET,
            "consumer_revision": "a" * 40, "review": {}, "owners": {}, "declaration_sha256": "b" * 64,
            "files": [{"path": ".nojekyll", "sha256": PAGES.digest(b""), "size_bytes": 0},
                {"path": "index.html", "sha256": PAGES.digest(self.body), "size_bytes": len(self.body)}],
            "routes": [{"path": "/", "canonical_path": "/", "file": "index.html", "id": "home"}],
            "export_as_of": "2026-11-13T00:04:12Z", "acquisition": "github-read-only"}
        (self.site / "index.html").write_bytes(self.body)
        (self.site / ".nojekyll").write_bytes(b"")
        self.save()

    def save(self):
        self.raw = PAGES.encoded(self.value)
        (self.site / PAGES.PUBLICATION).write_bytes(self.raw)
        self.args = argparse.Namespace(site=str(self.site), publication_sha256=PAGES.digest(self.raw),
            consumer_revision="a" * 40, output=str(self.root / "recovery"))

    def test_clean_exact_handoff_binds_publication_and_consumer(self):
        self.assertEqual(PAGES.checked_site(self.args), self.value)
        self.args.consumer_revision = "c" * 40
        with self.assertRaises(ValueError):
            PAGES.checked_site(self.args)
        self.args.consumer_revision = "a" * 40
        self.args.publication_sha256 = "d" * 64
        with self.assertRaises(ValueError):
            PAGES.checked_site(self.args)

    def test_changed_missing_extra_and_symlink_files_fail(self):
        for state in ("changed", "missing", "extra", "symlink"):
            with self.subTest(state=state):
                path = self.site / "index.html"
                if state == "changed":
                    path.write_bytes(b"different")
                elif state == "missing":
                    path.unlink()
                elif state == "extra":
                    (self.site / "extra.txt").write_text("unexpected")
                else:
                    path.unlink()
                    path.symlink_to(self.site / ".nojekyll")
                with self.assertRaises((ValueError, OSError)):
                    PAGES.checked_site(self.args)
                if path.exists() or path.is_symlink():
                    path.unlink()
                path.write_bytes(self.body)
                (self.site / "extra.txt").unlink(missing_ok=True)

    def test_local_replay_and_domain_control_files_cannot_deploy(self):
        self.value["acquisition"] = "local-unverified"
        self.save()
        with self.assertRaises(ValueError):
            PAGES.checked_site(self.args)
        self.value["acquisition"] = "github-read-only"
        self.value["files"].append({"path": "CNAME", "sha256": PAGES.digest(b"example.invalid"), "size_bytes": 15})
        (self.site / "CNAME").write_bytes(b"example.invalid")
        self.save()
        with self.assertRaises(ValueError):
            PAGES.checked_site(self.args)

    def test_first_deployment_requires_both_manifest_and_root_missing(self):
        with patch.object(PAGES, "remote", side_effect=[None, b"existing unmanifested site"]):
            with self.assertRaises(ValueError):
                PAGES.capture_recovery(self.args)
        self.assertFalse(Path(self.args.output).exists())
        with patch.object(PAGES, "remote", side_effect=[None, None]):
            PAGES.capture_recovery(self.args)
        self.assertEqual(json.loads((Path(self.args.output) / "recovery.json").read_bytes()),
                         {"state": "first-deployment", "prior_publication_sha256": None})

    def test_replacement_recovery_requires_every_exact_prior_byte(self):
        def remote(path, **unused):
            return self.raw if path == PAGES.PUBLICATION else self.body
        with patch.object(PAGES, "remote", side_effect=remote):
            PAGES.capture_recovery(self.args)
        prior = Path(self.args.output) / "site"
        self.assertEqual(PAGES.check(prior, deployable=True), self.value)
        self.assertEqual((prior / "index.html").read_bytes(), self.body)

    def test_live_drift_writes_no_success_receipt(self):
        recovery = self.root / "prior"
        recovery.mkdir()
        (recovery / "recovery.json").write_bytes(PAGES.encoded({"state": "first-deployment", "prior_publication_sha256": None}))
        self.args.recovery = str(recovery)
        self.args.output = str(self.root / "live.json")
        with patch.object(PAGES, "remote", side_effect=[self.raw, b"drift"]):
            with self.assertRaises(ValueError):
                PAGES.verify_live(self.args)
        self.assertFalse(Path(self.args.output).exists())
        with patch.object(PAGES, "remote", side_effect=[self.raw, self.body]):
            PAGES.verify_live(self.args)
        receipt = json.loads(Path(self.args.output).read_bytes())
        self.assertEqual(receipt["consumer_revision"], "a" * 40)
        self.assertEqual(receipt["publication_sha256"], PAGES.digest(self.raw))
        self.assertEqual(receipt["recovery"]["state"], "first-deployment")

    def test_https_redirects_and_missing_non404_files_fail(self):
        class Response:
            status = 200
            def __enter__(self): return self
            def __exit__(self, *unused): return False
            def geturl(self): return "https://example.invalid/elsewhere"
            def read(self, maximum): return b"redirected"
        with patch.object(PAGES, "urlopen", return_value=Response()):
            with self.assertRaises(ValueError):
                PAGES.remote("index.html")
        base = PAGES.TARGET["origin"] + PAGES.TARGET["base_path"]
        with patch.object(PAGES, "urlopen", side_effect=HTTPError(base + "asset.js", 404, "missing", {}, io.BytesIO(b"not found"))):
            with self.assertRaises(ValueError):
                PAGES.remote("asset.js")
        with patch.object(PAGES, "urlopen", side_effect=HTTPError(base + "404.html", 404, "custom", {}, io.BytesIO(b"custom 404"))):
            self.assertEqual(PAGES.remote("404.html"), b"custom 404")

    def test_duplicate_json_keys_and_unsafe_routes_fail(self):
        with self.assertRaises(ValueError):
            PAGES.document(b'{"target":1,"target":2}')
        self.value["routes"][0]["path"] = "/../outside/"
        self.save()
        with self.assertRaises(ValueError):
            PAGES.checked_site(self.args)

    def owner_fixture(self):
        owner = self.root / "owner"
        (owner / "tools").mkdir(parents=True)
        (owner / "schemas").mkdir()
        files = {
            "tools/owner.py": b"from pathlib import Path\nimport pages_bound_helper\nVALUE = pages_bound_helper.VALUE\nROOT = Path(__file__).resolve().parents[1]\ndef resource():\n    return (ROOT / 'schemas/scope.json').read_bytes()\n",
            "tools/pages_bound_helper.py": b"VALUE = 'verified-source'\n",
            "schemas/scope.json": b'{"scope":"verified-resource"}',
        }
        for name, raw in files.items():
            (owner / name).write_bytes(raw)
        selected = {"revision": "a" * 40, "files": {name: PAGES.digest(raw) for name, raw in files.items()}}
        return owner, selected

    def test_owner_executes_checked_source_not_timestamp_valid_cache_or_loaded_helper(self):
        owner, selected = self.owner_fixture()
        for name in ("owner.py", "pages_bound_helper.py"):
            path = owner / "tools" / name
            cache = Path(importlib.util.cache_from_source(str(path)))
            cache.parent.mkdir(exist_ok=True)
            poison = compile("raise RuntimeError('unchecked-owner-cache')", str(path), "exec")
            header = importlib.util.MAGIC_NUMBER + struct.pack("<III", 0, int(path.stat().st_mtime), path.stat().st_size)
            cache.write_bytes(header + marshal.dumps(poison))
        # Establish that ordinary source loading would execute this valid cache.
        spec = importlib.util.spec_from_file_location("pages_poison_control", owner / "tools/owner.py")
        with self.assertRaisesRegex(RuntimeError, "unchecked-owner-cache"):
            spec.loader.exec_module(importlib.util.module_from_spec(spec))
        prior = types.ModuleType("pages_bound_helper")
        prior.VALUE = "unchecked-memory-module"
        original_path = list(sys.path)
        with patch.dict(sys.modules, {"pages_bound_helper": prior}):
            with patch.object(PAGES, "source_revision", return_value="a" * 40):
                with PAGES.owner_source(owner, selected, "pages_verified_owner", "tools/owner.py") as (module, snapshot):
                    self.assertEqual(module.VALUE, "verified-source")
                    self.assertEqual(module.resource(), b'{"scope":"verified-resource"}')
                    self.assertNotEqual(snapshot, owner)
            self.assertIs(sys.modules["pages_bound_helper"], prior)
            self.assertNotIn("pages_verified_owner", sys.modules)
        self.assertEqual(sys.path, original_path)
        self.assertFalse(snapshot.exists())

    def test_owner_resources_and_code_are_retained_before_later_caller_changes(self):
        owner, selected = self.owner_fixture()
        with patch.object(PAGES, "source_revision", return_value="a" * 40):
            with PAGES.owner_source(owner, selected, "pages_retained_owner", "tools/owner.py") as (module, snapshot):
                (owner / "tools/owner.py").write_text("raise RuntimeError('swapped source')")
                (owner / "tools/pages_bound_helper.py").write_text("VALUE = 'swapped helper'")
                (owner / "schemas/scope.json").write_text('{"scope":"swapped-resource"}')
                self.assertEqual(module.VALUE, "verified-source")
                self.assertEqual(module.resource(), b'{"scope":"verified-resource"}')
                self.assertEqual((snapshot / "schemas/scope.json").read_bytes(), b'{"scope":"verified-resource"}')
        self.assertFalse(snapshot.exists())

    def test_owner_rejects_changed_resource_before_any_source_execution(self):
        owner, selected = self.owner_fixture()
        (owner / "schemas/scope.json").write_text('{"scope":"unverified"}')
        original_path = list(sys.path)
        with patch.object(PAGES, "source_revision", return_value="a" * 40):
            with self.assertRaises(ValueError):
                with PAGES.owner_source(owner, selected, "pages_denied_owner", "tools/owner.py"):
                    self.fail("Unverified owner was admitted")
        self.assertEqual(sys.path, original_path)
        self.assertNotIn("pages_denied_owner", sys.modules)


class VersionedReviewBindings(unittest.TestCase):
    def fixture(self, version):
        files = {"export-manifest.json": PAGES.encoded({
            "schema": "egohygiene.website.organization-intelligence-export/" + version}),
            "model-selection-receipt.json": PAGES.encoded({
                "schema": "egohygiene.website.organization-intelligence-model-selection-receipt/" + version}),
            "intake-receipt.json": PAGES.encoded({
                "schema": "egohygiene.relay.organization-intelligence-static-intake/" + version})}
        owner = {"files": {"actions/repository-intelligence-static-intake/contracts/" + name: "a" * 64
            for name in ("export-owner." + version + ".lock.json",
                "organization-intelligence-export." + version + ".schema.json",
                "static-intake-receipt." + version + ".schema.json")}}
        return files, owner

    def test_v1_keeps_native_signature_and_v2_requires_its_explicit_profile(self):
        self.assertEqual(PAGES.review_export_profile(*self.fixture("v1")), {})
        self.assertEqual(PAGES.review_export_profile(*self.fixture("v2")), {"export_profile": "v2"})

    def test_crossed_companion_or_intake_schema_cannot_choose_a_profile(self):
        for filename in ("model-selection-receipt.json", "intake-receipt.json"):
            files, owner = self.fixture("v2")
            files[filename] = files[filename].replace(b"/v2", b"/v1")
            with self.subTest(filename=filename), self.assertRaises(ValueError):
                PAGES.review_export_profile(files, owner)

    def test_missing_owner_resource_or_unknown_version_cannot_select_v2(self):
        files, owner = self.fixture("v2")
        for name in list(owner["files"]):
            changed = {"files": {key: value for key, value in owner["files"].items() if key != name}}
            with self.subTest(name=name), self.assertRaises(ValueError):
                PAGES.review_export_profile(files, changed)
        files, owner = self.fixture("v3")
        with self.assertRaises(ValueError): PAGES.review_export_profile(files, owner)


if __name__ == "__main__":
    unittest.main()
