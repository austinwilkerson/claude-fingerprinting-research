"""Root-level unittest discovery module for findings/antigravity/ regression tests."""
from pathlib import Path
import unittest


def load_tests(loader, standard_tests, pattern):
    target = Path(__file__).resolve().parent / "findings" / "antigravity"
    sub_loader = unittest.TestLoader()
    return sub_loader.discover(
        start_dir=str(target),
        pattern="test_*.py",
        top_level_dir=str(target),
    )
