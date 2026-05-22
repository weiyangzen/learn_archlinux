# Research: sources/base-system/attr/test/attr.test

## Purpose
Defines a large scripted functional test matrix for `setfattr`/`getfattr` behavior, including normal flows, errors, recursion semantics, encoding formats, and edge cases.

## Important Symbols / Config
- Custom test-script grammar consumed by `test/run`:
  - `$ ...` command lines
  - `> ...` expected output lines
  - `< ...` stdin lines
- Uses helper command `sort-getfattr-output` to normalize unordered multi-file output blocks.
- Exercises key areas:
  - Attribute name validity and missing-attribute errors.
  - Value editing and replacement behavior.
  - Encodings (`-e hex`, `-e base64`, raw hex/base64 input via `-v`).
  - Empty values and names/filenames with spaces or special characters.
  - Symlink handling (`-h`, `-L`, `-P`, `-R`) and recursion correctness.
  - Large-file handling via sparse file creation (`dd ... seek=32768`).

## Dependencies
- Runtime tools: `setfattr`, `getfattr`, `sort`, `grep`, `dd`, shell utilities.
- Harness: executed through `test/run` parser/executor.
- Filesystem must support expected xattr operations for many assertions.

## Integration Role
Acts as the core behavioral contract for the CLI tools and xattr handling semantics across filesystem scenarios.

## Risks
- Output-sensitive assertions can fail on environment-specific diagnostics.
- Some expectations are capability-dependent (`Operation not supported`, symlink xattr permissions).
- Recursive traversal tests can be brittle across platform-specific symlink traversal rules.

## Study Notes
The file combines positive/negative tests and regression-style cases (e.g., recursion bug reference `bnc#457660`), making it a high-value source for compatibility verification.
