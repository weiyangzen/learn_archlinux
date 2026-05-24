# Research: sources/graphics/mesa/src/nouveau/compiler/nak/hw_runner.rs

Source group: `group-021657-1d0aa8146296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/from_nir.rs`

- **Purpose:** Core NIR-to-NAK lowering pass. It translates `nir_shader` functions, CFG, ALU/texture/intrinsic ops, and shader metadata into internal `Shader`/`Function`/`BasicBlock` IR used by later NAK backend stages.
- **Important symbols/configuration:**  
  - `init_info_from_nir`: maps NIR stage/io/tess/FS metadata into `ShaderInfo` and stage-specific SPH-relevant flags.  
  - `ShaderFloatControls::{default, from_nir}` and `f_rnd_mode_from_nir`: maps Vulkan/NIR float controls into backend FTZ/rounding behavior.  
  - `ShaderFromNir` state: SSA map, phi allocation, CFG builder, CRS sync stack (`Sync/Brk/Cont`), FS output register staging, debug printer.  
  - `parse_alu`, `parse_tex`, `parse_intrinsic`: very large opcode mapping tables from NIR ops/intrinsics to backend ops (`Op*`), with SM-version conditionals (pre-Volta/Volta+/Blackwell/Hopper behaviors).  
  - Control-flow lowering: `parse_block/if/loop/cf_list`, plus `emit_jump/emit_pred_jump` for branch/sync emission.
- **Dependencies:** Tight coupling to `crate::builder`, `crate::ir`, `compiler::nir` bindings/types, `nak_bindings` flag enums, and GPU model info (`ShaderModelInfo`). Uses unsafe bindgen unions/transmutes for NIR/backend flag decoding.
- **Integration role:** Front-door conversion for shader compilation (`nak_shader_from_nir`). Its output feeds SSA repair and downstream optimization/legalization/register assignment/encoding.
- **Risks:**  
  - Heavy `panic!/assert!` surface for unsupported ops/stages/bit-sizes/flags; malformed or newly introduced NIR can hard-fail compilation.  
  - Architecture-specific branching is dense; subtle SM-threshold mistakes can produce silent miscompiles.  
  - Unsafe flag transmute/union access relies on ABI correctness.  
  - Memory/barrier semantics mapping is hand-coded and easy to regress in synchronization-sensitive shaders.
- **Study notes:** Start with `parse_shader -> parse_function_impl -> parse_block`, then inspect one ALU op family, one texture op family, and one memory intrinsic family end-to-end. Track how IO side effects update `ShaderInfo::io` while lowering instructions.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/hw_runner.rs`

- **Purpose:** Minimal hardware execution harness for NAK compute shaders on Nouveau/DRM. Handles device discovery, context creation, BO allocation/mapping, QMD setup, pushbuf emission, submission, and synchronization.
- **Important symbols/configuration:**  
  - `Device`: wraps `nouveau_ws_device`, tracks virtual address allocator (`next_addr`).  
  - `Context::exec`: submits `drm_nouveau_exec`, signals/waits timeline syncobj, then re-queries exec for errors.  
  - `BO`: mapped GPU buffer + VMA bind/unbind lifecycle.  
  - `QMDHeap`: reusable QMD allocator backed by BO slabs (`BO_SIZE = 64KiB`, alignment via `NAK_QMD_ALIGN_B`).  
  - `Runner::run_raw`: lays out push/shader/cb0/data in one BO, fills `CB0`, emits class-specific methods (`cla0c0/clb1c0/clc3c0/clc6c0`), dispatches PCAS, copies results back.
- **Dependencies:** `nak_bindings`, Nouveau ws + DRM ioctls/syncobj APIs, `nv_push_rs`, NVIDIA class method headers.
- **Integration role:** Runtime backend for hardware tests and validation; executes binaries produced by NAK compiler path.
- **Risks:**  
  - Unsafe pointer arithmetic/copies and manual struct writes are correctness-critical.  
  - Address allocator is monotonic and simplistic; long-lived heavy runs could exhaust virtual space assumptions.  
  - Architecture conditionals for compute class methods are fragile across new GPU generations.  
  - Error strings include `"Unknown device {dev_id}"` literal (not formatted), reducing diagnostics quality.
- **Study notes:** Verify submission sequence correctness per architecture (`SetObject`, program region, memory windows, cache invalidate, PCAS send). Trace synchronization behavior around timeline increments and post-submit error check.

## FILE: `sources/graphics/mesa/src/nouveau/compiler/nak/hw_tests.rs`

- **Purpose:** Hardware-backed correctness tests for NAK IR ops/folding and selected engine behaviors, using generated test shaders plus `Runner`.
- **Important symbols/configuration:**  
  - `RunSingleton`: one-time device/SM setup via `NAK_TEST_DEVICE`.  
  - `TestShaderBuilder`: constructs small compute shaders with a fixed prologue (`lane`, `cta`, `invoc_id`, `CB0` addressing, OOB exit), helper load/store APIs, and compile pipeline (`opt_copy_prop`, `opt_dce`, `legalize`, reg assignment, encoding).  
  - `test_foldable_op_with`: randomized oracle framework comparing GPU execution outputs with CPU `Foldable::fold` model.  
  - Broad opcode coverage (`iadd*`, `lop*`, shifts, `prmt`, comparisons, `mufu`, matrix/shared ops, atomics-related ops, etc.) with SM gating.
- **Dependencies:** `crate::ir` op model/folding, `hw_runner`, `acorn` RNG, compiler cfg builder, debug flags.
- **Integration role:** Regression net between IR semantics and real hardware execution; validates both instruction modeling and codegen/runtime plumbing.
- **Risks:**  
  - Hardware-dependent/flaky potential (timing, architecture quirks, strict assumptions).  
  - Large randomized loops can make CI/runtime expensive.  
  - Floating comparisons rely on fixed epsilon and special NaN handling; edge behaviors may still diverge by arch.  
  - In `test_render_enable`, generated `data_eq` is not passed to `check` (likely typo), reducing intended equality-case coverage.
- **Study notes:** Prioritize understanding `TestShaderBuilder` prologue and `test_foldable_op_with` data layout/oracle loop, since most tests are thin wrappers around this machinery.

