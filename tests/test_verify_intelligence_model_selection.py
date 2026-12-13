"""Synthetic companion bindings against the actual retained public30 inventory."""
import argparse
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "model_selection_binding", ROOT / "scripts/verify_intelligence_model_selection.py")
SUBJECT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SUBJECT)


def encoded(value):
    return (json.dumps(value, sort_keys=True) + "\n").encode()


class CurrentPublicCompanion(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="model-selection-binding-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        inventory = self.root / "docs/intelligence/repositories.source.json"
        inventory.parent.mkdir(parents=True)
        self.inventory = (ROOT / "docs/intelligence/repositories.source.json").read_bytes()
        inventory.write_bytes(self.inventory)
        self.producer = {"repository": "egohygiene/egohygiene.io", "revision": "a" * 40}
        self.model = "1" * 64
        unavailable = {"state": "unavailable", "code": "NOT_CONFIGURED", "source_as_of": None,
            "source": None, "presentation_sha256": None, "presentation_state": "unavailable"}
        self.receipt = {"schema": "egohygiene.website.organization-intelligence-model-selection-receipt/v1",
            "contract_version": "1.0.0-alpha.1", "visibility": "public", "publication": "review-only",
            "producer": self.producer, "target": SUBJECT.TARGET, "evaluated_at": "2026-12-08T04:53:24Z",
            "export_manifest_sha256": None, "modules": {
                "core": {"state": "available", "code": "NONE", "source_as_of": "2026-12-08T04:28:27Z",
                    "source": {"repository": "egohygiene/ethics", "revision": "b" * 40,
                        "workflow_path": ".github/workflows/synthetic-unit.yml", "run_id": 1, "run_attempt": 1},
                    "presentation_sha256": self.model, "presentation_state": "partial"},
                "audits": copy.deepcopy(unavailable), "sanity": copy.deepcopy(unavailable)}}
        self.manifest = {"schema": "egohygiene.website.organization-intelligence-export/v1", "producer": self.producer, "target": SUBJECT.TARGET,
            "as_of": self.receipt["evaluated_at"], "models": {
                "core": {"state": "available", "presentation_sha256": self.model},
                "audits": {"state": "unavailable", "presentation_sha256": None},
                "sanity": {"state": "unavailable", "presentation_sha256": None}}}

    def bind(self, value=None):
        value = copy.deepcopy(self.receipt if value is None else value)
        manifest = encoded(self.manifest)
        manifest_sha = hashlib.sha256(manifest).hexdigest()
        value["export_manifest_sha256"] = manifest_sha
        receipt = encoded(value)
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("model-selection-receipt.json", receipt)
        raw = stream.getvalue()
        for name, content in (("selection.zip", raw), ("export-manifest.json", manifest),
                ("export-artifact.json", encoded({"created_at": "2026-12-08T04:54:00Z"})),
                ("selection-artifact.json", encoded({"created_at": "2026-12-08T04:54:01Z"}))):
            (self.root / name).write_bytes(content)
        return argparse.Namespace(archive=str(self.root / "selection.zip"), archive_sha256=SUBJECT.digest(raw),
            receipt_sha256=SUBJECT.digest(receipt), manifest_sha256=manifest_sha, producer_commit="a" * 40,
            export_manifest=str(self.root / "export-manifest.json"),
            export_artifact_metadata=str(self.root / "export-artifact.json"),
            selection_artifact_metadata=str(self.root / "selection-artifact.json"),
            output=str(self.root / "verified.json"))

    def verify(self, args):
        with patch.object(SUBJECT, "ROOT", self.root):
            return SUBJECT.verify(args)

    def test_actual_current30_scope_and_companion_with_newly_admitted_public_source(self):
        with patch.object(SUBJECT, "ROOT", self.root):
            names = SUBJECT.public_names()
        self.assertEqual(len(names), 30)
        self.assertIn("egohygiene/ethics", names)
        self.assertIn("egohygiene/relay", names)
        self.assertNotIn("egohygiene/egohygiene", names)
        args = self.bind()
        self.verify(args)
        verified = json.loads(Path(args.output).read_bytes())
        self.assertEqual(verified["modules"]["core"]["source"]["repository"], "egohygiene/ethics")
        self.assertEqual(verified["modules"]["core"]["presentation_state"], "partial")
        # Exercise the actual isolated workflow entrypoint against its committed
        # inventory too, rather than relying only on a patched module root.
        expected = Path(args.output).read_bytes()
        Path(args.output).unlink()
        arguments = [sys.executable, "-I", str(ROOT / "scripts/verify_intelligence_model_selection.py")]
        for key, value in vars(args).items():
            arguments.extend(["--" + key.replace("_", "-"), value])
        result = subprocess.run(arguments, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(args.output).read_bytes(), expected)

    def test_old_or_unknown_inventory_pin_cannot_admit_current_source(self):
        args = self.bind()
        for pin in ("c4e41df201500c5a00aa7b0e5e30cc4d8054f33eb39c842718266c70530175a9", "f" * 64):
            with self.subTest(pin=pin), patch.object(SUBJECT, "INVENTORY_SHA256", pin):
                with self.assertRaisesRegex(ValueError, "Model selection receipt binding denied"):
                    self.verify(args)
                self.assertFalse(Path(args.output).exists())

    def test_changed_inventory_bytes_do_not_gain_authority(self):
        args = self.bind()
        path = self.root / "docs/intelligence/repositories.source.json"
        path.write_bytes(self.inventory + b"\n")
        with self.assertRaises(ValueError):
            self.verify(args)
        self.assertFalse(Path(args.output).exists())

    def test_nonpublic_receipt_is_rejected_before_inventory_or_source_provenance(self):
        value = copy.deepcopy(self.receipt)
        value["visibility"] = "private"
        value["modules"] = "uninspected private content"
        args = self.bind(value)
        with patch.object(SUBJECT, "public_names", side_effect=AssertionError("scope must not be inspected")):
            with self.assertRaises(ValueError):
                self.verify(args)
        self.assertFalse(Path(args.output).exists())

    def test_protected_or_unknown_source_does_not_become_public(self):
        for repository in ("egohygiene/egohygiene", "synthetic-unlisted/source"):
            value = copy.deepcopy(self.receipt)
            value["modules"]["core"]["source"]["repository"] = repository
            args = self.bind(value)
            with self.subTest(repository=repository), self.assertRaises(ValueError):
                self.verify(args)
            self.assertFalse(Path(args.output).exists())

    def test_crossed_producer_manifest_or_receipt_digest_writes_no_output(self):
        for field, replacement in (("producer_commit", "c" * 40), ("manifest_sha256", "d" * 64),
                ("receipt_sha256", "e" * 64)):
            args = self.bind()
            setattr(args, field, replacement)
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.verify(args)
            self.assertFalse(Path(args.output).exists())


class OrganizationRoadmapCompanion(unittest.TestCase):
    def setUp(self):
        self.fixture = CurrentPublicCompanion()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.receipt = self.fixture.receipt
        self.manifest = self.fixture.manifest
        self.receipt["schema"] = "egohygiene.website.organization-intelligence-model-selection-receipt/v2"
        self.manifest["schema"] = "egohygiene.website.organization-intelligence-export/v2"
        self.manifest["module_as_of"] = {module: self.receipt["modules"][module]["source_as_of"]
            for module in SUBJECT.MODULES}
        self.model = {"state": "partial", "schema": "egohygiene.observatory.organization-roadmap/v1",
            "contract_version": "1.0.0-alpha.1", "input_sha256": "2" * 64,
            "presentation_sha256": "3" * 64, "as_of": "2026-12-08T04:00:00Z",
            "owner": {"repository": "egohygiene/observatory", "revision": "d" * 40}}
        self.manifest["organization_roadmap"] = copy.deepcopy(self.model)
        self.receipt["organization_roadmap"] = {"model": copy.deepcopy(self.model), "selection": {
            "state": "available", "code": "NONE", "source_as_of": self.model["as_of"],
            "source": {"repository": "egohygiene/observatory", "revision": "e" * 40,
                "workflow_path": ".github/workflows/synthetic-roadmap.yml", "run_id": 2, "run_attempt": 1},
            "presentation_sha256": self.model["presentation_sha256"], "presentation_state": "partial"}}

    def bind(self):
        args = self.fixture.bind()
        args.export_profile = "v2"
        return args

    def test_exact_native_model_transport_source_and_original_clock(self):
        args = self.bind(); self.fixture.verify(args)
        retained = json.loads(Path(args.output).read_bytes())
        self.assertEqual(retained["organization_roadmap"]["model"], self.model)
        self.assertEqual(set(retained["modules"]), set(SUBJECT.MODULES))

    def test_three_module_original_clocks_and_null_states_join_exactly(self):
        original = copy.deepcopy(self.manifest["module_as_of"])
        for module in SUBJECT.MODULES:
            self.manifest["module_as_of"] = dict(original)
            self.manifest["module_as_of"][module] = "2026-12-08T04:29:27Z"
            args = self.bind()
            with self.subTest(module=module), self.assertRaises(ValueError): self.fixture.verify(args)
            self.assertFalse(Path(args.output).exists())
        for clocks in (None, {"core": original["core"]}, {**original, "organization_roadmap": None},
                {**original, "core": None}):
            self.manifest["module_as_of"] = clocks
            args = self.bind()
            with self.subTest(clocks=clocks), self.assertRaises(ValueError): self.fixture.verify(args)
            self.assertFalse(Path(args.output).exists())

    def test_native_denial_retains_selected_clock_and_redacts_module_source(self):
        original_receipt = copy.deepcopy(self.receipt)
        original_manifest = copy.deepcopy(self.manifest)
        for module in SUBJECT.MODULES:
            self.receipt.clear(); self.receipt.update(copy.deepcopy(original_receipt))
            self.manifest.clear(); self.manifest.update(copy.deepcopy(original_manifest))
            self.manifest["module_as_of"][module] = "2026-12-08T04:28:27Z"
            self.manifest["models"][module] = {"state": "unavailable", "presentation_sha256": None}
            record = {"state": "incompatible", "code": "OWNER_INPUT_DENIED", "source_as_of": None,
                "source": None, "presentation_sha256": None, "presentation_state": "incompatible"}
            self.receipt["modules"][module] = record
            args = self.bind(); self.fixture.verify(args); Path(args.output).unlink()
            for field, item in (("source", original_receipt["modules"]["core"]["source"]),
                    ("source_as_of", "2026-12-08T04:28:27Z"), ("presentation_state", "available"),
                    ("code", "INPUT_INCOMPATIBLE")):
                self.receipt["modules"][module] = {**record, field: item}
                args = self.bind()
                with self.subTest(module=module, field=field), self.assertRaises(ValueError): self.fixture.verify(args)
                self.assertFalse(Path(args.output).exists())
            self.receipt["modules"][module] = record
            self.manifest["module_as_of"][module] = None
            args = self.bind()
            with self.assertRaises(ValueError): self.fixture.verify(args)

    def test_default_v1_cannot_admit_v2_and_v2_cannot_admit_v1(self):
        args = self.bind(); args.export_profile = "v1"
        with self.assertRaises(ValueError): self.fixture.verify(args)
        self.receipt["schema"] = self.receipt["schema"].replace("/v2", "/v1")
        args = self.bind()
        with self.assertRaises(ValueError): self.fixture.verify(args)

    def test_crossed_native_input_owner_presentation_or_original_clock_denied(self):
        original = copy.deepcopy(self.receipt)
        for field in ("input_sha256", "owner", "presentation_sha256", "as_of"):
            self.receipt.clear(); self.receipt.update(copy.deepcopy(original))
            self.receipt["organization_roadmap"]["model"][field] = None
            args = self.bind()
            with self.subTest(field=field), self.assertRaises(ValueError): self.fixture.verify(args)
            self.assertFalse(Path(args.output).exists())
        for field, item in (("source_as_of", "2026-12-08T04:01:00Z"),
                ("presentation_state", "available"), ("presentation_sha256", "f" * 64)):
            self.receipt.clear(); self.receipt.update(copy.deepcopy(original))
            self.receipt["organization_roadmap"]["selection"][field] = item
            args = self.bind()
            with self.subTest(field=field), self.assertRaises(ValueError): self.fixture.verify(args)
            self.assertFalse(Path(args.output).exists())

    def test_unavailable_native_binding_is_explicit_and_core_stays_closed(self):
        model = self.manifest["organization_roadmap"]
        model.update(state="unavailable", input_sha256=None, presentation_sha256=None, as_of=None)
        model["owner"]["revision"] = None
        self.receipt["organization_roadmap"] = {"model": copy.deepcopy(model), "selection":
            copy.deepcopy(self.receipt["modules"]["audits"])}
        args = self.bind(); self.fixture.verify(args)
        Path(args.output).unlink()
        self.receipt["modules"]["organization_roadmap"] = {}
        args = self.bind()
        with self.assertRaises(ValueError): self.fixture.verify(args)

    def test_private_roadmap_source_denied_without_output_or_disclosure(self):
        self.receipt["organization_roadmap"]["selection"]["source"]["repository"] = "egohygiene/egohygiene"
        args = self.bind()
        arguments = [sys.executable, "-I", str(ROOT / "scripts/verify_intelligence_model_selection.py")]
        for key, value in vars(args).items(): arguments.extend(["--" + key.replace("_", "-"), value])
        result = subprocess.run(arguments, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "Public model selection receipt denied; deployment remains disabled\n")
        self.assertFalse(Path(args.output).exists())


if __name__ == "__main__":
    unittest.main()
