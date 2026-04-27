"""
사칙연산 순수 로직.

입력: 두 피연산자 ``a``, ``b`` (실수; ``divide``에서는 ``b``가 분모).
출력: 연산 결과 ``float`` (``divide``에서 분모가 0이면 예외).
"""

from __future__ import annotations


def add(a: float, b: float) -> float:
    """덧셈: ``a + b``."""
    return a + b


def subtract(a: float, b: float) -> float:
    """뺄셈: ``a - b``."""
    return a - b


def multiply(a: float, b: float) -> float:
    """곱셈: ``a * b``."""
    return a * b


def divide(a: float, b: float) -> float:
    """나눗셈: ``a / b``. 분모 ``b``가 0이면 ``ZeroDivisionError``."""
    if b == 0:
        raise ZeroDivisionError(
            "0으로 나눌 수 없습니다. 분모(divisor, 두 번째 인자)는 0이 아니어야 합니다."
        )
    return a / b
