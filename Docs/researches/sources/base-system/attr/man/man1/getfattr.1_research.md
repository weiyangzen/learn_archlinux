# Research: sources/base-system/attr/man/man1/getfattr.1

## Purpose
Groff manpage for `getfattr(1)`, describing retrieval and dumping of extended attributes across files, with filtering, recursion, and encoding control.

## Important Symbols / Config
- Core modes:
  - `-n, --name=<name>`: fetch one named attribute.
  - `-d, --dump`: dump all matched attributes.
- Selection/format controls:
  - `-m, --match=<pattern>`: regex filter of attribute names; default `^user\.`.
  - `-e, --encoding=<text|hex|base64>`: output encoding.
  - `--only-values`: raw values only (no wrapper format).
  - `--absolute-names`: keep leading `/` in printed paths.
- Traversal/symlink semantics:
  - `-R` recursive.
  - `-L` logical directory symlink traversal.
  - `-P` physical traversal.
  - `-h` no-dereference of symlink itself.
- Output contract for `--dump`: `# file: ...` header followed by `name=value` lines.

## Dependencies
- Extended attribute support in underlying filesystem/kernel.
- Regex handling for `--match` patterns.
- Operational pairing with `setfattr --restore` format expectations.
- Related docs: `setfattr(1)`, `xattr(7)`.

## Integration Role
Acts as the read/export half of attr tooling workflows. Its output format is directly consumed by restore/import paths and by scripts that inventory or audit xattrs at scale.

## Risks
- Default pattern hides non-`user.` namespaces; audits can be incomplete unless `-m -` or explicit patterns are used.
- Recursive traversal flags (`-L`/`-P`/`-h`) are subtle; wrong combination can skip or unexpectedly follow symlinks.
- `--only-values` removes metadata context, making multi-file/script use error-prone if not carefully bounded.

## Study Notes
- Namespace visibility defaults are one of the most important practical gotchas.
- Dump format stability is key because other tooling relies on it for round-tripping.
- Encoding options matter for binary-safe pipelines and reproducibility.
