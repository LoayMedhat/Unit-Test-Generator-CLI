# Python Unit Test Generator CLI

A command-line tool that automatically generates `pytest` unit tests for Python functions using an LLM (powered by Groq).

## Prerequisites

- Python 3.11+
- A free [Groq API key](https://console.groq.com/keys)

## Setup

1. **Clone the repository**

   ```bash
   git clone <https://github.com/LoayMedhat/Unit-Test-Generator-CLI>
   cd CLI
   ```

2. **Install dependencies**

   ```bash
   pip install openai python-dotenv
   ```

3. **Configure your API key**

   Create a `.env` file in the project root:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

The tool accepts Python function source code via three input methods:

### 1. Inline code (`--code`)

```bash
python app.py --code "def add(a, b): return a + b"
```

### 2. From a file (`--file`)

```bash
python app.py --file my_functions.py
```

### 3. Via stdin (pipe)

```bash
echo "def add(a, b): return a + b" | python app.py
```

## Example

```bash
$ python app.py --code "def add(a, b): return a + b"

import pytest
from your_module import add

def test_add_typical_case():
    assert add(2, 3) == 5

def test_add_zero():
    assert add(0, 0) == 0

def test_add_negative():
    assert add(-2, -3) == -5
...
```

## How It Works

1. **Sanitization** — Input code is sanitized to strip comments, docstrings, and prompt injection patterns.
2. **Validation** — The code is validated to ensure it contains exactly one function definition.
3. **Test Generation** — The sanitized code is sent to the LLM, which returns `pytest`-compatible unit tests.

## Project Structure

| File             | Description                                      |
| ---------------- | ------------------------------------------------ |
| `app.py`         | CLI entry point and argument parsing              |
| `llm_client.py`  | LLM client (Groq API) and output validation       |
| `sanitizer.py`   | Source code sanitization against prompt injection  |
| `validator.py`   | Validates input contains a function definition     |
| `config.py`      | System prompt definition for the LLM               |
