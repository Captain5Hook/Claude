import tempfile
import unittest
from pathlib import Path

from claude_oss_kit.cli import REQUIRED_FILES, check_repo, main


class TestOssCheck(unittest.TestCase):
    def test_all_files_present(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in REQUIRED_FILES:
                (root / name).write_text("ok", encoding="utf-8")
            self.assertEqual(check_repo(root), [])
            self.assertEqual(main([str(root)]), 0)

    def test_missing_files_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# Test", encoding="utf-8")
            missing = check_repo(root)
            self.assertIn("LICENSE", missing)
            self.assertEqual(main([str(root)]), 1)


if __name__ == "__main__":
    unittest.main()
