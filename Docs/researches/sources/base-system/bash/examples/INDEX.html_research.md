# Research: sources/base-system/bash/examples/INDEX.html

## Purpose
`INDEX.html` is an HTML table index for the Bash `examples/` tree. It catalogs sample assets (functions, loadable builtins, scripts, startup files, and misc helpers) with short descriptions and occasional cross-reference tags.

## Important Symbols / Config
- Table columns: `Path`, `Description`, `X-Ref`.
- Content structure: `<table border=1>` with repeated `<tr>` rows.
- Indexed domains:
  - `./functions/*` (ksh compatibility utilities, shell helpers)
  - `./loadables/*` (C loadable builtins and related makefiles)
  - `./misc/*` (csh conversion helpers)
  - `./scripts/*` (sample shell scripts)
  - `./startup-files/*` (profile/bashrc examples)
- X-ref tags include keywords like `ksh`, `basename`, `dirname`, `readline pager`, `csh`, `xalias`.

## Dependencies
- No runtime code dependency; this is documentation metadata.
- Implicitly depends on corresponding paths under `sources/base-system/bash/examples/` remaining valid.
- Consumers: humans browsing docs, and any tooling that parses example indexes.

## Integration Role
- Serves as a navigational manifest for example assets in the Bash source package.
- Complements `INDEX.txt` with a browser-friendly format for the same conceptual catalog.
- Helps map legacy shell behaviors (ksh/csh compatibility) to concrete sample implementations.

## Risks / Quality Notes
- Data drift risk vs filesystem (index can become stale when files move).
- HTML quality issues observed:
  - Duplicate path row: `./functions/autoload.v3` appears twice; second description suggests it was likely intended to be `autoload.v4`.
  - Malformed row for `./loadables/setpgid.c` (`<td>` not properly closed before `</tr>`).
- Minor parity differences with `INDEX.txt` can confuse automation if both are treated as canonical.

## Study Notes
- This file is best treated as a curated inventory, not authoritative ground truth.
- If building tooling, prefer validating listed paths against actual tree and reconciling with `INDEX.txt`.
- X-ref tokens can be used as lightweight taxonomy labels for grouping examples by feature area.
