# Research: sources/graphics/mesa/src/amd/common/ac_surface_meta_address_test.c

Source group: `group-020700-9ada289fa4f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_surface.c`
**Purpose**
- Core AMD surface-layout engine for Mesa: computes tiling, mip layout, metadata (DCC/HTILE/CMASK/FMASH/HiZ), modifiers, and plane offsets/strides across GFX6–GFX12.
- Acts as the bridge between Mesa surface requests (`ac_surf_config`) and hardware-ready layout (`radeon_surf`) via addrlib.

**Important symbols/config**
- `struct ac_addrlib`: owns addrlib handle, mutex, and monotonic swizzle counters (`surf_index`, `fmask_surf_index`).
- Main entrypoints: `ac_compute_surface`, `ac_compute_surface_modifier`, metadata import/export (`ac_surface_apply_*`, `ac_surface_compute_*`), address/plane helpers.
- Generation split:
  - `gfx6_compute_surface` (legacy Addr* path),
  - `gfx9_compute_surface` / `gfx9_compute_miptree` (Addr2*),
  - `gfx12_compute_surface` / `gfx12_compute_miptree` (Addr3*).
- Modifier handling: `ac_is_modifier_supported`, `ac_get_supported_modifiers`, DCC/video capability checks.
- Constants/heuristics: `LINEAR_PITCH_ALIGNMENT=256`, many swizzle/DCC compatibility checks, over-allocation thresholds in GFX12 swizzle selection.

**Dependencies**
- Heavy dependency on addrlib APIs (`Addr*`, `Addr2*`, `Addr3*`), `radeon_info` hardware capabilities, DRM format modifiers, and Mesa util helpers/macros.
- Uses GPU-family-specific register decode macros (`G_0098F8_*`, etc.) and AMD format-modifier bitfields.

**Integration role**
- Central shared component for AMD graphics drivers (surface allocation, import/export interop, scanout/display constraints, video constraints).
- Produces metadata needed by kernel/BO metadata and by shader-side meta-address logic.

**Risks**
- Very high complexity and generation-specific branching; regressions likely when adding new ASIC rules.
- Many implicit invariants enforced by `assert` (may disappear in release), plus magic thresholds and compatibility workarounds.
- Metadata import/override paths are correctness-sensitive (`ac_surface_apply_umd_metadata`, `ac_surface_override_offset_stride`), especially with DCC and pitch overrides.
- Locking only around selected addrlib calls (notably some GFX9 paths), so thread-safety assumptions are subtle.

**Study notes**
- Read top-down from `ac_compute_surface`, then per-generation compute functions.
- Track DCC enable/disable decisions separately from tiling selection.
- For interop/debug, focus on: modifier support path, BO/UMD metadata encode/decode, and `ac_surface_print_info`.

---

## `sources/graphics/mesa/src/amd/common/ac_surface.h`
**Purpose**
- Public contract for AMD surface layout code: data structures, flags, and API declarations used by callers/tests.

**Important symbols/config**
- Core structs: `ac_surf_config`, `radeon_surf`, `gfx9_surf_layout`, `legacy_surf_layout`, `gfx9_meta_equation`.
- Flag model (`RADEON_SURF_*`) encodes usage/constraints (scanout, DCC, HTILE, PRT, video, host transfer, aliasing, etc.).
- API groups:
  - layout computation (`ac_compute_surface`),
  - metadata/mode translation,
  - modifier support/query,
  - plane offset/stride/size helpers,
  - address/nbc/copy helpers.

**Dependencies**
- Depends on AMD family enums/types and Mesa format enums; consumed by C and C++ callers (`extern "C"`).

**Integration role**
- Shared interface between common AMD surface logic and higher-level driver components (resource creation/import, display/video interop, copies).

**Risks**
- Dense bitfields and generation-overloaded unions make misuse easy.
- Some fields are “hints” vs guaranteed outputs; caller assumptions can break portability.
- API correctness depends on coherent flag combinations and accurate `ac_surf_config`.

**Study notes**
- Learn `RADEON_SURF_*` semantics first; most behavior in `.c` is flag-driven.
- Treat `radeon_surf` as a derived layout object with generation-specific valid subfields.

---

## `sources/graphics/mesa/src/amd/common/ac_surface_meta_address_test.c`
**Purpose**
- Validation test that shader-style DCC/HTILE/CMASK address computations match addrlib’s authoritative address functions.

**Important symbols/config**
- Reference implementations:
  - `gfx9_meta_addr_from_coord`,
  - `gfx10_meta_addr_from_coord` and specializations for DCC/HTILE/CMASK.
- Test runners:
  - `run_dcc_address_test`,
  - `run_htile_address_test`,
  - `run_cmask_address_test`.
- Uses fake device table (`ac_surface_fake_devices`) and generated `radeon_info`.

**Dependencies**
- Uses `ac_surface.h`, addrlib addr-from-coord/compute info APIs, util atomics/math, and OpenMP (optional) for parallel sweeps.

**Integration role**
- Regression guard for metadata equation packing/use shared with shader paths (`ac_nir_*_addr_from_coord` referenced in comments).

**Risks**
- Coverage is intentionally reduced unless `--full`; CI mode may miss edge cases.
- Scope excludes some generations/features (e.g., no GFX12 DCC/HTILE validation here; CMASK absent on GFX11+).
- Assertion-heavy tests abort on unexpected addrlib behavior.

**Study notes**
- Compare per-generation equation packing assumptions with `ac_copy_*_equation` in `ac_surface.c`.
- Run both default and `--full` when changing DCC/HTILE/CMASK layout logic.

