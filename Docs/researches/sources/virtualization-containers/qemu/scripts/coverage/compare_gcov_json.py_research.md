# Research: sources/virtualization-containers/qemu/scripts/coverage/compare_gcov_json.py

Source group: `group-036627-b26a8c2b756e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/scripts/coverage/compare_gcov_json.py`

### Purpose
Utility script to compare two `gcovr` JSON coverage reports and report files that have executed-line coverage in one run but not the other. It is focused on **file-level presence/absence of coverage**, not per-line diffs.

### Important Symbols / Configuration
- `create_parser()`
  - CLI args:
    - `-a`: first JSON report (`Path`)
    - `-b`: second JSON report (`Path`)
    - `--verbose`: prints per-file executed/total line counts while loading
- `load_json(json_file_path, verbose=False) -> dict[str, set[int]]`
  - Parses gcovr JSON (`data["files"]`).
  - Builds map: `file_path -> set(executed_line_numbers)`.
  - Counts a line as executed when:
    - `linecov["count"] != 0`
    - `not linecov["gcovr/noncode"]`
  - Path remap logic: if resolved absolute file path is under JSON file’s parent dir, rewrites to relative path.
  - Excludes files with zero executed lines from output map.
- `find_missing_files(first, second)`
  - Returns sorted list of file keys in `first` absent in `second`.
- `main()`
  - Validates both inputs.
  - Loads both coverage maps.
  - Computes symmetric “missing file” sets.
  - Labels outputs by parent directory names of `-a` and `-b`.

### Dependencies
- Standard library only: `argparse`, `json`, `sys`, `pathlib.Path`.
- Input format dependency: gcovr JSON schema (`files`, `file`, `lines`, `line_number`, `count`, `gcovr/noncode`).

### Integration Role
- Intended for QEMU coverage workflow after `--enable-gcov`, test runs, and `gcovr --json ...`.
- Helps detect regressions/gaps between two coverage-producing runs/build dirs (e.g., different test suites, branches, configurations).

### Risks / Limitations
- Only detects **missing covered files**; does not compare:
  - coverage percentages
  - newly/previously uncovered lines within shared files
- Path normalization may still mismatch across differing build layouts or root settings.
- Assumes gcovr keys exist; schema/version changes could break parsing.
- Uses `Path.is_relative_to` (Python 3.9+ requirement).

### Study Notes
- Key mental model: this is a **set-membership diff** over files with any executed lines.
- To extend usefulness, likely next enhancements:
  - per-file executed-line set diffs
  - summary counts/ratios
  - optional path canonicalization strategy across roots/build dirs

