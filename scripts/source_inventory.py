#!/usr/bin/env python3
"""Count source-like lines across shallow submodules.

This is an approximate physical line counter for study inventory, not a strict
SLOC tool. It excludes binary/blob-heavy path classes documented in
Docs/binary-proprietary-policy.md.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys


ROOT = pathlib.Path(__file__).resolve().parents[1]

CODE_EXTENSIONS = {
    ".c",
    ".h",
    ".cc",
    ".cpp",
    ".cxx",
    ".hpp",
    ".hh",
    ".hxx",
    ".m",
    ".mm",
    ".rs",
    ".go",
    ".py",
    ".sh",
    ".bash",
    ".zsh",
    ".fish",
    ".pl",
    ".pm",
    ".rb",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".mjs",
    ".cjs",
    ".java",
    ".kt",
    ".kts",
    ".cs",
    ".swift",
    ".vala",
    ".vapi",
    ".lua",
    ".php",
    ".asm",
    ".s",
    ".S",
    ".inc",
    ".qml",
    ".qbs",
    ".ui",
    ".glsl",
    ".vert",
    ".frag",
    ".comp",
    ".geom",
    ".tesc",
    ".tese",
    ".proto",
    ".idl",
    ".y",
    ".yy",
    ".l",
    ".ll",
    ".awk",
    ".sed",
    ".meson",
    ".cmake",
    ".mk",
    ".mak",
    ".am",
    ".ac",
    ".in",
    ".service",
    ".socket",
    ".timer",
    ".rules",
    ".policy",
    ".desktop",
    ".xml",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".conf",
}

CODE_NAMES = {
    "Makefile",
    "makefile",
    "GNUmakefile",
    "Kbuild",
    "Kconfig",
    "meson.build",
    "meson_options.txt",
    "CMakeLists.txt",
    "configure.ac",
    "configure",
    "autogen.sh",
    "PKGBUILD",
    "Dockerfile",
    "Containerfile",
}

BINARY_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".icns",
    ".pdf",
    ".zip",
    ".gz",
    ".xz",
    ".bz2",
    ".zst",
    ".7z",
    ".tar",
    ".jar",
    ".war",
    ".class",
    ".o",
    ".a",
    ".so",
    ".dylib",
    ".dll",
    ".exe",
    ".bin",
    ".dat",
    ".ttf",
    ".otf",
    ".woff",
    ".woff2",
    ".mp3",
    ".mp4",
    ".mov",
    ".avi",
    ".wav",
    ".flac",
    ".fw",
    ".ucode",
    ".rom",
    ".fd",
    ".dtb",
    ".dtbo",
    ".qsb",
    ".spv",
}

EXCLUDED_PATH_PARTS = {"pc-bios"}


def run(args: list[str], cwd: pathlib.Path = ROOT) -> str:
    return subprocess.check_output(args, cwd=cwd, text=True)


def submodule_paths() -> list[str]:
    lines = run(["git", "config", "--file", ".gitmodules", "--get-regexp", "path"]).splitlines()
    return [line.split(" ", 1)[1] for line in lines]


def is_text(path: pathlib.Path) -> bool:
    try:
        data = path.read_bytes()[:8192]
    except OSError:
        return False
    if b"\0" in data:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        try:
            data.decode("latin-1")
        except UnicodeDecodeError:
            return False
    return True


def count_lines(path: pathlib.Path) -> int:
    try:
        with path.open("rb") as handle:
            return sum(1 for _ in handle)
    except OSError:
        return 0


def should_skip_binary(path: pathlib.Path) -> bool:
    if EXCLUDED_PATH_PARTS.intersection(path.relative_to(ROOT).parts):
        return True
    return path.suffix.lower() in BINARY_EXTENSIONS


def main() -> int:
    rows = []
    for submodule in submodule_paths():
        sub_path = ROOT / submodule
        raw_files = subprocess.check_output(["git", "ls-files", "-z"], cwd=sub_path)
        files = [item.decode("utf-8", "surrogateescape") for item in raw_files.split(b"\0") if item]

        total_files = text_files = text_lines = code_files = code_lines = binary_skipped = 0
        for rel in files:
            total_files += 1
            path = sub_path / rel
            if should_skip_binary(path):
                binary_skipped += 1
                continue
            if not path.exists() or not path.is_file():
                continue
            if not is_text(path):
                binary_skipped += 1
                continue

            lines = count_lines(path)
            text_files += 1
            text_lines += lines
            if path.suffix in CODE_EXTENSIONS or path.name in CODE_NAMES:
                code_files += 1
                code_lines += lines

        rows.append((submodule, total_files, text_files, text_lines, code_files, code_lines, binary_skipped))

    print("path\tfiles\ttext_files\ttext_lines\tcode_files\tcode_lines\tbinary_skipped")
    for row in rows:
        print("\t".join(map(str, row)))
    print(
        "TOTAL\t{}\t{}\t{}\t{}\t{}\t{}".format(
            sum(row[1] for row in rows),
            sum(row[2] for row in rows),
            sum(row[3] for row in rows),
            sum(row[4] for row in rows),
            sum(row[5] for row in rows),
            sum(row[6] for row in rows),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
