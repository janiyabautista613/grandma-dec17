# SPDX-License-Identifier: MIT
"""Gate checks: 1-120 chars, one line, grandma voice present."""

from main import LINE


def test_length_gate():
    assert 1 <= len(LINE) <= 120


def test_single_line():
    assert "\n" not in LINE
    assert LINE.strip() == LINE


def test_grandma_voice():
    lowered = LINE.lower()
    assert "sweetie" in lowered
    assert "bible" in lowered


if __name__ == "__main__":
    test_length_gate()
    test_single_line()
    test_grandma_voice()
    print(f"ok: {len(LINE)} chars")
    print(LINE)
