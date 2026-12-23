#!/usr/bin/env python3
import sys
import typing


def main() -> None:

    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery ===")
        file: typing.IO | None = None
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            file = open(sys.argv[1])
            content = file.read()

            print("---\n")
            print(content)
            print("\n---")

        except (FileNotFoundError, PermissionError,
                IsADirectoryError) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
        finally:
            if file is not None:
                file.close()
                print(f"File '{sys.argv[1]}' closed.")
    else:
        print("Usage: ft_ancient_text.py <file>")


if __name__ == "__main__":
    main()
