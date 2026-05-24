# Research: sources/graphics/mesa/src/compiler/spirv/tests/control_flow_tests.cpp

Source group: `group-020886-edc16effed41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/spirv/tests/avail_vis.cpp`

- **Purpose:** Verifies SPIR-V Vulkan memory-model availability/visibility operands (`MakePointerVisible`, `MakePointerAvailable`) are lowered into NIR `nir_intrinsic_barrier` with correct semantics/scope.
- **Important symbols/config:** `AvailabilityVisibility` fixture; `get_nir(...)`; `find_intrinsic(nir_intrinsic_barrier, idx)`; checks on `nir_intrinsic_memory_semantics`, `nir_intrinsic_memory_modes`, `nir_intrinsic_memory_scope`, `nir_intrinsic_execution_scope`.
- **Dependencies:** `helpers.h` test harness; NIR enums (`NIR_MEMORY_MAKE_VISIBLE`, `NIR_MEMORY_MAKE_AVAILABLE`, `SCOPE_DEVICE`, `SCOPE_WORKGROUP`, `nir_var_mem_ssbo`); GoogleTest.
- **Integration role:** Regression coverage for SPIR-V-to-NIR memory barrier translation across `OpLoad`, `OpStore`, and `OpCopyMemory` forms (combined/separate memory operands).
- **Risks:** One assertion appears inconsistent in `opcopymemory_visavail_both_combined`: final check uses `nir_intrinsic_execution_scope(first)` while validating `second`; likely copy/paste error reducing test precision.
- **Study notes:** Combined/separate `OpCopyMemory` operands should yield two barrier intrinsics ordered as visible then available; scope mapping differs (workgroup vs device) based on operand-provided scope IDs.

## `sources/graphics/mesa/src/compiler/spirv/tests/cmat.cpp`

- **Purpose:** Tests cooperative matrix support, specifically function-scope variable initializer handling and text printing of resulting NIR.
- **Important symbols/config:** `CooperativeMatrix` fixture sets `spirv_caps.CooperativeMatrixKHR = true`; `to_string(nir_shader*)` via `u_memstream`; test asserts printed initializer string contains cooperative-matrix literal.
- **Dependencies:** `helpers.h`; `util/memstream.h`; `nir_print_shader`; GoogleTest.
- **Integration role:** Validates both lowering and debug/inspection path (NIR pretty-printer) for `OpTypeCooperativeMatrixKHR` and `OpConstantComposite` initializer materialization.
- **Risks:** Assertion depends on exact text formatting (`strstr` on fixed string), so printer formatting changes may break test without semantic regression.
- **Study notes:** Good reference for enabling new SPIR-V capabilities in fixture setup and for verifying generated IR through textual serialization.

## `sources/graphics/mesa/src/compiler/spirv/tests/control_flow_tests.cpp`

- **Purpose:** Exercises structurally tricky control-flow patterns to ensure SPIR-V importer produces valid NIR (shader creation succeeds).
- **Important symbols/config:** `ControlFlow` fixture; tests `Basic`, `BreakIfConditionWithLoop`, `EarlyMerge`, `SingleBlockLoop`; stage override in `get_nir(..., MESA_SHADER_FRAGMENT/COMPUTE)`.
- **Dependencies:** `helpers.h`; GoogleTest; embedded SPIR-V binaries assembled with varied target envs (`spv1.0`, `spv1.3`, `spv1.5`, Simple/GLSL450 memory models).
- **Integration role:** Regression suite for loop/selection merge edge cases from Khronos issues; guards parser/CFG construction against malformed lowering around merge/continue blocks.
- **Risks:** Most tests only `ASSERT_TRUE(shader)` and do not inspect specific CFG/intrinsics, so subtle semantic mis-lowerings may pass.
- **Study notes:** Useful corpus for stress-testing structured control flow legality and importer robustness, especially early merge and single-block loop forms.

## `sources/graphics/mesa/src/compiler/spirv/tests/helpers.h`

- **Purpose:** Shared test harness for SPIR-V-to-NIR unit tests.
- **Important symbols/config:** `spirv_test` fixture; constructor initializes GLSL type singleton and default SPIR-V capabilities/options; `get_nir`; `find_intrinsic`; `find_tex_instr`; `break_on_failure` wired to `skip_os_break_in_debug_build`.
- **Dependencies:** `nir_spirv.h`, `spirv_info.h`, `nir.h`, GoogleTest.
- **Integration role:** Centralizes consistent translator configuration (Vulkan env, address formats, baseline caps) and IR scanning utilities across tests.
- **Risks:** Default-enabled capabilities (`Shader`, `VulkanMemoryModel`, `VulkanMemoryModelDeviceScope`) may mask tests that should explicitly fail without caps; linear search helpers assume single entrypoint and simple indexing.
- **Study notes:** Key file for understanding what environment every test implicitly runs under and where per-test option toggles should be applied.

