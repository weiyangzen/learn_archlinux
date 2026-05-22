# Research: sources/base-system/bash/doc/article.ms

## Purpose
Primary `groff/troff` manuscript source for the article **"Bash - The GNU shell"** (dated October 28, 1994 in rendered outputs). It is the canonical editable document that explains Bash design goals, POSIX alignment, interactive/programming features, and then-current future plans.

## Important Symbols / Config
- Custom macro pairs:
  - `.de SE` / `.de EE` define example blocks with Courier font and no-fill mode.
- Core troff structure markers:
  - `.TL`, `.AU`, `.FS`/`.FE`, `.NH`, `.PP`, `.IP`, `.LP`, `.QP`.
- Article content highlights (technical primitives discussed):
  - POSIX-related modes/options: `-posix`, `set -o posix`, `$POSIXLY_CORRECT`, `$POSIX_PEDANTIC`.
  - Shell/readline/history variables: `PS1`, `PS2`, `PROMPT_COMMAND`, `HISTFILE`, `HISTSIZE`, `HISTCONTROL`, `FIGNORE`, `HOSTTYPE`, `IGNOREEOF`, `auto_resume`, `BASH_VERSION`, `OSTYPE`, `ENV`.
  - Builtins and facilities: `enable`, `help`, `builtin`, `bind`, `type`, `pushd/popd/dirs`, `fc`, `history`, process substitution (`<(...)`), brace expansion, logical vs physical path view (`set -o physical`).

## Dependencies
- Requires a roff toolchain for rendering (e.g., `groff` with PostScript/PDF/text backends).
- Depends on troff macros and standard fonts in downstream conversions.
- Conceptual dependency on Bash/readline behavior descriptions from circa Bash 1.14 era.

## Integration Role
- Serves as the upstream content for at least three sibling artifacts in this folder:
  - `article.ps` (typeset PostScript)
  - `article.pdf` (converted print PDF)
  - `article.txt` (nroff/text rendering with overstrike and escape artifacts)
- Acts as historical and explanatory documentation rather than executable runtime logic.

## Risks
- Historical staleness: describes old versions/plans (e.g., Bash 1.14 roadmap), so modern behavior differs.
- Documentation drift risk if generated derivatives are updated without syncing source.
- Troff macro knowledge is specialized; maintainers unfamiliar with roff may edit incorrectly.

## Study Notes
- This is the best file for semantically clean reading and diffing versus generated PS/TXT.
- Compare to `article.txt` only when validating rendered terminal-manpage style output.
- Compare to `article.ps`/`article.pdf` when validating print layout and provenance metadata.
