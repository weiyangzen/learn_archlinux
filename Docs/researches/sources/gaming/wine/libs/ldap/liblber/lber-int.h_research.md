# Research: sources/gaming/wine/libs/ldap/liblber/lber-int.h

Source group: `group-020162-444050cc7473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/ldap/liblber/bprint.c`
- **Purpose:** Logging and debug-print utilities for `liblber` (text logs, BER hex dumps, `BerElement` dumps, internal errno indirection).
- **Important symbols/config:** `ber_int_log_proc` (custom log hook), `ber_pvt_err_file` (default lazily set to `stderr`), `ber_pvt_log_print`, `ber_errno_addr()`, `ber_pvt_log_output()`, `ber_bprint()`, `ber_dump()`, `ber_log_printf` path uses `LBER_OPT_BER_DEBUG`.
- **Dependencies:** `lber-int.h`, `ber_get_option`, `LDAP_DEBUG_*` levels, `BerElement` internals (`ber_buf/ber_ptr/ber_end`), C stdio/varargs.
- **Integration role:** Shared debug backend used by decode/encode/io/sockbuf paths for tracing and binary packet inspection.
- **Risks:** Global logging state is process-wide (not thread-isolated); fixed-size stack buffers (`1024`, `132`) depend on formatting discipline; some paths flush to both custom file and `stderr`.
- **Study notes:** Follow flow `ber_log_printf` macro → `ber_pvt_log_printf` / `ber_pvt_log_output`; `ber_bprint` layout (16-byte rows, offset + printable column) is key for packet debugging.

## `sources/gaming/wine/libs/ldap/liblber/decode.c`
- **Purpose:** BER/DER decoding primitives plus `ber_scanf` varargs parser for LDAP message field extraction.
- **Important symbols/config:** Tag/length walkers (`ber_tag_and_rest`, `ber_peek_element`, `ber_skip_element`, `ber_skip_raw`), primitive decoders (`ber_decode_int`, `ber_decode_oid`, string/bitstring helpers), sequence iterators (`ber_first_element`, `ber_next_element`), format-driven `ber_scanf`.
- **Dependencies:** `BerElement` pointer invariants, memory APIs (`ber_memalloc_x`, free helpers), option bits (`LBER_BV_ALLOC`, `LBER_BV_STRING`, `LBER_BV_NOTERM`), debug logging.
- **Integration role:** Core inbound parse layer called by LDAP protocol decode paths; supplies both low-level and high-level varargs interfaces.
- **Risks:** Complex cleanup in `ber_scanf` on partial failure is easy to misuse if format/caller args mismatch; indefinite lengths unsupported; strict bounds checks reject malformed/oversized elements (correct but behavior-sensitive).
- **Study notes:** Start from `ber_peek_element` (authoritative tag+length parser), then map `ber_scanf` format chars to helpers; pay attention to ownership rules for each format char (`a/A/o/O/v/V/W/M`).

## `sources/gaming/wine/libs/ldap/liblber/encode.c`
- **Purpose:** BER encoding primitives and `ber_printf` varargs encoder, including sequence/set construction.
- **Important symbols/config:** `ber_prepend_tag`, `ber_prepend_len`, primitive writers (`ber_put_int`, `ber_put_ostring`, `ber_put_bitstring`, etc.), sequence/set state machine (`ber_start_seqorset`, `ber_put_seqorset`), `ber_printf` format grammar.
- **Dependencies:** `ber_write`/`ber_realloc` from `io.c`, `BerElement` fields (`ber_sos_ptr`, `ber_sos_inner`, `ber_tag`), `LBER_USE_DER`, size caps (`MAXINT_BERSIZE`).
- **Integration role:** Core outbound serialization for LDAP requests/responses and internal controls.
- **Risks:** Size arithmetic is guarded but still subtle around nested sequence/set and reserved length bytes; `ber_printf` varargs misuse can silently corrupt protocol output.
- **Study notes:** Understand deferred-length sequence encoding: reserve bytes first, backfill on close; compare DER vs non-DER branch in `ber_put_seqorset`.

## `sources/gaming/wine/libs/ldap/liblber/io.c`
- **Purpose:** `BerElement` buffer lifecycle and BER I/O glue (`read/write/realloc/flatten/reset/get_next/flush`).
- **Important symbols/config:** `ber_write`, `ber_realloc`, `ber_flush2`, alloc/init APIs (`ber_alloc_t`, `ber_init`, `ber_init2`), `ber_flatten2`, streaming parser `ber_get_next`.
- **Dependencies:** Sockbuf API (`ber_int_sb_read/write`), memory layer, logging, `BerElement` field-order assumptions (explicitly relied on by `ber_get_next`).
- **Integration role:** Bridge between encode/decode memory representation and transport buffers/sockets.
- **Risks:** `ber_get_next` is intricate stateful logic with partial-read handling; malformed lengths/tags return `LBER_DEFAULT` with socket errno signaling; field-order dependency is fragile for maintenance.
- **Study notes:** Trace two modes separately: in-memory encoding flow (`ber_write`/`flatten`) vs network receive flow (`ber_get_next` incremental parse).

