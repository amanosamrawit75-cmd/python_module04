import sys
import typing


def read_file(filename: str) -> str | None:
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
        return content
    except OSError as e:
        if file is not None:
            file.close()
        print(f"Error opening file '{filename}': {e}")
        return None


def transform_content(content: str) -> str:
    lines: list[str] = content.splitlines()
    transformed: list[str] = [line + "#" for line in lines]
    return "\n".join(transformed) + "\n"


def save_file(filename: str, content: str) -> None:
    print(f"Saving data to '{filename}'")
    file: typing.IO | None = None
    try:
        file = open(filename, "w")
        file.write(content)
        file.close()
        print(f"Data saved in file '{filename}'.")
    except OSError as e:
        if file is not None:
            file.close()
        print(f"Error opening file '{filename}': {e}")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    content: str | None = read_file(sys.argv[1])
    if content is None:
        return

    new_content: str = transform_content(content)
    print("\nTransform data:")
    print("---")
    print(new_content, end="")
    print("---")

    dest: str = input("Enter new file name (or empty): ")
    if not dest:
        print("Not saving data.")
    else:
        save_file(dest, new_content)


main()
