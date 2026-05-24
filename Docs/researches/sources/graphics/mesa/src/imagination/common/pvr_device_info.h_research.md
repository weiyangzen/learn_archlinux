# Research: sources/graphics/mesa/src/imagination/common/pvr_device_info.h

Source group: `group-021427-aac60d802b67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/imagination/common/meson.build`
- **Purpose:** Builds `libpowervr_common` (static) for shared Imagination/PowerVR helper code.
- **Important symbols/config:** Source set includes debug/device-info/dump/util/ycbcr modules; adds `sha1_h`; `gnu_symbol_visibility: 'hidden'`.
- **Dependencies:** Uses include dirs `inc_include`, `inc_src`, `inc_imagination`; compile args `imagination_c_args`, `no_override_init_args`.
- **Integration role:** This is the common utility library consumed by higher PowerVR Mesa components.
- **Risks:** File list is manual; missing/extra source entries can silently desync common functionality.

### `sources/graphics/mesa/src/imagination/common/pvr_debug.c`
- **Purpose:** Parses `PVR_DEBUG` environment flags into a global runtime bitmask.
- **Important symbols/config:** `uint32_t PVR_DEBUG`; `debug_control[]`; `DEBUG_GET_ONCE_FLAGS_OPTION(pvr_debug, "PVR_DEBUG", ...)`; `pvr_process_debug_variable()`.
- **Dependencies:** Mesa `util/u_debug.h` option parser; `pvr_debug.h` flag definitions.
- **Integration role:** Central debug toggle point used by driver code via `PVR_IS_DEBUG_SET(...)`.
- **Risks:** Global mutable state; one-time env parsing behavior can surprise dynamic reconfiguration; implied flag coupling (`DUMP_CONTROL_STREAM` forces `TRACK_BOS`).

### `sources/graphics/mesa/src/imagination/common/pvr_debug.h`
- **Purpose:** Declares debug flag API and bit assignments.
- **Important symbols/config:** `PVR_IS_DEBUG_SET(x)` (with `unlikely`), flag bits (`PVR_DEBUG_DUMP_CONTROL_STREAM`, etc.), `extern uint32_t PVR_DEBUG`.
- **Dependencies:** `util/macros.h` for `BITFIELD_BIT`; `<stdint.h>`.
- **Integration role:** Shared include for conditionally enabling diagnostics/features across modules.
- **Risks:** Macro-based access is compile-time token pasting; typo in suffix names becomes compile error, not runtime-safe.

### `sources/graphics/mesa/src/imagination/common/pvr_device_info.c`
- **Purpose:** Maps hardware IDs (BVNC/public name) to concrete `pvr_device_info`.
- **Important symbols/config:** `device_infos[]`; `pvr_device_info_init()` switch over packed BVNC; `pvr_device_info_init_public_name()` case-insensitive lookup.
- **Dependencies:** Multiple generated per-device headers under `device_info/`; `pvr_device_info.h`; `util/u_string.h`.
- **Integration role:** Entry point for device capability population used by runtime/feature checks.
- **Risks:** Hand-maintained table/switch can drift; unsupported BVNC hits `assert(!"Unsupported Device")` before returning `-ENODEV` (debug vs release behavior differences).

### `sources/graphics/mesa/src/imagination/common/pvr_device_info.h`
- **Purpose:** Defines device identity/capability data model and feature query macros.
- **Important symbols/config:** BVNC pack/unpack macros; `PVR_HAS_FEATURE`, `PVR_FEATURE_VALUE`, `PVR_GET_FEATURE_VALUE`; enhancement/quirk accessors; `struct pvr_device_info` + runtime info.
- **Dependencies:** `util/log.h`, `util/macros.h`, standard integer/errno/assert headers.
- **Integration role:** Core contract for all hardware-conditional behavior in this driver.
- **Risks:** Heavy macro usage (GNU statement expressions) and `assert(0)` in `PVR_GET_FEATURE_VALUE` may be unsafe in non-debug expectations; hand-maintained schema can desync from hwdefs.

### `sources/graphics/mesa/src/imagination/common/pvr_dump.c`
- **Purpose:** Implements hex dump rendering with context-safe buffer traversal.
- **Important symbols/config:** `pvr_dump_buffer_hex()`; `pvr_dump_hex_ctx_*`; line sizing (`HEX_WORD_SIZE`, `HEX_LINE_SIZE`); zero-line/trailing-zero collapsing logic.
- **Dependencies:** `pvr_dump.h` framework, `pvr_util.h` digit helpers, `util/u_math.h`.
- **Integration role:** Low-level binary introspection used by debug dump paths.
- **Risks:** Strict context state assumptions; incorrect caller push/pop usage invalidates context; truncation/collapse heuristics optimize readability but can hide exact raw continuity unless understood.

### `sources/graphics/mesa/src/imagination/common/pvr_dump.h`
- **Purpose:** Header-only dump framework: hierarchical contexts, guarded buffer cursor operations, and many typed field printers.
- **Important symbols/config:** `struct pvr_dump_ctx`, `struct pvr_dump_buffer_ctx`, `pvr_dump_begin/end`, push/pop API, `__pvr_dump_ctx_invalid` sentinel contract, `PVR_DUMP_FIELD_COLUMN_WIDTH`.
- **Dependencies:** C stdio/stdarg/inttypes; `pvr_types.h`, `pvr_util.h`, Mesa macros/math.
- **Integration role:** Shared diagnostics substrate used by `pvr_dump.c`, `pvr_dump_info.c`, and likely other debug emitters.
- **Risks:** API relies on discipline (top-context-only mutation); misuse marks `ok=false` and may cascade failures; `flockfile/funlockfile` scope means mismatched begin/end can affect output locking.

