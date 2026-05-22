# Research: sources/base-system/attr/tools/attr.c

## Purpose
Implements the legacy `attr` command-line utility for manipulating filesystem extended attributes on a single path. Supports set/get/remove/list operations with optional symlink handling and attribute namespace flags.

## Important Symbols / Config
- Operation constants: `SETOP`, `GETOP`, `REMOVEOP`, `LISTOP`.
- Buffer config: `BUFSIZE` (`60*1024`) used for list traversal payloads.
- `usage()`: documents required mutually-exclusive operation flags.
- `main(...)`: parses options `-s`, `-V`, `-g`, `-r`, `-l`, `-L`, `-R`, `-S`, `-q` and dispatches to `attr_*` APIs.
- `attrflags` composition:
  - `ATTR_DONTFOLLOW` unless `-L` is set.
  - `ATTR_SECURE` when `-S` is set.
  - `ATTR_ROOT` when `-R` is set.

## Dependencies
- System headers and libc for I/O, allocation, option parsing, and locale.
- `<attr/attributes.h>` for `attr_set`, `attr_get`, `attr_remove`, `attr_list`, and attribute structs (`attrlist_t`, `attrlist_ent_t`, `attrlist_cursor_t`).
- `misc.h` plus gettext macros (`_`, `bindtextdomain`, `textdomain`) for localized diagnostics.

## Integration Role
Serves as one of the three `attr` tool binaries defined by `tools/Makemodule.am`. It is a direct consumer of libattr APIs and offers a simpler single-file workflow compared to recursive `getfattr`/`setfattr` patterns.

## Risks
- `SETOP` without `-V` reads from stdin up to `ATTR_MAX_VALUELEN` in one `fread`; values exceeding that cap are truncated.
- Uses deprecated attr interfaces (explicit GCC diagnostic suppression), so long-term API drift is a maintenance concern.
- Manual parsing of `attr_list` buffers assumes well-formed offsets/count from kernel/libattr; corrupted or unexpected layout would break iteration.
- Error path messages are user-friendly but coarse (`perror` + generic statement), which can slow root-cause debugging in automation.

## Study Notes
- `-q` changes output semantics significantly (raw-ish names/values vs decorated human text), relevant for scripting compatibility.
- This tool does not recurse directories; recursive workflows are delegated to `getfattr`/`setfattr` with tree walking logic.
