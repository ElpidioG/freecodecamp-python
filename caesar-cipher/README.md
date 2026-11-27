# Caesar Cipher

freeCodeCamp Python workshop: **[Caesar Cipher](https://www.freecodecamp.org/learn/python-v9/workshop-caesar-cipher/step-1)**.

Encrypts and decrypts text with a Caesar cipher, which shifts every letter a fixed number of places through the alphabet.

## What it covers

- `caesar(text, shift, encrypt=True)` builds a shifted alphabet and translates the text, keeping upper/lower case
- Validates that the shift is an integer from 1 to 25
- `encrypt()` and `decrypt()` wrap `caesar()`

**Concepts:** String slicing, `str.maketrans`/`translate`, default parameters, validation

## Run it

```bash
python main.py
```
