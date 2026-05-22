# Research: `sources/base-system/bash/doc/builtins.1`

## Purpose
This is a small troff manpage wrapper/hook for `BASH_BUILTINS(1)`. Its stated intent is to force Bash builtins into the `whatis` database and make builtin names discoverable via `man` topic lookup.

## Important Symbols and Config
- Defines local macro `FN` (`.de FN ... ..`) for italicized filename-style output.
- Declares manpage header:
  - `.TH BASH_BUILTINS 1 "2023 January 27" "GNU Bash 5.2"`
- `NAME` section enumerates builtin commands for indexing/searchability.
- Uses `.so bash.1` include directive under `BASH BUILTIN COMMANDS`, meaning content is sourced from the main `bash.1` manpage body rather than duplicated here.

## Dependencies
- Depends on troff/man macro processing and the presence of `bash.1` in the manpath/source tree.
- Depends on man-db/whatis indexing tools that consume `NAME` sections.

## Integration Role in Repository
- Serves as an indexing/packaging shim rather than a standalone doc body.
- Keeps builtin command discoverability in man tooling without maintaining a separate full builtin-description document.
- Couples closely to `bash.1` maintenance: builtin detail updates happen upstream in `bash.1`, while this file preserves discoverability metadata.

## Risks and Caveats
- If `bash.1` is missing or relocated, `.so bash.1` breaks rendering for this manpage.
- Command list in `NAME` can drift from real builtin set if not synchronized with upstream Bash changes.
- Macro `FN` appears historical/legacy and may be unused in this specific stub; low risk but indicates aging compatibility glue.

## Study Notes
- Treat this as manpage plumbing, not behavioral documentation.
- For semantic analysis of builtin behavior, use `builtins.0` and `bash.1`; use this file to understand how packaging/indexing wires documentation into man search.