### `sources/graphics/mesa/src/imagination/common/pvr_dump_info.c`
- **Purpose:** Emits structured physical-device debug report to `stderr`.
- **Important symbols/config:** `pvr_dump_physical_device_info()`; helper printers for BVNC/DRM version/compatible strings; includes `PACKAGE_VERSION` + `MESA_GIT_SHA1`.
- **Dependencies:** `git_sha1.h`, `pvr_dump_info.h`, `pvr_dump.h`.
- **Integration role:** Human-readable runtime diagnostics for driver/device/platform metadata.
- **Risks:** Assumes many pointers/fields are valid (limited null-guarding); output side effects go directly to stderr.

### `sources/graphics/mesa/src/imagination/common/pvr_dump_info.h`
- **Purpose:** Declares input payload for device info dumping.
- **Important symbols/config:** `struct pvr_device_dump_info` (device info, runtime info, DRM display/render tuples with compat strings); `pvr_dump_physical_device_info()`.
- **Dependencies:** `pvr_device_info.h`.
- **Integration role:** Bridge struct aggregating data from DRM + device probing into one dump call.
- **Risks:** Ownership/lifetime of nested pointers is external and undocumented here.

### `sources/graphics/mesa/src/imagination/common/pvr_iface.h`
- **Purpose:** Defines USC program interface indices/constants shared between driver and shader interfaces.
- **Important symbols/config:** Enums for query/copy/reset/clear/SPM/load-store/IDFWDF register slots; IDFWDF texture constants; PCK bitfield offsets/masks.
- **Dependencies:** Implicitly expects `VK_FORMAT_*` and `BITFIELD_BIT` availability from includer context.
- **Integration role:** ABI-like contract for register layout between generated/handwritten shader code and CPU setup code.
- **Risks:** Numeric slot constants are fragile; any mismatch with shader expectations causes silent corruption. Header self-sufficiency is weak (implicit include dependencies).

### `sources/graphics/mesa/src/imagination/common/pvr_limits.h`
- **Purpose:** Centralizes driver constants used to fill Vulkan physical-device limits and related sizing logic.
- **Important symbols/config:** Attachment/queue/viewport/descriptor limits; alignment constants; `PVR_RENDER_TARGETS_PER_FRAMEBUFFER(dev_info)` derived from `max_multisample`.
- **Dependencies:** `hwdef/rogue_hw_defs.h`, `pvr_device_info.h`, `util/u_math.h`.
- **Integration role:** Shared policy layer for capability reporting and internal resource sizing.
- **Risks:** Some limits are policy/arbitrary (documented); macro uses runtime feature query/assert path if feature missing.

### `sources/graphics/mesa/src/imagination/common/pvr_util.c`
- **Purpose:** Provides precomputed lookup tables for fast decimal-digit estimation.
- **Important symbols/config:** `est_log10_from_log2`, `u32_powers_of_ten`, `u64_powers_of_ten`.
- **Dependencies:** Backed by declarations/inlines in `pvr_util.h`.
- **Integration role:** Performance helper backing formatting/dump utilities (`u32_dec_digits`, `u64_dec_digits`).
- **Risks:** Correctness depends on LUT consistency with bit-scan behavior assumptions.

### `sources/graphics/mesa/src/imagination/common/pvr_util.h`
- **Purpose:** Common utility inlines for address alignment and digit-width calculations.
- **Important symbols/config:** `pvr_dev_addr_is_aligned`; `u32/u64_bin_digits`; `u32/u64_dec_digits`; `u32/u64_hex_digits`; extern LUT declarations.
- **Dependencies:** `pvr_types.h`, `util/bitscan.h`, `util/u_math.h`.
- **Integration role:** Low-level helper layer reused by dump and other formatting/math code.
- **Risks:** Decimal digit functions rely on `util_last_bit(0)`/`util_last_bit64(0)` semantics being safe with zero input.

### `sources/graphics/mesa/src/imagination/common/pvr_ycbcr.c`
- **Purpose:** Populates a static YUV CSC table in mapped memory with predefined conversion matrices.
- **Important symbols/config:** `PVR_YCBCR_SLOTS=9`; packed table structs; constants (`RGB_IDENTITY`, `YCBCR_709`, etc.); `pvr_setup_static_yuv_csc_table()`.
- **Dependencies:** `pvr_ycbcr.h`; `util/macros.h` (`PACKED`); uses `memcpy`.
- **Integration role:** Initializes fixed CSC slots likely consumed by sampling/format conversion paths.
- **Risks:** No bounds/null checks on `map`/`offset`; each slot struct has 32 `uint16_t` entries but source arrays are shorter, so trailing slot data remains whatever was in memory unless pre-zeroed.

### `sources/graphics/mesa/src/imagination/common/pvr_ycbcr.h`
- **Purpose:** Public interface and slot IDs for static YCbCr CSC table setup.
- **Important symbols/config:** `pvr_setup_static_yuv_csc_table(...)`; `PVR_YCBCR_SLOT_*` constants 0..8.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Provides slot-number contract for producers/consumers of the CSC table layout.
- **Risks:** Slot indices are positional ABI; reorder/renumber breaks consumers unless updated everywhere.

