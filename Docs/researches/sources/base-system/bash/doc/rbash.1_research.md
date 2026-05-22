# Research: sources/base-system/bash/doc/rbash.1

## Purpose
`rbash.1` is a concise roff manpage source wrapper that defines section headers for `rbash` and includes shared content from `bash.1`.

## Important symbols/config
- `.TH RBASH 1 "2021 November 22" "Bash-5.2"` sets title/section/date/version.
- `.SH` sections: `NAME`, `RESTRICTED SHELL`, `SEE ALSO`.
- `.nr zY 1` sets a roff number register (used by included `bash.1` logic for sectioned rendering).
- `.so bash.1` includes external man source file `bash.1`.

## Dependencies
- Hard dependency on sibling `bash.1` availability at man build/render time.
- Depends on groff/troff man macro processing semantics.

## Integration role
- Acts as an entry-point alias manpage for restricted mode, delegating substantive text to the main Bash man source.
- Reduces duplication by reusing canonical documentation.

## Risks
- Missing or relocated `bash.1` breaks rendered output.
- Include-driven coupling means formatting assumptions in `bash.1` can affect `rbash.1` unexpectedly.

## Study notes
- This file is intentionally minimal; behavior documentation should be verified against the included section in `bash.1` and produced outputs (`rbash.0`, `rbash.pdf`).
- Good pattern for manpage deduplication, but requires stable include paths in build/install tooling.
