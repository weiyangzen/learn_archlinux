# Research: sources/graphics/mesa/src/amd/addrlib/src/chip/gfx11/gfx11_gb_reg.h

Source group: `group-020679-d6397996ba8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/chip/gfx11/gfx11_gb_reg.h`

### Purpose
Defines a GFX11 register-layout union (`GB_ADDR_CONFIG_GFX11`) for interpreting a 32-bit GPU address-configuration register via named bitfields. This is low-level hardware-interface glue for AMD addrlib.

### Important symbols / configuration
- Include guard: `__GFX11_GB_REG_H__`
- Endianness contract:
  - Requires exactly one of `LITTLEENDIAN_CPU` or `BIGENDIAN_CPU`
  - Hard error otherwise: `#error "BIGENDIAN_CPU or LITTLEENDIAN_CPU must be defined"`
- Union: `GB_ADDR_CONFIG_GFX11`
  - Bitfield view (`bitfields`, alias `bits`) with key fields:
    - `NUM_PIPES` (3 bits)
    - `PIPE_INTERLEAVE_SIZE` (3 bits)
    - `MAX_COMPRESSED_FRAGS` (2 bits)
    - `NUM_PKRS` (3 bits)
    - `NUM_SHADER_ENGINES` (2 bits)
    - `NUM_RB_PER_SE` (2 bits)
    - Remaining bits reserved/unnamed padding
  - Raw reinterpretation members:
    - `u32All`, `i32All`, `f32All`

### Dependencies
- No local includes in this file.
- Depends on compiler support for C/C++ bitfields and union layout behavior.
- Depends on external build/system headers defining CPU endianness macros.

### Integration role
Serves as a hardware register schema used by addrlib/chip-specific code to decode/encode GB address config values for GFX11. It is likely consumed where address tiling/interleaving parameters must match GPU register programming.

### Risks / caveats
- Bitfield layout is implementation-sensitive; correctness relies on compiler/ABI assumptions matching AMD register spec.
- Endianness macro misconfiguration will silently produce wrong field interpretation (or fail build if neither macro defined).
- `f32All` reinterpretation is unusual for register work and can invite misuse unless tightly controlled.

### Study notes
- Treat this as generated/spec-aligned register mapping, not general-purpose logic.
- Cross-check field widths/order against the GFX11 register spec when debugging address/tiling mismatches.
- Track where `GB_ADDR_CONFIG_GFX11` is read/written to understand how these fields influence runtime surface layout decisions.

