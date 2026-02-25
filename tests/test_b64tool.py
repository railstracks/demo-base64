"""Tests for b64tool CLI behavior and helpers."""

from __future__ import annotations

import pytest

import b64tool


def test_encode_plaintext() -> None:
    """Encoding plaintext should produce expected Base64 output."""
    assert b64tool.main(["encode", "Hello"]) == 0


def test_decode_base64(capsys: pytest.CaptureFixture[str]) -> None:
    """Decoding Base64 should return the original plaintext."""
    code = b64tool.main(["decode", "SGVsbG8="])
    captured = capsys.readouterr()

    assert code == 0
    assert captured.out.strip() == "Hello"
    assert captured.err == ""


def test_encode_prints_expected_output(capsys: pytest.CaptureFixture[str]) -> None:
    """Encode mode prints valid Base64 output."""
    code = b64tool.main(["encode", "Hello"])
    captured = capsys.readouterr()

    assert code == 0
    assert captured.out.strip() == "SGVsbG8="
    assert captured.err == ""


def test_round_trip() -> None:
    """Encoding then decoding should return original input."""
    original = "Hello, World!"
    encoded = b64tool.encode_input(original)
    decoded = b64tool.decode_input(encoded)

    assert decoded == original


def test_invalid_base64_exits_with_error(capsys: pytest.CaptureFixture[str]) -> None:
    """Invalid Base64 input should return code 1 and print an error."""
    code = b64tool.main(["decode", "not-valid-base64??"])
    captured = capsys.readouterr()

    assert code == 1
    assert "Error:" in captured.err
    assert "invalid Base64" in captured.err


def test_missing_arguments_exits_with_usage(capsys: pytest.CaptureFixture[str]) -> None:
    """Missing arguments should print usage and exit code 1."""
    code = b64tool.main([])
    captured = capsys.readouterr()

    assert code == 1
    assert b64tool.USAGE in captured.err


def test_empty_input_exits_with_error(capsys: pytest.CaptureFixture[str]) -> None:
    """Empty input should return code 1 and print an explicit message."""
    code = b64tool.main(["encode", ""])
    captured = capsys.readouterr()

    assert code == 1
    assert "input cannot be empty" in captured.err
