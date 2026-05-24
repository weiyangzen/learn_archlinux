# Research: sources/graphics/mesa/src/intel/dev/mesa_defs.json

Source group: `group-021520-78568261f197`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/dev/mesa_defs.json`

- **Purpose**: Data-driven platform/ID mapping used by Intel device generation scripts, especially `gen_wa_helpers.py` (wired in `meson.build`) to generate workaround code (`intel_wa.h/.c`).
- **Important symbols/configuration**:
  - Top-level keys are numeric IDs (stringified in JSON) that group one or more `mesa_platforms`.
  - Each platform entry uses:
    - `ids`: list of numeric device identifiers associated with that platform for this group.
    - `steppings`: stepping filter (`all`, or bounded ranges like `a0..b0`, `a0..a1`, `a0..c0`).
  - Platform families span legacy and newer gens (`ICL/EHL/TGL/RKL/ADL/RPL/DG1`, plus `DG2_*`, `ATSM_*`, `MTL_*`, `ARL_*`, `LNL`, `BMG`, `PTL`, `NVL_U`, `WCL`).
- **Dependencies**:
  - Consumed by Python generator(s), not compiled directly.
  - Schema is implicitly defined by generator expectations (platform key names, `ids`, stepping syntax).
- **Integration role**:
  - Central lookup table that decouples hardware/platform evolution from handwritten C logic.
  - Enables regeneration of Intel workaround/device mapping code without touching C sources.
- **Risks**:
  - Very high maintenance surface: large manual table is prone to copy/paste and mis-association errors.
  - Cross-platform duplication of IDs appears in many groups; correctness depends on deterministic generator conflict handling.
  - No obvious inline validation metadata; malformed stepping ranges or wrong platform tags could silently generate incorrect WA coverage.
- **Study notes**:
  - Next useful read is `gen_wa_helpers.py` to confirm precedence/merge rules when IDs appear across multiple groups/platforms.
  - Validate whether top-level numeric keys represent canonical PCI IDs, internal IDs, or WA-rule group IDs before editing.

## `sources/graphics/mesa/src/intel/dev/meson.build`

- **Purpose**: Build orchestration for Intel “dev” static library and related generated sources/tests in Mesa.
- **Important symbols/configuration**:
  - `files_libintel_dev`: base source list for device info/debug/hwconfig/KMD across `i915`, `xe`, and common code.
  - `with_intel_virtio` gate:
    - Adds virtio-specific sources.
    - Extends includes with `inc_virtio_gpu`, `inc_virtio_vdrm`.
    - Links `libvdrm`.
  - Codegen targets:
    - `intel_dev_wa_src`: `gen_wa_helpers.py` + `mesa_defs.json` → `intel_wa.h`, `intel_wa.c`.
    - `intel_dev_info_gen_src`: `intel_device_info_gen_h.py` (+ `intel_device_info.py`) → generated header.
    - `intel_dev_serialize_src`: serializer generator exists but is not wired into `libintel_dev` in this file.
  - `declare_dependency` guards ensure generated headers exist before compile (`idep_intel_dev_wa`, `idep_intel_dev_info_gen`).
  - `libintel_dev`: static library with hidden symbol visibility and explicit deps (`dep_libdrm`, `idep_mesautil`, generated deps).
- **Dependencies**:
  - Build-time: Python (`prog_python`) for generators.
  - Link-time: `libdrm`, optional `libvdrm`, Mesa util dependency chain.
- **Integration role**:
  - Produces `libintel_dev` and `idep_intel_dev` used by other Mesa Intel components.
  - Enforces generation-before-compilation ordering for WA/device-info artifacts.
  - Registers Intel-specific tests including environment-driven platform override tests via DRM shim.
- **Risks**:
  - `intel_dev_serialize_src` appears generated but unused here; potential dead generation step or missing integration.
  - Generated code correctness is tightly coupled to script + JSON schema; breakage can be non-obvious until runtime tests.
  - Test matrix is partly gated (`with_tests`, tool availability), so CI configs lacking `drm-shim/intel` may miss regressions.
- **Study notes**:
  - Trace where `intel_device_info_serialize_gen.c` is consumed elsewhere to confirm intentionality.
  - Inspect `intel_device_info_override_test.c` with the platform/gen table here to verify coverage and expected overrides.

