# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/source.sh.in

- Purpose: Detects sparse indexing in `source` arrays.
- Important symbols/config: `lint_source`; compares highest index (`${idx[@]: -1}`) against array length.
- Dependencies: `util/message.sh`.
- Integration role: Protects source-download metadata from gaps that can break checksum alignment and source handling.
- Risks: Sparse-check logic assumes numeric, ordered bash array indexes; non-standard mutation patterns may be harder to reason about.
- Study notes: Only enforces non-sparsity when array is non-empty.
