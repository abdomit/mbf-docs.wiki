#!/usr/bin/env python3

import os
import pprint
import sys


def list_files(root):
    result = []

    for dirpath, _, filenames in os.walk(root):
        for filename in filenames:
            full_path = os.path.join(dirpath, filename)
            relative_path = os.path.relpath(full_path, root)
            result.append(relative_path)

    return result


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <repertoire>", file=sys.stderr)
        sys.exit(1)

    root = sys.argv[1]

    if not os.path.isdir(root):
        print(f"Erreur : '{root}' n'est pas un répertoire.", file=sys.stderr)
        sys.exit(1)

    files = list_files(root)

    for value in files:
        print(f"{value!r}")

