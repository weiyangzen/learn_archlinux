# Research: sources/virtualization-containers/qemu/libdecnumber/dpd/decimal128.c

Source group: `group-036469-07aac46af946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/libdecnumber/dpd/decimal128.c`

- **Purpose**: Implements IEEE 754 decimal128 encode/decode and string conversion on top of `decNumber` (`decNumber <-> decimal128`, `string <-> decimal128`), plus canonicalization helpers.
- **Key entry points**:
  - `decimal128FromNumber`, `decimal128ToNumber`
  - `decimal128ToString`, `decimal128ToEngString`, `decimal128FromString`
  - `decimal128IsCanonical`, `decimal128Canonical`
- **Important symbols/config**:
  - `DECNUMDIGITS 34` (workspace size for `decNumber`)
  - Uses decimal128 constants/macros (`DECIMAL128_Pmax`, `_Emax/_Emin`, `_Bias`, `_Ehigh`, `DECIMAL_Inf/NaN/sNaN`)
  - Endianness path via `DECLITEND`
  - Combination-field decode via `COMBEXP[32]`, `COMBMSD[32]`
  - DPD conversion via `decDigitsToDPD` / `decDigitsFromDPD`
- **Behavior details**:
  - Pre-rounds/clamps out-of-range inputs using `decNumberPlus` with `DEC_INIT_DECIMAL128` context and caller round mode.
  - Preserves negative zero sign after normalization (`dw.bits |= dn->bits & DECNEG`).
  - Handles special values (`Inf`, `qNaN`, `sNaN`) including payload packing/unpacking when payload fits.
  - `decimal128ToString` manually decodes 11 declets and formats plain/exponential output.
- **Dependencies**:
  - Headers: `decNumber.h`, `decNumberLocal.h`, `decimal128.h`, `dconfig.h`
  - External tables/routines from `decimal64.c` and `decDPD` tables (`DPD2BIN`, `BIN2CHAR`).
- **Integration role**:
  - 128-bit frontend layer over shared DPD machinery; participates in common decimal floating formatting/parsing flow in libdecnumber.
- **Risks / edge cases**:
  - Heavy bitfield packing and manual declet extraction are error-prone for maintenance.
  - Correctness depends on compile-time endianness macro and struct overlay assumptions.
  - String buffer contract (`>=24 chars`) is stated but not enforced in code.
  - Canonical checks are encode-after-decode comparisons; behavior tied to exact canonical encoder.
- **Study notes**:
  - Read with `decimal64.c` shared tables/utilities first, then compare this file’s larger bit layout (4 words, 11 declets).
  - Focus on combination-field construction and exponent fold-down (`DEC_Clamped`) paths.

---

## `sources/virtualization-containers/qemu/libdecnumber/dpd/decimal32.c`

- **Purpose**: Implements decimal32 format conversions and formatting/parsing around `decNumber`.
- **Key entry points**:
  - `decimal32FromNumber`, `decimal32ToNumber`
  - `decimal32ToString`, `decimal32ToEngString`, `decimal32FromString`
  - `decimal32IsCanonical`, `decimal32Canonical`
- **Important symbols/config**:
  - `DECNUMDIGITS 7`
  - Uses decimal32 bounds/constants (`DECIMAL32_Pmax`, exponent limits, bias/high)
  - Fast path enabled when `DECDPUN==3 && pad==0` using `BIN2DPD` directly
  - Combination decode through shared `COMBEXP`/`COMBMSD`
- **Behavior details**:
  - Performs pre-rounding for overflow/underflow risk, then encodes sign/combination/exponent/coefficient.
  - Decoding path computes required declets dynamically for compact coefficient reconstruction.
  - `decimal32ToString` decodes two declets, then formats plain or exponential string.
- **Dependencies**:
  - Same core headers as other sizes; relies on shared tables/routines defined in `decimal64.c`.
- **Integration role**:
  - 32-bit specialization of the same conversion framework, likely used where compact decimal interchange is needed.
- **Risks / edge cases**:
  - Tight bit slicing (`20/10-bit` regions) and combination-field logic are fragile under refactors.
  - Direct `uInt*` overlay writes assume alignment/ABI expectations.
  - Buffer-size precondition for string output is caller responsibility.
- **Study notes**:
  - Good minimal model of the family: easiest file to learn combination field and DPD conversion before 64/128 variants.
  - Compare fast path vs general `decDigitsToDPD` path to understand performance intent.

---

## `sources/virtualization-containers/qemu/libdecnumber/dpd/decimal64.c`

- **Purpose**: Implements decimal64 conversions and also hosts shared DPD infrastructure used by decimal32/64/128.
- **Key entry points (format layer)**:
  - `decimal64FromNumber`, `decimal64ToNumber`
  - `decimal64ToString`, `decimal64ToEngString`, `decimal64FromString`
  - `decimal64IsCanonical`, `decimal64Canonical`
- **Shared infrastructure defined here**:
  - Lookup tables: `COMBEXP[32]`, `COMBMSD[32]`
  - DPD packing/unpacking utilities: `decDigitsToDPD`, `decDigitsFromDPD`
  - Pulls conversion tables from `decDPD.h` via feature macros (`DEC_BIN2CHAR`, `DEC_DPD2BIN`, `DEC_BIN2DPD`, `DEC_DPD2BCD` depending on `DECDPUN`)
- **Important symbols/config**:
  - `DECNUMDIGITS 16` for local `decNumber` workspace
  - `DECMAX754 34`, `DECMAXUNITS` used by shared helpers
  - `DECDPUN` controls algorithm shape and fast paths
- **Behavior details**:
  - Format logic mirrors 32/128 flow: range pre-check + rounding, special handling, combination field/exponent packing, endian-aware storage.
  - Includes `DECDPUN==3` fast path for coefficient packing.
  - `decDigitsToDPD` supports optional left-shift (`shift`) for fold-down/clamp padding.
  - `decDigitsFromDPD` reconstructs coefficient carefully to avoid overflow in “extra declet” cases.
- **Dependencies**:
  - Core decNumber headers + `decimal64.h` + `decDPD.h` tables.
  - Other size modules depend on symbols exported here.
- **Integration role**:
  - Central implementation file: both decimal64 API and common low-level conversion engine for all DPD-based decimal formats.
- **Risks / edge cases**:
  - Shared helpers are high-impact: defects propagate to decimal32 and decimal128.
  - Conditional code by `DECDPUN` significantly changes execution paths; less-used configurations may be under-tested.
  - Bit-boundary crossing logic (`uoff` arithmetic) is subtle and maintenance-sensitive.
- **Study notes**:
  - This is the anchor file for understanding the subsystem.
  - Study order: `COMBEXP/COMBMSD` tables -> `decDigitsToDPD`/`decDigitsFromDPD` -> `decimal64From/ToNumber` -> then map patterns to 32/128 files.

