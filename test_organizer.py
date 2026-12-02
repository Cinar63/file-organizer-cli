import json
import tempfile
import unittest
from pathlib import Path

from organizer import find_category, load_categories, organize_folder


class TestOrganizer(unittest.TestCase):
    def test_find_category_case_insensitive(self) -> None:
        categories = load_categories(None)
        self.assertEqual(find_category(".PDF", categories), "Documents")
        self.assertEqual(find_category(".png", categories), "Images")
        self.assertEqual(find_category(".unknownext", categories), "Other")

    def test_load_custom_config(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cfg_path = Path(tmp) / "custom.json"
            cfg_path.write_text(
                json.dumps({"categories": {"Scripts": ["py", ".sh"]}}),
                encoding="utf-8",
            )
            loaded = load_categories(cfg_path)
            self.assertIn(".py", loaded["Scripts"])
            self.assertIn(".sh", loaded["Scripts"])

    def test_dry_run_does_not_move_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            sample = folder / "notes.txt"
            sample.write_text("hello", encoding="utf-8")

            categories = load_categories(None)
            summary, _ = organize_folder(folder, categories=categories, dry_run=True)

            self.assertEqual(summary, {"Documents": 1})
            self.assertTrue(sample.exists())
            self.assertFalse((folder / "Documents" / "notes.txt").exists())

    def test_organize_and_handle_name_collision(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            doc_dir = folder / "Documents"
            doc_dir.mkdir()
            (doc_dir / "report.pdf").write_text("existing", encoding="utf-8")
            (folder / "report.pdf").write_text("new", encoding="utf-8")

            categories = load_categories(None)
            summary, _ = organize_folder(folder, categories=categories, dry_run=False)

            self.assertEqual(summary, {"Documents": 1})
            self.assertTrue((doc_dir / "report.pdf").exists())
            self.assertTrue((doc_dir / "report_1.pdf").exists())


if __name__ == "__main__":
    unittest.main()
