# Task 02 - Structured Output

A small Python application that asks an OpenAI model for structured student-profile data and only returns data that passes strict Pydantic validation.

## Requirements covered

- **Schema:** `src/schema.py` defines the required fields and types.
- **Validation:** Pydantic rejects invalid types, out-of-range ages, and unexpected fields.
- **Retry / repair:** `src/generator.py` retries up to three times and includes validation feedback in the next attempt.
- **Typed result:** the function returns a `StudentProfile` object, or raises an error. It never returns unvalidated model output.

## Setup

1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env`.
5. Put your OpenAI API key in `.env`. Do not publish `.env`.

## Run

```bash
python src/main.py
```

Example request:

```text
Create an example student profile named Fayaaz, age 18,
studying Computer Science, with Python, Java and SQL skills.
```

The model's response is parsed against the `StudentProfile` schema and validated again before it is printed as JSON.

## Run validation tests (no API key needed)

```bash
pytest -q
```

These tests check valid data and reject invalid age, wrong types, and extra fields.

## Project structure

```text
task-02-structured-output/
├── src/
│   ├── main.py
│   ├── schema.py
│   └── generator.py
├── tests/
│   └── test_schema.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Safety note

The application returns a typed, validated object only after successful validation. If generation fails after three attempts, it raises an error instead of returning invalid data. API usage may incur charges depending on your OpenAI account.
