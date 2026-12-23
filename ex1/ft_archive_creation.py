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
            return
        finally:
            if file is not None:
                file.close()
                print(f"File '{sys.argv[1]}' closed.")

        print("\nTransform data:")
        print("---\n")

        new_content = ""
        for i in range(len(content)):
            if content[i] == '\n':
                new_content += '#' + '\n'
            else:
                new_content += content[i]
        if content:
            if content[-1:] != '\n':
                new_content += '#'
        print(new_content)

        print("---")
        new_filename = input("Enter a new file name (or empty): ")
        if new_filename:
            new_file: typing.IO | None = None
            try:
                print(f"Saving data to '{new_filename}'")
                new_file = open(new_filename, "w")
                new_file.write(new_content)
                print(f"Data saved in file '{new_filename}'")
            except (PermissionError, FileNotFoundError,
                    IsADirectoryError) as error:
                print(f"Error saving file '{new_filename}': {error}")
                return
            finally:
                if new_file is not None:
                    new_file.close()
        else:
            print("Not saving data.")
    else:
        print("Usage: ft_ancient_text.py <file>")


if __name__ == "__main__":
    main()
