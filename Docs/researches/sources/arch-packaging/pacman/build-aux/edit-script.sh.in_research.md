# Research: sources/arch-packaging/pacman/build-aux/edit-script.sh.in

- Purpose: Template-time transformation script that substitutes build/install placeholders into script files, then optionally sets file mode.
- Important symbols/config:
  - Positional args: `input`, `output`, `mode`.
  - Central `sed` pipeline replacing tokens like `@rootdir[@]`, `@localedir[@]`, `@PACKAGE_VERSION[@]`, `@BUILDSCRIPT[@]` with configured values.
  - First-line shebang rewrite: `1s|#!/bin/bash|#!@BASH@|g` to align runtime shell path.
  - Optional `chmod "$mode" "$output"` when mode arg is non-empty.
- Dependencies:
  - Shell provided via `@BASH@` substitution.
  - `sed`, `chmod` utilities.
  - Build system variable injection (`@ROOTDIR@`, `@PKGDATADIR@`, etc.).
- Integration role: Bridge between source templates and installable/runtime scripts in pacman/makepkg build flow.
- Risks:
  - Missing or malformed substitution variables can leak placeholders into shipped scripts.
  - Unquoted semantic assumptions in template markers could break if delimiters appear unexpectedly in source.
  - Mode argument is trusted directly; incorrect value causes permission drift.
- Study notes:
  - Size/type: 838 bytes, template shell script (`@BASH@`), ASCII text.
  - Uses `|` as sed delimiter to reduce escaping for filesystem paths.
