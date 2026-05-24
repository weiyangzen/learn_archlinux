# Research: sources/multimedia/v4l-utils/utils/common/v4l2-controls.patch

Source group: `group-026298-767331448c48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/common/codec-fwht.c`
- **Purpose:** Core FWHT codec engine: block transform/inverse transform, quantization, run-length coding, per-plane/frame encode/decode.
- **Important symbols/config:** `zigzag[64]`, `PFRAME_BIT`, `DUPS_MASK`, `OVERFLOW_BIT`, `ALL_ZEROS`; quant tables (`quant_table`, `quant_table_p`); block types `IBLOCK`/`PBLOCK`.
- **Dependencies:** Linux/V4L2 types/flags (`videodev2.h`), endian helpers (`htons`/`ntohs`), shared structs/macros from `codec-fwht.h`.
- **Integration role:** Used by V4L2 frontend (`codec-v4l2-fwht.c`) to compress/decompress Y/Cb/Cr(/A) macroblocks and maintain reference-frame prediction path.
- **Risks:** Bit-packing and bounds logic are subtle; malformed streams rely on `OVERFLOW_BIT` checks; lossy quantization and block duplication (`DUPS_MASK`) can hide corruption patterns.
- **Study notes:** Trace data path: `fwht_encode_frame -> encode_plane -> {fwht/fwht16, quantize, rlc}` and reverse `fwht_decode_frame -> decode_plane -> {derlc, dequantize, ifwht}`.

## FILE: `sources/multimedia/v4l-utils/utils/common/codec-fwht.h`
- **Purpose:** Public FWHT codec API/types and compressed-frame format contract.
- **Important symbols/config:** magic sync words `FWHT_MAGIC1/2`, `fwht_cframe_hdr`, `fwht_cframe`, `fwht_raw_frame`, frame flags (`FWHT_*_UNENCODED`, `FWHT_FRAME_PCODED`), `vic_round_dim`.
- **Dependencies:** Linux integer types, endian conversion headers, portability macros (`BIT`, `round_up`, `noinline_for_stack`).
- **Integration role:** Shared contract between raw codec (`codec-fwht.c`), V4L2 wrapper (`codec-v4l2-fwht.*`), and stream transport (`v4l-stream.*`).
- **Risks:** Header-level macros shadow kernel helpers; behavior depends on consistent macro semantics across build environments.
- **Study notes:** Read format comment block first; it explains MB header bits and why magic sequence is excluded from compressed payload.

## FILE: `sources/multimedia/v4l-utils/utils/common/codec-fwht.patch`
- **Purpose:** Portability patch replacing kernel-only includes/macros with userspace-safe definitions.
- **Important symbols/config:** Adds local `BIT`, `ARRAY_SIZE`, `GENMASK`, `round_up`, typedef aliases (`u32`, `s16`, etc.).
- **Dependencies:** Assumes Linux fixed-width base types from `<linux/types.h>`.
- **Integration role:** Documents how `codec-fwht.h` was adapted from kernel context to v4l-utils userspace.
- **Risks:** Local redefinitions can diverge from upstream kernel semantics if kernel headers change.
- **Study notes:** Useful when rebasing FWHT code against newer kernel headers.

## FILE: `sources/multimedia/v4l-utils/utils/common/codec-v4l2-fwht.c`
- **Purpose:** V4L2-facing FWHT wrapper: pixel-format mapping, frame prep, header packing/unpacking, encode/decode orchestration.
- **Important symbols/config:** `v4l2_fwht_pixfmts[]` table, `prepare_raw_frame`, `v4l2_fwht_encode`, `v4l2_fwht_decode`.
- **Dependencies:** V4L2 pixel-format constants/flags, FWHT core API (`fwht_encode_frame`, `fwht_decode_frame`).
- **Integration role:** Converts buffer layout + metadata into FWHT raw-frame structs and vice versa; maintains GOP state (`gop_cnt`/`gop_size`).
- **Risks:** Plane pointer math is format-specific and easy to break; strict checks reject resolution/pixenc mismatches; currently no dynamic resolution-change support.
- **Study notes:** Validate new formats by checking `v4l2_fwht_pixfmts` and `prepare_raw_frame` together.

## FILE: `sources/multimedia/v4l-utils/utils/common/codec-v4l2-fwht.h`
- **Purpose:** API/state declarations for the V4L2 FWHT frontend.
- **Important symbols/config:** `v4l2_fwht_pixfmt_info`, `v4l2_fwht_state`, find/validate helpers, encode/decode entrypoints.
- **Dependencies:** `codec-fwht.h` for core structures and scalar types.
- **Integration role:** Central state carrier between callers (streaming/test tools) and FWHT wrapper implementation.
- **Risks:** `state` correctness depends on external initialization (strides, qp, ref buffers, header fields).
- **Study notes:** Treat `v4l2_fwht_state` as lifecycle object: format init -> repeated encode/decode -> ref-frame updates.

