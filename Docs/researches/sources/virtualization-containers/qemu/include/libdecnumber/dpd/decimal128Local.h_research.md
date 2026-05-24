# Research: sources/virtualization-containers/qemu/include/libdecnumber/dpd/decimal128Local.h

Source group: `group-036440-4ea161bfd41f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/libdecnumber/dpd/decimal128.h`

**Purpose**
Defines the public interface and format constants for IEEE-style 128-bit decimal floating-point values (`decimal128`) in the decNumber DPD path.

**Important symbols / configuration**
- Identity metadata: `DEC128NAME`, `DEC128FULLNAME`, `DEC128AUTHOR`.
- Format limits: `DECIMAL128_Bytes=16`, `DECIMAL128_Pmax=34`, `DECIMAL128_Emax=6144`, `DECIMAL128_Emin=-6143`, `DECIMAL128_Bias=6176`, `DECIMAL128_String=43`, `DECIMAL128_EconL=12`, `DECIMAL128_Ehigh=...`.
- Build-time guard: if `DECNUMDIGITS` is predefined, it must be `>=34`; otherwise hard error.
- Fallback definition: `#define DECNUMDIGITS DECIMAL128_Pmax` when unset.
- Type: `typedef struct { uint8_t bytes[16]; } decimal128;`
- Special encodings: `DECIMAL_NaN`, `DECIMAL_sNaN`, `DECIMAL_Inf` (shared if not already defined).
- API surface:
  - String conversion: `decimal128FromString`, `decimal128ToString`, `decimal128ToEngString`
  - decNumber conversion: `decimal128FromNumber`, `decimal128ToNumber`
  - Canonicalization: `decimal128IsCanonical`, `decimal128Canonical`

**Dependencies**
- Requires `libdecnumber/decNumber.h` (`decNumber`, `decContext`).
- Includes `decimal128Local.h` for local sign-manipulation macros.
- Uses fixed-width integer types (`uint8_t`, `uint32_t`) expected via upstream includes.

**Integration role**
Acts as the stable header contract between generic decNumber arithmetic/context code and the concrete 128-bit packed DPD representation used by GCC/QEMU-imported decimal support.

**Risks**
- `DECNUMDIGITS` mismatch can break safety/compatibility at compile time.
- Byte-level layout is explicit; incorrect endianness handling in implementation/macros can corrupt sign/fields.
- Special-value constants are conditionally defined; inconsistent prior definitions could create subtle ABI/behavior divergence.

**Study notes**
- `Ehigh` ties exponent bias and precision into representable high range; useful when tracing canonical/exponent boundary behavior.
- Header is declaration-only; exact encoding/rounding behavior lives in implementation `.c` files and `decNumber` core.

---

## FILE: `sources/virtualization-containers/qemu/include/libdecnumber/dpd/decimal128Local.h`

**Purpose**
Provides local macros for sign-bit manipulation on `decimal128` values, used by compiler/runtime paths outside core decNumber APIs.

**Important symbols / configuration**
- Guarded by `#if !defined(DECIMAL128LOCAL)` (note: nonstandard guard style; no explicit `#define` in this file).
- Macros:
  - `decimal128SetSign(d,b)` sets sign bit (assumes sign previously zero).
  - `decimal128ClearSign(d)` clears sign bit.
  - `decimal128FlipSign(d)` toggles sign bit.
- Endianness-sensitive sign-byte index: `bytes[WORDS_BIGENDIAN ? 0 : 15]`.

**Dependencies**
- Depends on `decimal128` layout from `decimal128.h`.
- Requires `WORDS_BIGENDIAN` configuration from build system/platform headers.

**Integration role**
Supplies low-level mutators likely consumed by compiler decimal builtins/runtime code needing fast sign control without full decode/encode paths.

**Risks**
- `SetSign` assumption (“sign was previously zero”) can misbehave if caller violates precondition.
- If `WORDS_BIGENDIAN` is wrong or undefined for target, sign bit is written to wrong byte.
- Macro form (not inline function) can have argument side-effect hazards if misused.

