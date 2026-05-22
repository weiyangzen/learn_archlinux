# Research: sources/base-system/attr/tools/getfattr.c

## Purpose
Implements `getfattr`, a Linux extended-attribute inspection tool that can query specific attributes or enumerate/filter/dump attributes across one or more paths, including recursive tree traversal.

## Important Symbols / Config
- CLI spec:
  - Short options macro: `CMD_LINE_OPTIONS "n:de:m:hRLP"`.
  - Long options include `--only-values`, `--absolute-names`, `--one-file-system`, `--version`, `--help`.
- Traversal behavior:
  - `walk_flags` default `WALK_TREE_DEREFERENCE`.
  - `-R`, `-L`, `-P`, and one-filesystem option mutate walker policy.
- Filter/output state:
  - `opt_name` for one named EA, `opt_name_pattern` regex default `^user\.`.
  - `opt_dump`, `opt_encoding`, `opt_value_only`, `opt_strip_leading_slash`.
- Core helpers:
  - `do_getxattr` / `do_listxattr` choose deref vs non-deref syscalls.
  - `list_attributes(...)` obtains names, regex-filters, sorts (`qsort` + `pstrcmp`), then prints.
  - `print_attribute(...)` fetches value and formats output.
  - `encode(...)` supports `text`, `hex` (`0x...`), `base64` (`0s...`) and auto-selection.
  - `do_print(...)` callback used by `walk_tree`.

## Dependencies
- Linux xattr syscalls via `<sys/xattr.h>` (`getxattr/lgetxattr`, `listxattr/llistxattr`).
- Regex engine (`regcomp`, `regexec`) for attribute-name filtering.
- Internal helpers from `misc.h`: quoting, high-water allocator pattern, i18n wrappers.
- Directory traversal abstraction from `walk_tree.h`.

## Integration Role
Acts as the read/introspection half of the Linux EA tooling pair (`getfattr` + `setfattr`). It is integrated as a standalone binary in `tools/Makemodule.am` and interoperates with `setfattr --restore` format via `# file: ...` headers and encoded value conventions.

## Risks
- Uses static reusable buffers (`encoded`, `value`, `list`, `names`); not thread-safe and assumes single-process serial control flow.
- `opt_name_pattern` defaults to `^user\.`; users may assume all namespaces are listed unless they explicitly override with `-m -` or custom regex.
- Output-mode interactions (`--only-values` with multiple files) can remove contextual headers, which is fragile for downstream parsers.
- Encoding heuristic (`well_enough_printable`) may switch between text/base64 in unexpected ways for borderline binary payloads.

## Study Notes
- Path normalization strips leading `/` by default and emits one warning; this mirrors classic `getfacl`-style output expectations.
- Error policy accumulates `had_errors` while continuing traversal, enabling partial results on large trees.
- Attribute names are sorted before printing, giving stable output ordering across runs on same data.
