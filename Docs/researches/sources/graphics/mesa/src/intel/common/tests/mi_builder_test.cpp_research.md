# Research: sources/graphics/mesa/src/intel/common/tests/mi_builder_test.cpp

Source group: `group-021468-60ca690ad055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/common/tests/mi_builder_test.cpp`

### Purpose
Hardware-backed GoogleTest suite for Intel Mesa `mi_builder` command emission/execution.  
It validates that MI builder helpers generate correct GPU-side behavior for memory/register moves, arithmetic/logic, control flow, indirect memory ops, and relocation/immediate patching across i915 and xe kernel drivers.

### Important symbols and configuration
- Test fixture: `class mi_builder_test : public ::testing::Test`
  - Owns DRM fd, device info, batch/data BOs, mappings, i915/xe execution context objects, and `mi_builder b`.
- Address glue for genxml/mi builder:
  - `struct address { gem_handle, offset }`
  - `__gen_combine_address`, `__gen_get_batch_dwords`, `__gen_get_batch_address`, `__gen_get_write_fencing_status`
- Constants/macros:
  - `BATCH_BO_SIZE`, `DATA_BO_SIZE`, `INPUT_DATA_OFFSET`, `OUTPUT_DATA_OFFSET`
  - `RSVD_TEMP_REG` (arch-dependent register)
  - Feature gating: `#if GFX_VER...`, `#if GFX_VERx10...`
- Core lifecycle:
  - `SetUp()` discovers Intel render node, matches expected `GFX_VER`, creates/maps BOs, initializes `mi_builder` and MOCS.
  - `submit_batch()` finalizes batch, submits via i915 (`EXECBUFFER2`) or xe (`VM_BIND` + `EXEC` + syncobjs), waits completion.
  - `TearDown()` unmaps/closes/destroys all resources.
- Test groups:
  - Basic store/copy: `imm_mem`, `mem_mem`, `imm_reg`, `mem_reg`, `memset`, `memcpy`
  - MI_MATH/ALU: `inot`, `add_imm`, comparisons (`mi_ult/uge/ieq/ine`), `z/nz`, bit ops, shifts, mul/div helpers
  - Relocated immediates (`mi_store_relocated_imm`, gfx8+)
  - Predicate-conditional stores (`store_if`)
  - Indirect load/store offset (XeHP+, `GFX_VERx10 >= 125`)
  - Control flow (gfx9+): `goto`, `goto_if`, `mi_loop`, `break`, `continue`

### Dependencies
- External APIs/libraries:
  - DRM/libdrm (`xf86drm.h`, i915/xe UAPI headers, syncobj ioctls)
  - Mesa Intel common/device layers (`intel_gem`, `intel_kmd`, `intel_device_info`, engine query)
  - ISL (`isl_device_init`, `isl_mocs`)
  - `genxml/genX_pack.h` command pack macros
  - GoogleTest assertions and fixtures
- Strong dependence on runtime hardware + kernel driver capabilities, plus compile-time GPU generation targeting.

### Integration role
- Serves as a conformance/regression layer for `mi_builder` primitives against real kernel submission paths.
- Bridges command encoding (`genxml`) and builder DSL (`mi_builder.h`) with actual GPU execution.
- Verifies compatibility behavior split by generation and KMD backend (i915 vs xe), reducing risk of silent command encoding regressions.

### Risks and edge cases
- Environment fragility:
  - Requires Intel render node and matching `GFX_VER`; tests can fail/skip in mismatched CI/hardware setups.
- Dual-driver complexity:
  - i915 and xe submission paths diverge significantly; regressions can appear in only one backend.
- Addressing/relocation sensitivity:
  - gfx8+ softpin/pinned addresses vs pre-gfx8 reloc lists; subtle bugs possible in `__gen_combine_address`.
- Feature-gated coverage:
  - Large portions compile/run only on certain gens (`>=75`, `>=9`, `>=125`), leaving gaps on older/newer platforms.
- Potential code hygiene issue:
  - `drmFreeDevices(devices, max_devices)` appears called twice in `SetUp()`; worth auditing for double-free behavior expectations.

### Study notes
- Read this together with `mi_builder.h` to map each helper (`mi_iadd`, `mi_loop`, etc.) to emitted MI instruction sequences.
- Focus first on `SetUp()`, `submit_batch()`, and `__gen_combine_address`; they define the execution model all tests rely on.
- Use tests as executable spec for width/sign-extension semantics (`32->64`, shifts, comparisons) and predicate/control-flow semantics.
- When extending `mi_builder`, add tests in the same style: write inputs into `input`, emit MI ops, `submit_batch()`, assert in `output`.