**Study notes**
- Good checkpoint when auditing negative-zero behavior and sign-preserving transforms.
- Guard pattern suggests inclusion discipline is handled externally; worth verifying in including translation units.

---

## FILE: `sources/virtualization-containers/qemu/include/libdecnumber/dpd/decimal32.h`

**Purpose**
Declares the 32-bit decimal floating-point type (`decimal32`) and its conversion/canonicalization API for decNumber DPD integration.

**Important symbols / configuration**
- Metadata: `DEC32NAME`, `DEC32FULLNAME`, `DEC32AUTHOR`.
- Format constants: `DECIMAL32_Bytes=4`, `DECIMAL32_Pmax=7`, `DECIMAL32_Emax=96`, `DECIMAL32_Emin=-95`, `DECIMAL32_Bias=101`, `DECIMAL32_String=15`, `DECIMAL32_EconL=6`, `DECIMAL32_Ehigh=...`.
- `DECNUMDIGITS` compile-time check requires `>=7` when predefined.
- Default `DECNUMDIGITS` set to `DECIMAL32_Pmax` when absent.
- Type: `typedef struct { uint8_t bytes[4]; } decimal32;`
- Shared special encodings: `DECIMAL_NaN`, `DECIMAL_sNaN`, `DECIMAL_Inf` if undefined.
- APIs mirror other widths: from/to string, from/to `decNumber`, canonical checks/transforms.

**Dependencies**
- Includes `libdecnumber/decNumber.h`.
- Uses decNumber core types and fixed-width integers.

**Integration role**
Provides the smallest decimal interchange/storage format interface; used where compact decimal representation is needed with decNumber interoperability.

**Risks**
- Same cross-module `DECNUMDIGITS` coupling risk as other widths.
- Raw-byte representation can hide portability bugs if caller assumes native integer layout.
- Conditional special constants may drift if multiple headers define conflicting values first.

**Study notes**
- API symmetry with decimal64/128 simplifies generic wrapper design.
- `DECIMAL32_String=15` indicates max textual buffer (+1 terminator) for safe formatting paths.

---

## FILE: `sources/virtualization-containers/qemu/include/libdecnumber/dpd/decimal64.h`

**Purpose**
Defines the 64-bit decimal floating-point public contract (`decimal64`) in the same DPD/decNumber family.

**Important symbols / configuration**
- Metadata: `DEC64NAME`, `DEC64FULLNAME`, `DEC64AUTHOR`.
- Format constants: `DECIMAL64_Bytes=8`, `DECIMAL64_Pmax=16`, `DECIMAL64_Emax=384`, `DECIMAL64_Emin=-383`, `DECIMAL64_Bias=398`, `DECIMAL64_String=24`, `DECIMAL64_EconL=8`, `DECIMAL64_Ehigh=...`.
- `DECNUMDIGITS` safety check requires `>=16` if predefined.
- Fallback `DECNUMDIGITS` definition when unset.
- Type: `typedef struct { uint8_t bytes[8]; } decimal64;`
- Special-value constants identical pattern to 32/128 headers.
- Declared APIs: string conversion, `decNumber` conversion, canonicalization helpers.

**Dependencies**
- Includes `libdecnumber/decNumber.h`.
- Uses decNumber context/number types and fixed-width integers.

**Integration role**
Middle-precision decimal format bridging storage/ABI representations and generic decNumber arithmetic/context execution.

**Risks**
- Compile-time digit-capacity mismatch via `DECNUMDIGITS` can invalidate assumptions in conversion code.
- Byte-array interface requires strict adherence to DPD encoding conventions in implementation.
- Header-level consistency across decimal32/64/128 is critical; drift can break generic code paths.

**Study notes**
- Constants show predictable scaling across 32/64/128; useful when validating shared conversion logic.
- Canonicalization APIs indicate multiple bit-pattern encodings may map to equivalent numeric values; callers may need canonical form before compare/serialize.

