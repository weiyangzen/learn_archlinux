# Research: sources/graphics/mesa/src/amd/addrlib/src/chip/gfx12/gfx12_gb_reg.h

Source group: `group-020680-c400a9b03671`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/chip/gfx12/gfx12_gb_reg.h`

### Purpose
Defines a GFX12 register layout wrapper for `GB_ADDR_CONFIG` as a C `union`, giving both raw 32-bit access and named bitfield access for hardware configuration decoding/encoding.

### Important symbols / configuration
- Include guard: `__GFX12_GB_REG_H__`.
- Endianness gate:
  - Requires exactly one of `LITTLEENDIAN_CPU` or `BIGENDIAN_CPU`.
  - Emits compile-time error otherwise.
- `union GB_ADDR_CONFIG_GFX12`:
  - Structured bitfields (aliased as `bitfields` and `bits`):
    - `NUM_PIPES : 3`
    - `PIPE_INTERLEAVE_SIZE : 3`
    - `MAX_COMPRESSED_FRAGS : 2`
    - `NUM_PKRS : 3`
    - `NUM_SHADER_ENGINES : 4`
    - `NUM_RB_PER_SE : 2`
    - plus reserved unnamed padding fields.
  - Alternate views:
    - `unsigned int u32All`
    - `int i32All`
    - `float f32All`

### Dependencies
- Preprocessor environment must provide CPU endianness macro.
- Assumes 32-bit `unsigned int` and compiler-specific bitfield packing behavior consistent with register spec expectations.

### Integration role
Part of AMD addrlib GFX12 chip-specific register definitions, likely consumed by address/compression/surface-layout logic that reads GPU config registers and derives tiling/addressing behavior.

### Risks
- Bitfield layout is implementation-defined in C; portability depends on compiler/ABI assumptions.
- Wrong or missing endianness macro breaks layout correctness (or build).
- `float`/`int` alias views can encourage unsafe reinterpretation if misused.
- Reserved bits are unnamed; accidental assumptions about them in external code can cause forward-compat issues.

### Study notes
- Treat this header as a low-level register ABI contract, not general-purpose data modeling.
- Verify callers primarily use `u32All` + explicit masks when portability is critical.
- Compare this register definition with adjacent GFX generations to understand hardware evolution (`NUM_PKRS`, `NUM_RB_PER_SE`, etc.).