## `sources/graphics/mesa/src/compiler/spirv/tests/non_semantic.cpp`

- **Purpose:** Verifies lowering of non-semantic SPIR-V debug extensions into dedicated NIR intrinsics.
- **Important symbols/config:** `spirv_options.emit_debug_break = true` for `NonSemantic.DebugBreak`; `spirv_options.printf = true` for `NonSemantic.DebugPrintf`; checks `nir_intrinsic_debug_break` and `nir_intrinsic_printf`.
- **Dependencies:** `helpers.h`; SPV_KHR_non_semantic_info extension imports; GoogleTest.
- **Integration role:** Ensures optional debug instrumentation paths in importer are opt-in and emit expected IR shapes (including deref source for printf format/data).
- **Risks:** Behavior strongly option-gated; if defaults/options change, tests may silently miss coverage unless flags are maintained.
- **Study notes:** Demonstrates importer feature toggles that convert `OpExtInst` calls from non-semantic sets into actionable NIR intrinsics.

## `sources/graphics/mesa/src/compiler/spirv/tests/spirv-to-c-array.py`

- **Purpose:** Utility script to turn SPIR-V assembly source into C `uint32_t words[]` test blobs with embedded commented source.
- **Important symbols/config:** Calls `spirv-as`; validates output size/alignment; round-trip checks with `spirv-dis --raw-id` then reassemble; emits `Extra arguments` comment and formatted array.
- **Dependencies:** External tools `spirv-as`, `spirv-dis`; Python stdlib (`argparse`, `subprocess`, `tempfile`, `filecmp`, `struct`, `os`, `sys`).
- **Integration role:** Authoring aid for maintaining deterministic binary fixtures in unit tests and documenting assembly provenance inline.
- **Risks:** Hard dependency on SPIRV-Tools binaries in PATH; no `try/finally` cleanup on early failures can leave temp files.
- **Study notes:** Round-trip equality check is the key integrity guard preventing accidental assembler/disassembler drift in committed blobs.

## `sources/graphics/mesa/src/compiler/spirv/tests/volatile.cpp`

- **Purpose:** Validates translation of SPIR-V volatility flags to NIR access qualifiers across memory/image/atomic operations.
- **Important symbols/config:** `Volatile` fixture; checks `ACCESS_VOLATILE` on `load_deref`, `store_deref`, `image_deref_load`, `image_deref_store`; cases for `OpCopyMemory` target/source/both and `VolatileTexel`.
- **Dependencies:** `helpers.h`; Vulkan memory-model capabilities for image/atomic cases; GoogleTest.
- **Integration role:** Regression coverage for access-flag propagation logic, including nuanced operand placement (target vs source in `OpCopyMemory`).
- **Risks:** Focuses on presence/absence of volatile bit, not full memory semantics/scope interplay for atomics; could miss combined-flag regressions.
- **Study notes:** Strong reference for SPIR-V operand-to-NIR access mapping edge cases, especially asymmetric source/target volatility in copy operations.

## `sources/graphics/mesa/src/compiler/spirv/tests/workarounds.cpp`

- **Purpose:** Tests opt-in importer workarounds that alter generated NIR for compatibility/driver behavior.
- **Important symbols/config:** `spirv_options.workarounds.force_ssbo_non_uniform`; `force_tex_non_uniform`; `lower_terminate_to_discard`; plus `nir_options.discard_is_demote = true` to observe demote path.
- **Dependencies:** `helpers.h`; NIR access flags and tex metadata (`ACCESS_NON_UNIFORM`, `texture_non_uniform`); terminator intrinsics (`nir_intrinsic_demote`); GoogleTest.
- **Integration role:** Guards Mesa-specific workaround switches that intentionally diverge from straightforward lowering.
- **Risks:** Workaround tests assert transformed behavior only when flags enabled; there is no paired “disabled” assertion here to catch accidental always-on behavior.
- **Study notes:** Useful map of policy knobs in `spirv_to_nir_options.workarounds` and how they surface in final IR.

