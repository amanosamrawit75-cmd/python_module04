import sys
import typing


def read_file(filename: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")
    file: typing.IO | None = None
    try:
        file = open(filename)
        content: str = file.read()
        file.close()
        print("---")
        print(content, end="")
        print("---")
        print(f"File '{filename}' closed.")
    except OSError as e:
        if file is not None:
            file.close()
        print(f"Error opening file '{filename}': {e}")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    read_file(sys.argv[1])


main()
