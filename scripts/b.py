#!/usr/bin/env python3

import ast
import os
import sys


def read_filenames(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [ast.literal_eval(line.strip()) for line in f if line.strip()]


def rename_files(old_file, new_file, root="."):
    old_names = read_filenames(old_file)
    new_names = read_filenames(new_file)

    if len(old_names) != len(new_names):
        raise ValueError(
            f"Les deux fichiers contiennent un nombre différent de noms "
            f"({len(old_names)} contre {len(new_names)})."
        )

    for old_name, new_name in zip(old_names, new_names):
        old_path = os.path.join(root, old_name)
        new_path = os.path.join(root, new_name)

        if not os.path.isfile(old_path):
            print(f"ERREUR : fichier introuvable : {old_path}")
            continue

        if os.path.exists(new_path):
            print(f"ERREUR : destination existe déjà : {new_path}")
            continue

        os.makedirs(os.path.dirname(new_path) or ".", exist_ok=True)

        print(f"{old_name} -> {new_name}")
        os.rename(old_path, new_path)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        print(
            f"Usage : {sys.argv[0]} <anciens.txt> <nouveaux.txt> [racine]",
            file=sys.stderr,
        )
        sys.exit(1)

    old_file = sys.argv[1]
    new_file = sys.argv[2]
    root = sys.argv[3] if len(sys.argv) == 4 else "."

    rename_files(old_file, new_file, root)

