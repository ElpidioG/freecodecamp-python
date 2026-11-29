# Medical Data Validator

freeCodeCamp Python workshop: **[Medical Data Validator](https://www.freecodecamp.org/learn/python-v9/workshop-medical-data-validator/step-1)**.

Checks a list of patient records against validation rules and reports which fields are invalid.

## What it covers

- `validate(data)` checks that the input is a list or tuple of dictionaries with exactly the expected keys, compared as a set
- `find_invalid_records(**record)` unpacks each record and tests every field against a dictionary of constraints
- Regular expressions (`re.fullmatch`) validate patient and visit IDs case-insensitively
- Reports each bad field with its position and returns `True`/`False`

**Concepts:** Lists of dictionaries, sets, regular expressions, `**kwargs` unpacking, validation functions

## Run it

```bash
python main.py
```
