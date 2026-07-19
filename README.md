# Encryptly — Secret Code Generator 🔐

A simple Python command-line tool that **encodes** and **decodes** messages using a [Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher).  
Letters are shifted forward (to encode) or backward (to decode) by a number you choose. Everything else — spaces, punctuation, digits — stays exactly where it is.

## How to run

```bash
python encryptly.py
```

> **Requires:** Python 3.10+ (standard library only — no packages to install).

## Example interactions

### Encoding a message

```
🔐  Welcome to Encryptly — the Secret Code Generator!

=============================================
       🔐  ENCRYPTLY — Secret Codes  🔐
=============================================
  1 ➤  Encode a message
  2 ➤  Decode a message
  3 ➤  Exit
---------------------------------------------
Choose an option (1/2/3): 1

--- Encode Mode ---

Enter your message: Hello, World! 123
Enter the shift number (integer): 5

✅  Encoded message: Mjqqt, Btwqi! 123
```

### Decoding it back

```
Choose an option (1/2/3): 2

--- Decode Mode ---

Enter your message: Mjqqt, Btwqi! 123
Enter the shift number (integer): 5

✅  Decoded message: Hello, World! 123
```

### Wraparound example

```
Enter your message: XYZ xyz
Enter the shift number (integer): 3

✅  Encoded message: ABC abc
```

## Project structure

```
encryptly.py   ← single script with all logic
README.md      ← this file
```

## License

Free to use for learning and personal projects.