## FILE: `sources/multimedia/v4l-utils/utils/common/cv4l-helpers.h`
- **Purpose:** C++ OO wrappers around `v4l-helpers.h` C API for fd/format/queue/buffer operations.
- **Important symbols/config:** `cv4l_fd`, `cv4l_fmt`, `cv4l_queue`, `cv4l_buffer`; macro `cv4l_ioctl`.
- **Dependencies:** `v4l-helpers.h` backend, V4L2 ioctls/types.
- **Integration role:** Ergonomic layer used by C++ tools to reduce boilerplate for ioctl, format, and buffer queue flows.
- **Risks:** Copy/assignment semantics duplicate file descriptors (`dup`) and can surprise ownership/lifetime expectations.
- **Study notes:** For debugging ioctl behavior, use trace settings exposed via `cv4l_fd::s_trace`.

## FILE: `sources/multimedia/v4l-utils/utils/common/ir-encode.c`
- **Purpose:** Encode scancodes into IR pulse/space edge arrays for many protocols.
- **Important symbols/config:** Per-protocol encoders (`nec_encode`, `rc5_encode`, `rc6_encode`, etc.), `protocols[]` registry, `protocol_scancode_valid`.
- **Dependencies:** `linux/lirc.h` (`enum rc_proto`), local `ir-encode.h`.
- **Integration role:** Shared utility for IR tooling to generate transmit-ready timings and normalize protocol/scancode combinations.
- **Risks:** Protocol-specific bit ordering/inversion is brittle; unsupported protocols return zero-length output; warning-based normalization may hide user intent.
- **Study notes:** Start from `protocol_encode` and inspect registry entry (`carrier`, `mask`, `max_edges`) for each protocol.

## FILE: `sources/multimedia/v4l-utils/utils/common/ir-encode.h`
- **Purpose:** Public header for IR protocol lookup/validation/encoding helpers.
- **Important symbols/config:** `protocol_match`, `protocol_carrier`, `protocol_scancode_mask`, `protocol_encode`, `protocol_name`.
- **Dependencies:** `enum rc_proto` from external IR headers included by consumers.
- **Integration role:** Stable interface between CLI tools and protocol encoder implementation.
- **Risks:** Defines `ARRAY_SIZE` locally; include-order conflicts are possible.
- **Study notes:** Header is thin; behavior details live entirely in `ir-encode.c`.

## FILE: `sources/multimedia/v4l-utils/utils/common/keymap.c`
- **Purpose:** Parse keymaps in legacy plain-text format and TOML format into linked in-memory structures.
- **Important symbols/config:** `parse_keymap`, `parse_plain_keymap`, `parse_toml_keymap`, `parse_rawir_string`, `free_keymap`, `keymap_param`.
- **Dependencies:** `toml.h` parser, NLS/gettext conditionals, `argp`/stdio/string runtime.
- **Integration role:** Input layer for IR keytable tooling; supports protocol params, scancode tables, and raw IR sequences.
- **Risks:** Complex manual parsing with `strtok` and linked lists; some error paths are easy to leak/lose context; strict raw pulse validation rejects ambiguous input.
- **Study notes:** Compare TOML and plain parsers: TOML path preserves insertion order for scancodes, plain parser prepends entries.

## FILE: `sources/multimedia/v4l-utils/utils/common/keymap.h`
- **Purpose:** Data model and parse/free API for keymap handling.
- **Important symbols/config:** `struct keymap`, `protocol_param`, `scancode_entry`, `raw_entry`.
- **Dependencies:** stdint and external `error_t`/`bool` includes from users.
- **Integration role:** Shared contract for keymap consumers and parser implementation.
- **Risks:** Linked-list ownership is manual; callers must always use `free_keymap`.
- **Study notes:** `raw_entry.raw[1]` is flexible-array style payload.

## FILE: `sources/multimedia/v4l-utils/utils/common/media-info.cpp`
- **Purpose:** Media-controller introspection helpers (device type detection, sysfs mapping, topology/entity reporting).
- **Important symbols/config:** `mi_media_detect_type`, `mi_get_media_fd`, `mi_media_info_for_fd`, flag-to-string helpers (`mi_*2s`).
- **Dependencies:** Linux media ioctls/sysfs (`MEDIA_IOC_*`, `/sys/dev/char`), fallback non-Linux capability probing.
- **Integration role:** Diagnostic/reporting backbone for media utilities and compliance tooling.
- **Risks:** Heavy dependence on sysfs layout and ioctl support; topology parsing uses nested linear scans and prints directly to stdout/stderr.
- **Study notes:** Prefer topology path (`MEDIA_IOC_G_TOPOLOGY`) first; legacy enum-entities path is fallback.

