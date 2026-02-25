"""Command-line Base64 encoder/decoder."""

from __future__ import annotations

import base64
import binascii
import sys
from typing import Sequence

USAGE = "Usage: python3 b64tool.py <encode|decode> <input>"


def encode_input(value: str) -> str:
    """Return a Base64 representation of the provided UTF-8 string."""
    encoded = base64.b64encode(value.encode("utf-8"))
    return encoded.decode("ascii")


def decode_input(value: str) -> str:
    """Decode a Base64 string into UTF-8 plaintext.

    Raises:
        ValueError: If the provided string is not valid Base64 or does not decode
            to valid UTF-8 text.
    """
    try:
        decoded_bytes = base64.b64decode(value, validate=True)
    except binascii.Error as exc:
        raise ValueError("invalid Base64 input") from exc

    try:
        return decoded_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("decoded content is not valid UTF-8") from exc


def print_usage() -> None:
    """Print command usage to stderr."""
    print(USAGE, file=sys.stderr)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface and return an exit code."""
    args = list(argv if argv is not None else sys.argv[1:])

    if len(args) != 2:
        print_usage()
        return 1

    mode, raw_input = args
    if raw_input == "":
        print("Error: input cannot be empty", file=sys.stderr)
        return 1

    if mode == "encode":
        print(encode_input(raw_input))
        return 0

    if mode == "decode":
        try:
            print(decode_input(raw_input))
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        return 0

    print_usage()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
