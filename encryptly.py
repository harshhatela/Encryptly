"""
Encryptly — Secret Code Generator
==================================
A Caesar-cipher command-line tool that encodes and decodes messages
by shifting letters of the alphabet by a user-chosen number of positions.

Usage:
    python encryptly.py

Author: Encryptly Project
"""

import sys
import io

# Reconfigure stdout and stderr to UTF-8 on Windows to avoid UnicodeEncodeError (cp1252) when printing emojis.
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except (AttributeError, io.UnsupportedOperation):
        pass


def encode(message: str, shift: int) -> str:
    """
    Encode a plain-text message using a Caesar cipher.

    Each letter is shifted *forward* in the alphabet by ``shift`` positions.
    Non-letter characters (spaces, punctuation, digits, etc.) are passed
    through unchanged.

    Args:
        message: The plain-text string to encode.
        shift:   How many positions to shift each letter forward.
                 Can be any integer — negatives and values > 26 are handled
                 automatically via modulo arithmetic.

    Returns:
        The encoded string with every letter shifted forward.
    """

    # Normalize the shift to the 0-25 range so we never have to worry about
    # huge or negative values later.  Python's ``%`` always returns a
    # non-negative result when the divisor is positive, so this is safe.
    shift = shift % 26

    result = []  # We'll build the output character-by-character.

    for char in message:
        if char.isalpha():
            # Pick the correct ASCII base: 'A' (65) for uppercase,
            # 'a' (97) for lowercase.  This lets us work in 0-25 space
            # regardless of case.
            base = ord('A') if char.isupper() else ord('a')

            # 1. Subtract the base to get a 0-25 index.
            # 2. Add the shift.
            # 3. Modulo 26 to wrap around the end of the alphabet
            #    (e.g. 'Z' + 2  →  25 + 2 = 27  →  27 % 26 = 1  →  'B').
            # 4. Add the base back to get a valid ASCII code point.
            shifted_char = chr((ord(char) - base + shift) % 26 + base)

            result.append(shifted_char)
        else:
            # Spaces, punctuation, digits, symbols — keep as-is.
            result.append(char)

    return ''.join(result)


def decode(message: str, shift: int) -> str:
    """
    Decode a Caesar-cipher message back to the original plain text.

    This is the exact reverse of ``encode``: it shifts every letter
    *backward* by ``shift`` positions.  Internally we just call ``encode``
    with the negated shift, so the core logic lives in only one place.

    Args:
        message: The encoded/cipher string to decode.
        shift:   The same shift value that was used to encode the message.

    Returns:
        The original plain-text string.
    """

    # Shifting backward by N is the same as shifting forward by -N.
    # ``encode`` already normalizes via mod 26, so negatives are fine.
    return encode(message, -shift)


# ---------------------------------------------------------------------------
#  Input helpers — each returns None on bad input so the menu can handle it.
# ---------------------------------------------------------------------------

def get_message() -> str | None:
    """
    Prompt the user for a message and validate that it isn't empty.

    Returns:
        The message string, or ``None`` if the input was blank/whitespace.
    """

    message = input("Enter your message: ")

    # Reject empty or whitespace-only input with a friendly error.
    if not message.strip():
        print("\n⚠  Error: Message cannot be empty. Please try again.\n")
        return None

    return message


def get_shift() -> int | None:
    """
    Prompt the user for a shift number and validate that it's an integer.

    Returns:
        The shift value as an ``int``, or ``None`` if the input was invalid.
    """

    raw = input("Enter the shift number (integer): ")

    try:
        return int(raw)
    except ValueError:
        # Catches letters, floats typed as "3.5", empty strings, etc.
        print(f"\n⚠  Error: '{raw}' is not a valid integer. Please try again.\n")
        return None


# ---------------------------------------------------------------------------
#  Menu / main loop
# ---------------------------------------------------------------------------

def menu() -> None:
    """
    Display the main menu and loop until the user chooses to exit.

    Options:
        1 — Encode a message
        2 — Decode a message
        3 — Exit the program

    Invalid menu choices are caught and the user is prompted again.
    """

    while True:
        # Print the menu banner on every iteration so it's always visible.
        print("=" * 45)
        print("       🔐  ENCRYPTLY — Secret Codes  🔐")
        print("=" * 45)
        print("  1 ➤  Encode a message")
        print("  2 ➤  Decode a message")
        print("  3 ➤  Exit")
        print("-" * 45)

        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            # --- ENCODE FLOW ---
            print("\n--- Encode Mode ---\n")

            message = get_message()
            if message is None:
                continue  # Bad input → restart the menu loop.

            shift = get_shift()
            if shift is None:
                continue

            encoded = encode(message, shift)
            print(f"\n✅  Encoded message: {encoded}\n")

        elif choice == "2":
            # --- DECODE FLOW ---
            print("\n--- Decode Mode ---\n")

            message = get_message()
            if message is None:
                continue

            shift = get_shift()
            if shift is None:
                continue

            decoded = decode(message, shift)
            print(f"\n✅  Decoded message: {decoded}\n")

        elif choice == "3":
            # --- EXIT ---
            print("\nGoodbye! Stay secret. 🤫\n")
            break  # Exit the while-loop (and the program).

        else:
            # Anything other than 1, 2, or 3 is an invalid menu choice.
            print(f"\n⚠  Error: '{choice}' is not a valid option. "
                  "Please enter 1, 2, or 3.\n")


def main() -> None:
    """
    Entry point for Encryptly.

    Prints a welcome message and hands control to the menu loop.
    """

    print("\n🔐  Welcome to Encryptly — the Secret Code Generator!\n")
    menu()


# Only run when executed directly (not when imported as a module).
if __name__ == "__main__":
    main()
