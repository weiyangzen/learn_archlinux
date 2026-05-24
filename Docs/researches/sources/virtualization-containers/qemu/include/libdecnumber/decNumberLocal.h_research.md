# Research: sources/virtualization-containers/qemu/include/libdecnumber/decNumberLocal.h

Source group: `group-036439-23742eac73c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/libdecnumber/dconfig.h`
- **Purpose:** Minimal build-time config shim for libdecnumber, selecting endianness and default decimal packing.
- **Important symbols/config:** `WORDS_BIGENDIAN` is derived from `HOST_BIG_ENDIAN`; `DECDPUN` defaults to `3` only if not already defined.
- **Dependencies:** Expects `HOST_BIG_ENDIAN` from the build system/toolchain config.
- **Integration role:** Feeds platform traits into internal headers (notably `decNumberLocal.h`) so bit/word decoding macros choose correct byte order.
- **Risks:** Wrong `HOST_BIG_ENDIAN` value causes silent misdecode in fixed-format decimal paths; `DECDPUN` must stay consistent across all compilation units.

### `sources/virtualization-containers/qemu/include/libdecnumber/decContext.h`
- **Purpose:** Public context contract for decimal arithmetic behavior (precision, exponent limits, rounding, traps, status).
- **Important symbols/config:** `decContext` struct; `enum rounding`; status/trap flags (`DEC_*`), grouped masks (`DEC_Errors`, `DEC_Information`); init presets (`DEC_INIT_DECIMAL32/64/128`); API for status/rounding management.
- **Dependencies:** Used by nearly all decNumber APIs; relies on fixed-width integer types and shared flag semantics across modules.
- **Integration role:** Central runtime control object passed into operations to enforce IEEE-style behavior and collect exceptions.
- **Risks:** Caller can set invalid field values despite comments requiring invariants; behavior changes if `DECEXTFLAG`/`DECSUBSET` are toggled at build time; `DEC_ROUND_DEFAULT` includes a trailing semicolon (macro-usage footgun in some contexts).
- **Study notes:** Distinguish `status` (raised conditions) vs `traps` (which conditions should signal), and track which flags are informational vs error-class.

### `sources/virtualization-containers/qemu/include/libdecnumber/decDPD.h`
- **Purpose:** Auto-generated lookup-table header for fast DPD/BCD/binary conversions in IEEE decimal encodings.
- **Important symbols/config:** Conditional table emit via `DEC_BCD2DPD`, `DEC_DPD2BCD`, `DEC_BIN2DPD`, `DEC_DPD2BIN`, `DEC_DPD2BINK`, `DEC_DPD2BINM`, `DEC_BIN2CHAR`, `DEC_DPD2BCD8`, `DEC_BIN2BCD8`.
- **Dependencies:** Consumers must define only needed `DEC_*` toggles before include; table types use fixed-width integers.
- **Integration role:** Performance backbone for fixed-precision decimal encode/decode and coefficient unpacking macros in local internals.
- **Risks:** Large header can bloat object size/compile time if many tables are enabled; incorrect or inconsistent table-selection macros across units can cause linkage/build issues.
- **Study notes:** Table comments document exact index/value domains and packed layout (including embedded length bytes), which is key for understanding decode macros.

### `sources/virtualization-containers/qemu/include/libdecnumber/decNumber.h`
- **Purpose:** Public arbitrary-precision decimal type and operation API.
- **Important symbols/config:** `decNumber` struct (`digits`, `exponent`, `bits`, `lsu[]`); special/sign bit masks (`DECNEG`, `DECINF`, `DECNAN`, `DECSNAN`); compile-time storage model (`DECDPUN`, `DECNUMDIGITS`, `DECNUMUNITS`); full arithmetic/conversion function surface.
- **Dependencies:** Includes `decContext.h`; implementation requires matching compile-time constants across library objects.
- **Integration role:** Main user-facing arithmetic layer, with context-driven semantics and support for both integer/string and decimal-float interop helpers.
- **Risks:** Coefficient storage is variable-length by convention (extra units may follow `lsu[0]`), so allocation/layout mistakes can corrupt memory; ABI/behavior mismatches if `DECDPUN`/`DECNUMDIGITS` differ between objects.
- **Study notes:** Read the notes on coefficient layout and string buffer sizing (`digits+14`) before writing wrappers or FFI bindings.

### `sources/virtualization-containers/qemu/include/libdecnumber/decNumberLocal.h`
- **Purpose:** Internal-only tuning/types/macros shared by libdecnumber implementation files.
- **Important symbols/config:** Performance/debug toggles (`DECUSE64`, `DECCHECK`, `DECALLOC`, `DECTRACE`, `DECBUFFER`); type aliases; internal tables (`DECPOWERS`, `DPD2BIN*`, etc.); arithmetic helpers (`LONGMUL32HI`, `D2U`, `TODIGIT`); fixed-format decode/test macros (`DFIS*`, `GETCOEFF*`, `CANONDPD*`).
- **Dependencies:** Includes `dconfig.h` and `decContext.h`; assumes `decNumber.h` or fixed-format headers are already included for some sections/macros.
- **Integration role:** Bridges platform details (endianness/word access), arbitrary-precision paths, and fixed-precision IEEE decimal formats in one macro-heavy layer.
- **Risks:** Pointer-cast access macros (`UINTAT`, `USHORTAT`) can be sensitive to alignment/aliasing rules; macro complexity makes debugging hard; placeholder `GETWCOEFF(df, bcd) {??}` is intentionally non-usable and must stay unreachable.
- **Study notes:** Treat this file as the implementation contract: many “magic” constants/masks directly encode IEEE decimal bit layouts and are easiest to understand alongside decSingle/decDouble/decQuad code.

