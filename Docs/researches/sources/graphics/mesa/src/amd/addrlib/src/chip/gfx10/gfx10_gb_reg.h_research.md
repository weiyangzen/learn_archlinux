# Research: sources/graphics/mesa/src/amd/addrlib/src/chip/gfx10/gfx10_gb_reg.h

Source group: `group-020678-fac9a4ea6b12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/addrlib/src/chip/gfx10/gfx10_gb_reg.h`

**Purpose**
- Defines a GFX10-specific register layout union for `GB_ADDR_CONFIG`, used to interpret/compose a 32-bit hardware register value via typed bitfields.
- Acts as a low-level ABI bridge between raw register words and structured fields in AMD addrlib code.

**Important symbols / configuration**
- Include guard: `__GFX10_GB_REG_H__`.
- Endianness gate:
  - Requires exactly one of `LITTLEENDIAN_CPU` or `BIGENDIAN_CPU`.
  - Hard compile failure otherwise: `#error "BIGENDIAN_CPU or LITTLEENDIAN_CPU must be defined"`.
- Union: `GB_ADDR_CONFIG_GFX10`
  - Bitfield struct aliases: `bitfields`, `bits`.
  - Raw views: `u32All`, `i32All`, `f32All`.
- Bitfields (logical fields, little-endian ordering shown):
  - `NUM_PIPES : 3`
  - `PIPE_INTERLEAVE_SIZE : 3`
  - `MAX_COMPRESSED_FRAGS : 2`
  - `NUM_PKRS : 3`
  - Reserved padding: `: 21`

**Dependencies**
- Depends on preprocessor-provided CPU endianness macros from build/system headers.
- Relies on C bitfield packing behavior matching expected compiler/target conventions for this codebase.

**Integration role**
- Used by GFX10 address library paths that need GB (Graphics Backend) addressing configuration to compute tiling/interleave/compression-related behavior.
- Likely consumed wherever register blobs are decoded from firmware/kernel-provided values into addrlib calculations.

**Risks / caveats**
- Bitfield layout is compiler- and ABI-sensitive; portability issues can arise if toolchain assumptions change.
- Missing/incorrect endianness macro causes build break or silent misdecode if forced incorrectly.
- `f32All`/`i32All` alias members are convenient but can encourage unsafe reinterpretation if used outside controlled register parsing.
- Reserved bits are unnamed and unvalidated here; callers must avoid assuming semantics for those 21 bits.

**Study notes**
- Verify where `GB_ADDR_CONFIG_GFX10` is read/written to confirm value source (MMIO dump, metadata, kernel query).
- Track enum/lookup logic mapping field encodings (`NUM_PIPES`, `PIPE_INTERLEAVE_SIZE`, etc.) to real numeric hardware parameters.
- Check neighboring GFX generations’ headers to understand compatibility deltas and shared decoding patterns.

