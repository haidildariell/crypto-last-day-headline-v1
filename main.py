"""Write the chosen one-line newspaper headline to /output/entry.txt.

Headline for the make.fun bounty "The Headline From Crypto's Last Day":
a single line, 1-200 UTF-8 characters, no explanation attached.
"""
import os

HEADLINE = 'Bitcoin Zero; Guy Who Said "Have Fun Staying Poor" Now Rents Room From Poor'

OUTPUT_PATH = "/output/entry.txt"


def validate_headline(text):
    """A bounty headline must be one line of 1-200 UTF-8 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError("headline must be 1-200 characters long")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    text.encode("utf-8")  # reject surrogates / unencodable text early
    return text


def write_headline(text, path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return len(text)


def main():
    headline = validate_headline(HEADLINE)
    count = write_headline(headline)
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))


if __name__ == "__main__":
    main()
