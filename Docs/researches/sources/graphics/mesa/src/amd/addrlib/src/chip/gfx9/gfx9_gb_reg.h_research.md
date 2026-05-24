# Research: sources/graphics/mesa/src/amd/addrlib/src/chip/gfx9/gfx9_gb_reg.h

Source group: `group-020681-ecad3c232b0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/chip/gfx9/gfx9_gb_reg.h`

### Purpose
Defines a GFX9 register-layout union (`GB_ADDR_CONFIG_GFX9`) for the GB address configuration register, exposing both raw 32-bit access and named bitfield access for address/tile topology parameters.

### Important symbols / configuration
- Include guard: `__GFX9_GB_REG_H__`
- Endianness gate:
  - Requires exactly one of `LITTLEENDIAN_CPU` or `BIGENDIAN_CPU`.
  - Emits `#error` if neither is defined.
- Core type: `union GB_ADDR_CONFIG_GFX9`
  - `struct bitfields` / alias `bits` with endianness-specific bit ordering.
  - Raw aliases: `u32All`, `i32All`, `f32All`.
- Key bitfields (logical register fields):
  - `NUM_PIPES`, `PIPE_INTERLEAVE_SIZE`, `MAX_COMPRESSED_FRAGS`
  - `BANK_INTERLEAVE_SIZE`, `NUM_BANKS`
  - `SHADER_ENGINE_TILE_SIZE`, `NUM_SHADER_ENGINES`
  - `NUM_GPUS`, `MULTI_GPU_TILE_SIZE`
  - `NUM_RB_PER_SE`, `ROW_SIZE`
  - `NUM_LOWER_PIPES`, `SE_ENABLE`
  - Includes reserved/unnamed bits.

### Dependencies
- Relies on preprocessor-provided CPU endianness macros.
- Uses plain C bitfields and fixed-width assumption of `unsigned int` being 32-bit compatible with this register layout.

### Integration role
- Acts as a low-level hardware register spec mirror in AMD addrlib (GFX9 chip path).
- Likely consumed by address-computation/setup code that interprets GB address config from registers/firmware and derives tiling/interleave behavior.

### Risks / caveats
- C bitfield layout is compiler/ABI-sensitive; this header mitigates bit order via endian branches but still depends on compiler behavior consistency.
- `unsigned int` width assumptions are implicit; non-32-bit environments could break mapping.
- `f32All` reinterpretation exists but can be misuse-prone; register data is fundamentally integer bitfields.
- If endianness macros are misconfigured, decoding becomes silently wrong or hard-fails at compile time.

### Study notes
- Treat this file as register schema, not algorithmic logic.
- Cross-check field semantics against GFX9 register documentation when tracing address-library behavior.
- When debugging tiling/address issues, inspect where `GB_ADDR_CONFIG_GFX9.u32All` is populated and how individual fields are consumed downstream.