## FILE: `sources/multimedia/v4l-utils/utils/common/media-info.h`
- **Purpose:** Public API for media device detection and topology/info reporting.
- **Important symbols/config:** `enum media_type`, function declarations for type/device mapping and entity/link descriptions.
- **Dependencies:** C++ `std::string` and Linux dev types.
- **Integration role:** Interface consumed by tools needing media graph introspection.
- **Risks:** API mixes data-return and printing side effects (especially `mi_media_info_for_fd`).
- **Study notes:** Use `is_invalid`/`function` out-params to detect topology inconsistencies programmatically.

## FILE: `sources/multimedia/v4l-utils/utils/common/toml.c`
- **Purpose:** Embedded `tomlc99` parser implementation for TOML parsing/typing/access helpers.
- **Important symbols/config:** parse entrypoints (`toml_parse`, `toml_parse_file`), conversion helpers (`toml_rtoi`, `toml_rtos`, `toml_rtots`), tokenizer/parser internals.
- **Dependencies:** libc parsing/runtime; local `toml.h`.
- **Integration role:** Underpins TOML keymap parsing and any other structured config usage in this subtree.
- **Risks:** Uses `setjmp`/`longjmp` error handling; parser depth limits (`tpath` size 10); hand-rolled tokenizer/parser can be fragile on edge cases.
- **Study notes:** Public API is stable and small; internal parser code is large but self-contained.

## FILE: `sources/multimedia/v4l-utils/utils/common/toml.h`
- **Purpose:** Public header for TOML parse/access/conversion API.
- **Important symbols/config:** opaque `toml_table_t`/`toml_array_t`, typed conversion functions, timestamp struct, `TOML_EXTERN`.
- **Dependencies:** stdio/stdint, C/C++ linkage macro.
- **Integration role:** Interface boundary for embedded TOML parser.
- **Risks:** Callers must follow ownership rules (`toml_free`, `free` for returned strings).
- **Study notes:** `toml_array_kind/type` are key for safe traversal.

## FILE: `sources/multimedia/v4l-utils/utils/common/v4l-helpers.h`
- **Purpose:** Large C helper layer wrapping V4L2/libv4l2 ioctls, fd abstraction, format/buffer/queue utilities.
- **Important symbols/config:** `struct v4l_fd`, `v4l_*` wrapper family, `struct v4l_buffer`, `struct v4l_queue`, control/selection helpers.
- **Dependencies:** Linux V4L2 headers, optional `__LIBV4L2_H` wrappers, POSIX I/O/mmap/ioctl.
- **Integration role:** Foundational abstraction used by both C and C++ helper layers and utility binaries.
- **Risks:** Inline-heavy header means behavior is compile-context sensitive; ownership of mapped/exported buffers/fds is complex and error-prone.
- **Study notes:** Follow lifecycle patterns: `v4l_fd_init/open` -> format setup -> queue req/map -> stream -> unmap/free.

## FILE: `sources/multimedia/v4l-utils/utils/common/v4l-stream.c`
- **Purpose:** Stream codec glue for frame transport: RLE compress/decompress and FWHT codec context management.
- **Important symbols/config:** `rle_compress`, `rle_decompress`, `rle_calc_bpl`, `fwht_alloc/free/compress/decompress`.
- **Dependencies:** Stream packet magic constants (`v4l-stream.h`), FWHT frontend (`codec-fwht.h` and `codec-v4l2-fwht` path).
- **Integration role:** Converts raw captured frames into transportable compressed payloads and updates reference frame state after decode.
- **Risks:** RLE is 4-byte-group based and intentionally lossy for sentinel replacement; FWHT path assumes macroblock-aligned coded dimensions.
- **Study notes:** Compare `copy_cap_to_ref` with `prepare_raw_frame` logic to verify plane/stride consistency.

## FILE: `sources/multimedia/v4l-utils/utils/common/v4l-stream.h`
- **Purpose:** Packet protocol and codec context definitions for V4L stream transport.
- **Important symbols/config:** packet IDs/version, format/frame header size macros, RLE sentinel constants, `struct codec_ctx`, FWHT/RLE APIs.
- **Dependencies:** V4L2 types, `codec-v4l2-fwht.h`.
- **Integration role:** Shared wire-format contract for sender/receiver implementations.
- **Risks:** Many byte-size macros must stay synchronized with serialized layout; network byte-order assumptions are mandatory.
- **Study notes:** Read packet-structure comments before touching serializer/deserializer code.

## FILE: `sources/multimedia/v4l-utils/utils/common/v4l2-controls.patch`
- **Purpose:** Compatibility patch adding `_BITUL` fallback macro in `v4l2-controls.h`.
- **Important symbols/config:** `#ifndef _BITUL` guard with `#define _BITUL(x) (1U << (x))`.
- **Dependencies:** Applied against kernel UAPI header copies.
- **Integration role:** Prevents build breaks where `_BITUL` is missing in older header sets.
- **Risks:** If upstream definition changes width/typing expectations, local fallback may differ.
- **Study notes:** Keep as a minimal forward/backward compatibility shim when syncing header versions.

