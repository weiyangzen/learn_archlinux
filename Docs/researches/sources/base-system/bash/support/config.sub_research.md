# Research: sources/base-system/bash/support/config.sub

## Purpose
GNU canonicalization script that validates and rewrites platform strings/aliases into canonical tuples (`cpu-vendor-os` or `cpu-vendor-kernel-os`).

## Important symbols/config
- Version marker: `timestamp='2024-05-27'`.
- CLI: `--help`, `--version`, `--time-stamp`.
- Parsing stages:
  - Split up to four fields.
  - Normalize shorthand aliases (single-component and mixed forms).
  - Canonicalize CPU/vendor, then OS/kernel/object format.
  - Validate known CPU/OS sets and kernel-libc compatibility rules.
- Final output: `echo "$cpu-$vendor${kernel:+-$kernel}${os:+-$os}${obj:+-$obj}"`.

## Dependencies
- Bourne/POSIX shell behavior with `sed`, `read`, pattern-heavy `case` logic.
- Typically called by `configure` and toolchain probes.

## Integration role
Acts as authoritative normalizer for user-provided or guessed triplets; protects configure from malformed/ambiguous target names.

## Risks
- Very large alias matrix; edits can accidentally regress old architectures.
- Validation strictness may reject emerging OS/libc combos until upstream update.
- Must stay in sync with `config.guess` to avoid mismatch.

## Study notes
- Prefer upstream refresh from GNU config project over local patching.
- Useful for diagnosing “invalid configuration” errors during configure.
