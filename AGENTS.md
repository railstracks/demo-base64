# AGENTS.md — demo-base64

## Project Overview

`demo-base64` is a simple command-line tool for Base64 encoding and decoding, implemented in Python.

## Tool Name

`b64tool.py`

## Operation Modes

### Encode

```bash
python3 b64tool.py encode <input>
```

Encodes the input string to Base64.

**Example:**
```bash
$ python3 b64tool.py encode "Hello, World!"
SGVsbG8sIFdvcmxkIQ==
```

### Decode

```bash
python3 b64tool.py decode <input>
```

Decodes a Base64 string back to plaintext.

**Example:**
```bash
$ python3 b64tool.py decode "SGVsbG8sIFdvcmxkIQ=="
Hello, World!
```

## Requirements

- Python 3.10+
- No external dependencies (use standard library only)

## File Structure

```
demo-base64/
├── AGENTS.md          # This file
├── README.md          # User documentation
├── b64tool.py         # Main CLI tool
└── tests/
    └── test_b64tool.py  # Unit tests
```

## Error Handling

- Invalid arguments → print usage and exit with code 1
- Decode input that is not valid Base64 → print error message and exit with code 1
- Empty input → print error message and exit with code 1

## Testing

Tests should cover:
- Encoding plaintext strings
- Decoding Base64 strings
- Round-trip (encode then decode returns original)
- Error cases (invalid Base64, missing arguments)

Run tests with:
```bash
python3 -m pytest tests/
```

## Code Style

- Follow PEP 8
- Include docstrings for functions
- Type hints preferred but not required
