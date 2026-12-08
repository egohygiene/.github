"""Independent controller navigation inputs cannot be taken from candidate bytes."""
import copy
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("navigation_pages_owner", ROOT / "scripts/organization_intelligence_pages.py")
pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages)


class NavigationOwnerSelection(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.value = {"navigation": {"assessed_at": "2026-12-08T00:30:00Z"}}
        for kind, repository, name in (("directory", "egohygiene/.github", "docs/intelligence/repository-directory.json"),
                ("publications", "egohygiene/egohygiene.io", "publication/sources/publications.json")):
            p = self.root / name; p.parent.mkdir(parents=True, exist_ok=True)
            raw = ('{"retained":"' + kind + '"}\n').encode(); p.write_bytes(raw)
            self.value["navigation"][kind] = {"repository": repository, "revision": "a" * 40,
                "path": "docs/source.json", "local_path": name, "sha256": pages.digest(raw)}

    def selected(self, value=None):
        with patch.object(pages, "ROOT", self.root):
            return pages.navigation_inputs(self.value if value is None else value)

    def test_retains_exact_independent_bytes_and_original_assessment(self):
        selected = self.selected()
        self.assertEqual(selected["navigation_as_of"], "2026-12-08T00:30:00Z")
        for kind in ("directory", "publications"):
            source = self.value["navigation"][kind]
            self.assertEqual(pages.digest(selected["navigation_" + kind]), source["sha256"])
            (self.root / source["local_path"]).write_text("later swap")
            self.assertNotEqual(selected["navigation_" + kind], b"later swap")

    def test_legacy_absence_keeps_previous_native_call_signature(self):
        self.assertEqual(self.selected({}), {})

    def test_changed_inputs_missing_pairs_or_unreviewed_fields_fail(self):
        for change in ("hash", "missing", "extra", "clock"):
            value = copy.deepcopy(self.value)
            if change == "hash": value["navigation"]["directory"]["sha256"] = "0" * 64
            if change == "missing": del value["navigation"]["publications"]
            if change == "extra": value["navigation"]["directory"]["authority"] = "candidate"
            if change == "clock": value["navigation"]["assessed_at"] = "2099-01-01T00:00:00Z"
            with self.subTest(change=change), self.assertRaises(ValueError): self.selected(value)

    def test_candidate_paths_wrong_owner_and_mutable_refs_fail(self):
        for field, item in (("local_path", ".cache/export/site/policy.json"), ("local_path", "../outside.json"),
                ("repository", "unrelated/owner"), ("revision", "main"), ("path", "../source.json")):
            value = copy.deepcopy(self.value); value["navigation"]["directory"][field] = item
            with self.subTest(field=field, item=item), self.assertRaises(ValueError): self.selected(value)

    def test_symlink_or_changed_source_bytes_fail_before_candidate_intake(self):
        source = self.value["navigation"]["publications"]
        path = self.root / source["local_path"]; path.write_text("changed")
        with self.assertRaises(ValueError): self.selected()
        path.unlink(); path.symlink_to(self.root / "docs/intelligence/repository-directory.json")
        with self.assertRaises(ValueError): self.selected()

    def test_review_action_and_retained_publisher_bind_the_same_inputs(self):
        value = json.loads((ROOT / "publication/organization-intelligence-selection.json").read_text())
        workflow = (ROOT / ".github/workflows/organization-intelligence-review.yml").read_text()
        selected = value["navigation"]
        self.assertIn("repository-intelligence-static-intake@" + value["owners"]["relay"]["revision"], workflow)
        for kind in ("directory", "publications"):
            source = selected[kind]
            self.assertRegex(workflow, r"(?m)^          navigation-" + kind + ": " + re.escape(source["local_path"]) + "$")
            self.assertRegex(workflow, r"(?m)^          navigation-" + kind + "-sha256: " + source["sha256"] + "$")
            self.assertIn(source["revision"], workflow)
        self.assertIn('navigation-as-of: "' + selected["assessed_at"] + '"', workflow)


if __name__ == "__main__":
    unittest.main()
