# Research: sources/base-system/glibc/libio/bits/types/cookie_io_functions_t.h

Source group: `group-002361-0286eba5cf5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/libio/bits/types/FILE.h`
- **Purpose**: Public-facing type alias for `FILE` as an opaque stream handle.
- **Important symbols/config**: include guard `__FILE_defined`; forward declaration `struct _IO_FILE`; `typedef struct _IO_FILE FILE;`.
- **Dependencies**: Relies on `struct _IO_FILE` being fully defined elsewhere (`struct_FILE.h`).
- **Integration role**: Lets headers/APIs expose `FILE *` without leaking layout details.
- **Risks**: Any consumer assuming concrete layout from this header is broken by design.
- **Study notes**: This is the indirection boundary between stdio API and glibc internals.

### `sources/base-system/glibc/libio/bits/types/__FILE.h`
- **Purpose**: Internal alias `__FILE` to the same opaque `_IO_FILE` type.
- **Important symbols/config**: guard `____FILE_defined`; forward declaration; `typedef struct _IO_FILE __FILE;`.
- **Dependencies**: Same deferred dependency on concrete `_IO_FILE` definition.
- **Integration role**: Supports internal namespace-safe typing (`__FILE`) separate from public `FILE`.
- **Risks**: Mixing internal/public names in external code can create portability issues.
- **Study notes**: `FILE` and `__FILE` are structurally identical aliases here; naming is the distinction.

### `sources/base-system/glibc/libio/bits/types/__fpos64_t.h`
- **Purpose**: Defines 64-bit file-position state type used by stdio positioning APIs.
- **Important symbols/config**: `__fpos64_t` struct with `__off64_t __pos` and `__mbstate_t __state`; historic tag `_G_fpos64_t`.
- **Dependencies**: `<bits/types.h>` (`__off64_t`), `<bits/types/__mbstate_t.h>` (`__mbstate_t`).
- **Integration role**: Couples byte offset with multibyte conversion state for correct text/wide stream positioning.
- **Risks**: Treating it as a plain integer offset loses encoding shift state and can corrupt stream behavior.
- **Study notes**: Historic tag is ABI/mangling compatibility scaffolding, not new-code API guidance.

### `sources/base-system/glibc/libio/bits/types/__fpos_t.h`
- **Purpose**: Defines native-width file-position state type (`__fpos_t`).
- **Important symbols/config**: `__fpos_t` with `__off_t __pos` + `__mbstate_t __state`; historic tag `_G_fpos_t`.
- **Dependencies**: `<bits/types.h>` (`__off_t`), `<bits/types/__mbstate_t.h>`.
- **Integration role**: Base position type behind `fpos_t`-style APIs on non-explicit-64 variants.
- **Risks**: Width differences (`__off_t` vs `__off64_t`) can cause truncation issues across ABI boundaries.
- **Study notes**: Compare with `__fpos64_t` when analyzing LFS (large-file support) paths.

### `sources/base-system/glibc/libio/bits/types/cookie_io_functions_t.h`
- **Purpose**: Declares callback interface for custom/cookie-backed stdio streams.
- **Important symbols/config**:
  - Function pointer typedefs: `cookie_read_function_t`, `cookie_write_function_t`, `cookie_seek_function_t`, `cookie_close_function_t`.
  - Aggregator struct `cookie_io_functions_t` (historic tag `_IO_cookie_io_functions_t`).
  - Contracts include append behavior and seek semantics over `__off64_t`.
- **Dependencies**: `<bits/types.h>` for `__ssize_t`, `size_t`, `__off64_t`.
- **Integration role**: Core ABI for `fopencookie`-style extensibility: user object + glibc stdio engine.
- **Risks**:
  - Callback contract violations (partial-write/error signaling mismatch) can corrupt stream semantics.
  - Seek implementation bugs can desynchronize stdio buffers and underlying storage position.
- **Study notes**: Read comments as normative ABI behavior; return-value conventions are critical.

### `sources/base-system/glibc/libio/bits/types/struct_FILE.h`
- **Purpose**: Defines concrete internal/binary layout of `_IO_FILE` (glibc `FILE` backing object) and hot-path macros.
- **Important symbols/config**:
  - Build guards for internal-only macros (`_IO_USE_OLD_IO_FILE`, `_IO_lock_t_defined`).
  - `_IO_FILE` fields: read/write buffer pointers, backup pointers, chain links, fd, flags/flags2, offsets, lock, wide-data hooks, accounting (`_total_written`), padding.
  - Conditional layout pieces by `_IO_USE_OLD_IO_FILE` and `__WORDSIZE`.
  - Inline macro bodies: `__getc_unlocked_body`, `__putc_unlocked_body`, `__feof_unlocked_body`, `__ferror_unlocked_body`.
  - Flag bits: `_IO_EOF_SEEN`, `_IO_ERR_SEEN`, `_IO_USER_LOCK`.
- **Dependencies**: `<bits/types.h>`, `<bits/wordsize.h>`, forward-declared internal structs (`_IO_marker`, `_IO_codecvt`, `_IO_wide_data`), runtime helpers (`__uflow`, `__overflow`, `__glibc_unlikely` expected elsewhere).
- **Integration role**: Central ABI structure for stdio runtime, buffering, locking, wide-char conversion, and libc-internal stream chaining.
- **Risks**:
  - **ABI fragility**: comments explicitly warn binary-interface constraints; layout changes are high risk.
  - Bitfield/wordsize conditionals create architecture-sensitive offsets/alignment risks.
  - Macro fast paths bypass function call overhead but can magnify UB if `_IO_FILE` invariants are violated.
- **Study notes**:
  - Distinguish API opacity (`FILE.h`) from ABI concreteness here.
  - Track which fields are legacy compatibility vs active runtime state (`_old_offset`, historic mangling notes, old-IO mode split).

