"""dev 分支新增的测试文件：覆盖分支开发中的新增功能。"""
import unittest


def normalize_name(name):
    return name.strip().title()


class TestDevFeature(unittest.TestCase):
    def test_normalize_name(self):
        self.assertEqual(normalize_name("  git  "), "Git")

    def test_normalize_name_empty(self):
        self.assertEqual(normalize_name(""), "")

    def test_normalize_name_mixed_case(self):
        self.assertEqual(normalize_name("hELLo wORLD"), "Hello World")


if __name__ == "__main__":
    unittest.main()