## `sources/gaming/wine/libs/ldap/liblber/lber-int.h`
- **Purpose:** Internal contract header defining core structs, globals, macros, and internal function prototypes.
- **Important symbols/config:** `struct berelement`, `struct sockbuf`, `LBER_VALID_*`, pointer arithmetic helpers (`ber_pvt_ber_remaining/total/write`), global options (`ber_int_options`, `ber_int_debug`), memory/logging hooks.
- **Dependencies:** Public `lber.h` plus internal logging/queue/private headers.
- **Integration role:** Shared ABI/API surface across all `liblber` C units; centralizes invariants and binary-compat-sensitive layout.
- **Risks:** `berelement` field order is semantically required by `ber_get_next`; macro-heavy internals can hide aliasing and type assumptions.
- **Study notes:** Treat this file as the map for all other modules; read comments on `berelement` member semantics carefully.

## `sources/gaming/wine/libs/ldap/liblber/memory.c`
- **Purpose:** Memory abstraction layer (`*_x` context-aware allocators), berval/vector utilities, optional debug instrumentation.
- **Important symbols/config:** `ber_int_memory_fns` custom allocator hooks, `ber_memalloc_x/calloc_x/realloc_x/free_x`, berval helpers (`ber_bvdup`, `ber_str2bv`, `ber_bvarray_*`, `ber_bvec*`), `LDAP_MEMORY_DEBUG` guard logic.
- **Dependencies:** `ber_errno` error signaling, `lber-int.h` types, libc allocators when hooks absent.
- **Integration role:** Used by decode/encode/io/sockbuf/options for all dynamic allocations and ownership helpers.
- **Risks:** Memory debug counters/patterns are documented as not thread-safe; caller must match allocation context (`ctx`) correctly; some helper APIs assume valid NUL-termination contracts.
- **Study notes:** Distinguish “container free” functions (`ber_bvecfree_x`, `ber_bvarray_free_x`) from single-value frees; review `_x` variants first since non-`_x` wrappers delegate to them.

## `sources/gaming/wine/libs/ldap/liblber/nt_err.c`
- **Purpose:** Windows-specific conversion from Winsock error codes to symbolic strings.
- **Important symbols/config:** `ber_pvt_wsa_err2string(int err)`, `LBER_RETSTR` macro, conditional `HAVE_WINSOCK2` cases.
- **Dependencies:** Winsock headers/types and platform defines.
- **Integration role:** Diagnostic helper for Windows builds/logging.
- **Risks:** Static mapping can miss newer/less common codes; fallback `"unknown WSA error"` is coarse.
- **Study notes:** Straight lookup table; low algorithmic risk, mainly platform completeness.

## `sources/gaming/wine/libs/ldap/liblber/options.c`
- **Purpose:** Global/per-object option getter/setter for `liblber` runtime behavior.
- **Important symbols/config:** `ber_get_option`, `ber_set_option`, global `ber_int_options`, `ber_pvt_opt_on`, memory hook registration (`LBER_OPT_MEMORY_FNS`), log hooks/files, debug flags, per-`BerElement` memctx and cursor-size options.
- **Dependencies:** Globals from `bprint.c`/`memory.c`/`lber-int.h`; option constants from public headers.
- **Integration role:** Control plane for debugging, logging sinks, allocator substitution, and per-object decode/encode behavior.
- **Risks:** Many options are process-global and not synchronized; `item` is polymorphic (`BerElement`/`Sockbuf`) but only BER-oriented options are handled here.
- **Study notes:** Separate semantics for `item == NULL` (global settings) vs object-scoped settings; confirm memory hooks must be complete and set once.

## `sources/gaming/wine/libs/ldap/liblber/sockbuf.c`
- **Purpose:** Layered socket/file I/O framework (`Sockbuf`) with pluggable transport/filter layers (TCP, FD, readahead, debug, optional UDP).
- **Important symbols/config:** `ber_sockbuf_alloc/free`, `ber_sockbuf_ctrl`, add/remove IO layers, internal read/write dispatch (`ber_int_sb_read/write`), built-in IO modules (`ber_sockbuf_io_tcp`, `..._fd`, `..._readahead`, `..._debug`, `..._udp`).
- **Dependencies:** `Sockbuf_IO` callback interfaces, platform socket/syscall APIs, `lber-int.h`, memory and logging.
- **Integration role:** Transport abstraction consumed by `io.c` (`ber_get_next`, `ber_flush2`) and higher LDAP networking code.
- **Risks:** Layer ordering and removal semantics can fail if buffers still hold data (`readahead` remove path); nonblocking/error propagation depends on lower-layer behavior; platform-specific branches increase portability surface.
- **Study notes:** Understand stack model: top `sb_iod` handles operation and forwards to next layer; debug/readahead are composable filters around end layers (`tcp`/`fd`/`udp`).

