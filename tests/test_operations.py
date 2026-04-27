"""``arithmetic.operations`` 단위 테스트."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

# 프로젝트 루트의 src 를 import 경로에 추가 (패키지 설치 없이 실행)
_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_ROOT / "src"))

from arithmetic.operations import add, divide, multiply, subtract


class TestAdd(unittest.TestCase):
    def test_integers(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_negative(self) -> None:
        self.assertEqual(add(-1, 1), 0)

    def test_floats(self) -> None:
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=7)


class TestSubtract(unittest.TestCase):
    def test_basic(self) -> None:
        self.assertEqual(subtract(10, 3), 7)

    def test_negative_result(self) -> None:
        self.assertEqual(subtract(1, 5), -4)


class TestMultiply(unittest.TestCase):
    def test_basic(self) -> None:
        self.assertEqual(multiply(4, 5), 20)

    def test_by_zero(self) -> None:
        self.assertEqual(multiply(100, 0), 0)


class TestDivide(unittest.TestCase):
    def test_basic(self) -> None:
        self.assertEqual(divide(10, 2), 5)

    def test_float(self) -> None:
        self.assertAlmostEqual(divide(1, 3), 1 / 3, places=10)

    def test_divide_by_zero_raises(self) -> None:
        with self.assertRaises(ZeroDivisionError) as ctx:
            divide(1, 0)
        self.assertIn("0으로 나눌 수 없습니다", str(ctx.exception))

    def test_zero_dividend_ok(self) -> None:
        self.assertEqual(divide(0, 5), 0.0)


if __name__ == "__main__":
    unittest.main()
