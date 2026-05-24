# Research: sources/graphics/mesa/src/amd/lanczoslib/lanczos_adaptor.cpp

Source group: `group-020736-ae85f49ca3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/lanczoslib/lanczos_adaptor.cpp`

**Purpose**
- Provides a small adapter entrypoint `generate_lanczos_coeff(...)` that bridges external callers to `LanczosFilterGenerator` APIs.
- Wraps floating-point Lanczos coefficient generation plus conversion to hardware-friendly `uint16_t` output.

**Important symbols / configuration**
- `MaxHwNumTabs = 8`, `HwNumPhases = 64`, `HwNumTabsChroma = 2` (only first two are used here).
- `generate_lanczos_coeff(float scaling_ratio, uint32_t hw_tap, uint32_t hw_phases, uint16_t *coeff)`.
- Local temp buffer: `float filterCoeffs[MaxHwNumTabs * HwNumPhases]`.

**Dependencies**
- Local headers: `lanczos_adaptor.h`, `lanczosFilterGenerator.h`.
- Static methods:
  - `LanczosFilterGenerator::GenerateLanczosCoeff(...)`
  - `LanczosFilterGenerator::ConvertScalingCoeffsToUint(...)`

**Integration role**
- Acts as a C-callable façade (declared in header with `extern "C"` guard) over C++ implementation details.
- Likely used by AMD/Mesa pipeline code that needs generated scaler filter coefficients without linking directly against C++ class surface.

**Risks / constraints**
- No input validation in adapter (`coeff` null, `hw_tap/hw_phases` bounds).
- Fixed-size local array depends on caller values staying within `MaxHwNumTabs`/`HwNumPhases`; mismatch could cause overflow in callee usage assumptions.
- `HwNumTabsChroma` is defined but unused in this unit (potential stale constant).

**Study notes**
- Inspect `lanczosFilterGenerator.cpp` next to confirm expected bounds/ranges and normalization/quantization behavior.
- Verify all call sites pass safe `hw_tap`, `hw_phases`, and preallocated `coeff` size.

---

## FILE: `sources/graphics/mesa/src/amd/lanczoslib/lanczos_adaptor.h`

**Purpose**
- Declares the public adapter function for Lanczos coefficient generation.

**Important symbols / configuration**
- `generate_lanczos_coeff(...)` signature exposes:
  - `scaling_ratio` (float)
  - hardware shape controls: `hw_tap`, `hw_phases`
  - output buffer: `uint16_t *coeff`
- `extern "C"` around declaration under `__cplusplus` for ABI/linkage compatibility.
- Includes only `stdbool.h` and `stdint.h` for C-friendly types.

**Dependencies**
- No direct type dependencies on C++ classes; intentionally minimal API surface.

**Integration role**
- Serves as boundary header for mixed C/C++ consumers inside Mesa/AMD code.
- Keeps caller insulated from internal class names and C++ method signatures.

**Risks / constraints**
- Raw pointer API has no explicit length/ownership contract in declaration.
- Header does not document valid ranges for `hw_tap`/`hw_phases` or required `coeff` capacity.

**Study notes**
- Add/locate API contract docs in nearby code or call sites to avoid misuse.
- Confirm whether this header is consumed outside this static library subtree.

---

## FILE: `sources/graphics/mesa/src/amd/lanczoslib/meson.build`

**Purpose**
- Defines build rules for AMD Lanczos static library compilation in Mesa.

**Important symbols / configuration**
- `c_args_lanczos`: warning/diagnostic flags, with several warnings enabled and selected warnings treated as errors (`-Werror=comment`, `missing-braces`, `override-init`, `enum-conversion`, `enum-compare`).
- `lanczos_files`: includes adapter + filter generator `.h/.cpp`.
- `inc_amd_lanczos = include_directories('lanczosFilter/src')`.
- `liblanczos = static_library('liblanczos.a', ..., install: false, ...)`.
- Optional compile define placeholder for `-DGM_SIM` is commented out.

**Dependencies**
- Relies on Meson compiler object `cc` and support for listed warning flags.
- Pulls implementation from `lanczosFilter/src/*`.

**Integration role**
- Produces internal static archive `liblanczos.a` for linkage by other Mesa AMD components.
- Build file centralizes compile hygiene for this submodule.

**Risks / constraints**
- Strict warning-as-error subset may break builds with compiler/version behavior changes.
- Filename passed to `static_library` includes `.a`; Meson usually names by logical target, so this may be intentional but non-idiomatic and worth confirming in generated artifacts.
- `install: false` means library is internal-only; external packaging must link via parent targets.

**Study notes**
- Check parent Meson files for how `liblanczos` target is consumed.
- Validate whether C++ source in this target inherits proper C++ compiler flags from surrounding Mesa build context.

