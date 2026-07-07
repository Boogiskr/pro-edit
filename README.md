# pro-edit

A tiny Python utility for text editing helpers.

## Features

- `truncate(text, max_length)` — shorten text to `max_length` characters and append `...` when it was cut off.

## Usage

```python
from proedit.text import truncate

truncate("Hello, world!", 8)  # "Hello, ..."
```

## Development

```bash
pip install -r requirements.txt
pytest
```
