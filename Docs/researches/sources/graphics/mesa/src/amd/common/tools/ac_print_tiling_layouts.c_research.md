# Research: sources/graphics/mesa/src/amd/common/tools/ac_print_tiling_layouts.c

Source group: `group-020710-3ba9ca59ba3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/tools/ac_print_tiling_layouts.c`

**Purpose**
- Standalone AMD tooling utility that prints per-GPU 2D tiling address layouts (bit-level mapping from `x/y` coordinate bits to memory address bits) across bpp and swizzle/tile modes.
- Uses AMD Addrlib as the source of truth, then derives/prints a human-readable XOR expression per address bit.

**Important symbols and configuration**
- `addr_check(call)`: hard-fail wrapper for Addrlib API return codes.
- `get_register_value(...)`: reads device register snapshots from `amdgpu_device.mmr_regs`; aborts on missing register (`UNREACHABLE`).
- `addrlib_create(...)`: constructs `ADDR_CREATE_INPUT` with per-generation register/config data (`GB_ADDR_CONFIG`, `GB_TILE_MODE*`, `GB_MACROTILE_MODE*`, `mc_arb_ramcfg`).
- `get_tile_size(...)`: generation-specific tile/block extent query via:
  - `Addr3ComputeSurfaceInfo` (gfx12+),
  - `Addr2ComputeSurfaceInfo` (gfx9-11),
  - `AddrComputeSurfaceInfo` (legacy gfx<9; also captures `tileIndex`).
- `addr_from_coord(...)`: generation-specific coord→address query APIs.
- `print_tiling_layouts(...)`: mode tables per generation (`gfx6/7 array modes`, `gfx9/10/11/12 swizzle lists`), invalid-combo filtering, output formatting.
- `DISPLAYABLE` flag: piggyback bit for legacy mode encoding in this tool.

**Dependencies**
- Mesa utils: `util/macros.h`, `util/u_math.h` (`ARRAY_SIZE`, `BITFIELD_BIT`, `util_logbase2`).
- AMD metadata headers: `amdgpu_devices.h`, `amdgfxregs.h`.
- External Addrlib interface: `addrlib/inc/addrinterface.h`.
- C runtime: `malloc/free/assert/printf`.

**Integration role**
- Developer/research tool under `amd/common/tools`, not a runtime rendering path.
- Consumes static device definitions (`amdgpu_devices`) and emits normalized layout data useful for validation, documentation, or cross-checking hardware/addressing assumptions.

**Risks / maintenance concerns**
- Strong version branching (`gfx<9`, `9-11`, `12+`) can drift as Addrlib/hardware evolve.
- Hard aborts (`UNREACHABLE`, `exit(1)`) make it brittle to incomplete register/device tables.
- Mode allowlists are hand-maintained; omissions can silently hide valid layouts.
- Uses fixed `4096x4096` probe surface; generally fine for tile geometry extraction but is an implicit assumption.

**Study notes**
- Output line schema: device, bytes-per-element, swizzle/mode, tile size, then per-address-bit XOR terms like `Xn^Ym`/`0`.
- Core method: flip one coordinate bit at a time, query resulting address, and record which address bits toggle. This reveals the tile addressing function structurally.

