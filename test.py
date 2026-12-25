"""dev 分支修改的测试示例：基础工具函数及对应单元测试。"""
import unittest


def add(a, b):
    return a + b


def greet(name="World"):
    return "Hello, " + name


class TestBaseUtils(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative(self):
        self.assertEqual(add(-1, 1), 0)

    def test_greet(self):
        self.assertEqual(greet("Git"), "Hello, Git")


if __name__ == "__main__":
    unittest.main()
