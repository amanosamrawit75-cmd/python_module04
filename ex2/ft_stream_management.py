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
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        sys.stderr.flush()
        return None


def transform_content(content: str) -> str:
    lines: list[str] = content.splitlines()
    transformed: list[str] = [line + "#" for line in lines]
    return "\n".join(transformed) + "\n"


def save_file(filename: str, content: str) -> bool:
    print(f"Saving data to '{filename}'")
    file: typing.IO | None = None
    try:
        file = open(filename, "w")
        file.write(content)
        file.close()
        print(f"Data saved in file '{filename}'.")
        return True
    except OSError as e:
        if file is not None:
            file.close()
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        sys.stderr.flush()
        return False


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

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    dest: str = sys.stdin.readline().rstrip("\n")

    if not dest:
        print("Not saving data.")
    else:
        saved: bool = save_file(dest, new_content)
        if not saved:
            print("Data not saved.")


main()
