# Research: `dirsize.sh.in`

## Purpose
Computes byte size of all files under current directory while avoiding double-counting multiply hardlinked files.

## Important Symbols / Config
- `dirsize()`:
  - Streams file contents to `wc -c` for byte-accurate total.
  - Directly includes files with link count `1`.
  - For files with link count `>1`, deduplicates by inode in associative array `files`.
  - Uses configured `@INODECMD@` to produce inode/path pairs for hardlinked entries.

## Dependencies
- External commands: `find`, `cat`, `wc`, and substituted `@INODECMD@` helper.
- No internal libmakepkg module imports.

## Integration Role
Utility for installed-size style calculations where hardlink-aware accounting is required.

## Risks
- Content streaming (`cat`) can be expensive on very large trees.
- Relies on inode command output format (`inode<space>path`); mismatch would break deduplication parsing.
- Errors from unreadable files are suppressed (`2>/dev/null`), potentially undercounting silently.

## Study Notes
- Function assumes caller has already set working directory to measurement root.
- Associative arrays require Bash 4+.
