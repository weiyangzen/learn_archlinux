# Research: sources/arch-packaging/pacman/build-aux/update-copyright

- Purpose: Bulk-updates copyright year ranges for non-PO files containing pacman development copyright headers.
- Important symbols/config:
  - Args: `OLD=$1`, `NEW=$2`.
  - File selection: `git grep -l "Copyright .* Pacman Development" | grep -v "\.po"`.
  - In-place edits via `sed -i` with two patterns:
    - Replace `-${OLD}` with `-${NEW}`.
    - Replace ` ${OLD}` with ` ${OLD}-${NEW}`.
- Dependencies: Git working tree, `git grep`, `grep`, `sed` supporting `-i` behavior.
- Integration role: Maintenance helper for release/year rollover chores across source headers.
- Risks:
  - Pattern-based edits may over/under-match unusual header formats.
  - Uses command substitution over whitespace-delimited filenames; paths with spaces/newlines can break.
  - `sed -i` portability differs between GNU/BSD variants.
- Study notes:
  - Size/type: 213 bytes, POSIX shell executable, ASCII text.
  - Excluding `.po` files suggests localization headers are managed separately.
