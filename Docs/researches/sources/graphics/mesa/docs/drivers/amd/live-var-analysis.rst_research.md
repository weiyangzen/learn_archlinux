# Research: sources/graphics/mesa/docs/drivers/amd/live-var-analysis.rst

Source group: `group-020588-ed1428c33d79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/docs/drivers/amd/function-calls.rst`

**Purpose**
- Explains how RADV/ACO implement shader function calls on AMD GPUs, including indirect/divergent calls, stack handling, and ABI/register assignment policy.

**Important symbols / configuration**
- NIR: `nir_call_instr`, `nir_function`, `load_return_param_amd`.
- ACO IR: `p_call` pseudo-instruction.
- RADV lowering pass: `radv_nir_lower_call_abi`.
- ABI model: `aco::ABI::RegisterBlock`, parameter attribute `ACO_NIR_PARAM_ATTRIB_DISCARDABLE`.
- Added implicit params:
  - RADV: uniform callee pointer + divergent function pointer.
  - ACO: uniform stack pointer.
- Stack call operands: caller stack pointer + caller stack size.

**Dependencies**
- Depends on NIR call representation semantics and AMD scratch-memory capabilities.
- Tied to RADV call ABI lowering and ACO backend codegen/register allocator behavior.
- Interacts with RT shader pipeline design (callable shaders) and generic compute use cases.

**Integration role**
- Defines the conceptual contract between frontend IR calls and backend machine-level call execution.
- Bridges divergent SIMT control flow with per-lane function pointers.
- Provides ABI tuning knobs for workload-specific tradeoffs (RT traversal vs any-hit/intersection vs general compute).

**Risks / caveats**
- Divergent-call handling is complex; masking/jump sequencing bugs can cause wrong-lane execution.
- Stack discipline errors (pointer/size adjustments) risk frame corruption, especially with recursion/spills.
- ABI block design directly affects spill pressure and performance; wrong preserved/clobbered mix can regress hot paths.
- Parameter reordering and stack fallback can introduce subtle calling-convention mismatches if not consistently applied.

**Study notes**
- Read this together with `radv_nir_lower_call_abi` and ACO call-lowering code to map each documented step to implementation.
- Focus on two mental models: (1) per-lane divergent dispatch, (2) preserved vs clobbered register economics.
- Track how return-parameter derefs become SSA via `load_return_param_amd`.

---

### `sources/graphics/mesa/docs/drivers/amd/hang-debugging.rst`

**Purpose**
- Operational guide for diagnosing RADV GPU hangs, mainly via `RADV_DEBUG=hang` reports plus optional manual UMR workflows.

**Important symbols / configuration**
- Core env/debug flags: `RADV_DEBUG=hang`, `RADV_DEBUG=hang,nocache`.
- Report location: `~/radv_dumps_<pid>_<time>`.
- Key report artifacts: `pipeline.log`, `trace.log`, `umr_waves.log`, `vm_fault.log`, `bo_history.log`, `bo_ranges.log`, etc.
- Helper script: `radv_check_va.py` (for VA/page-fault/use-after-free analysis).
- System setup: `chmod +s $(which umr)`, debugfs permissions, secure boot disabled.
- Alternative path: kernel cmdline `amdgpu.gpu_recovery=0`, manual `umr` ring/wave dump commands.
- Steam-specific runtime entrypoint tweak and launch options (`RADV_DEBUG=hang %command%`).

**Dependencies**
- External dependency on UMR and kernel debug interfaces.
- Depends on RADV instrumentation and shader cache behavior.
- Uses Vulkan app metadata (`VkApplicationInfo`) and extension logs (address binding report).

**Integration role**
- Serves as field-debugging SOP for developers investigating hangs in apps/games using RADV.
- Connects driver-level traces, wave state, memory history, and command streams into a single triage bundle.

**Risks / caveats**
- Security-sensitive setup (`setuid`, permissive debugfs perms, secure boot off) is high-risk outside controlled dev systems.
- `RADV_DEBUG=hang` changes behavior (enables sync-related debugging), so some timing/sync bugs may hide.
- Cached shaders can reduce report completeness unless `nocache` is enabled.
- Manual no-recovery flow may leave system unstable until reboot.

**Study notes**
- Start triage with `trace.log` marker (“last trace point reached by CP”), then correlate with `pipeline.log` + wave dumps.
- For VM faults, cross-check `vm_fault.log` against `bo_history.log`/`bo_ranges.log` and `radv_check_va.py`.
- Treat Steam workflow as environment plumbing, not core diagnosis logic.

---

### `sources/graphics/mesa/docs/drivers/amd/live-var-analysis.rst`

**Purpose**
- Formal description of ACO live-variable analysis flags and register-demand math used by instruction scheduling/register allocation.

**Important symbols / configuration**
- Operand flags: `isKill`, `isFirstKill`, `isLateKill`, `isClobbered`, `isCopyKill`, `isVectorAligned`.
- Tied operand/def relation: `get_tied_defs()`.
- Live sets/terms: `live_in`, `live_out`, `live_through`, `live_definitions`, `dead_definitions`, early/late kill/copy groups.
- Demand stages 0–4 and identity: `Instruction::register_demand = max(stage1, stage3)`.
- Helper APIs:
  - `get_live_changes()` = `live_out - live_in`.
  - `get_temp_registers()` = temporary demand overhead.
  - `get_temp_reg_changes()` = `stage3 - stage1`.

**Dependencies**
- Depends on precise instruction operand/definition metadata and tie constraints.
- Feeds/depends on register allocator expectations about kill timing, copies, and clobber semantics.
- Vector alignment semantics affect allocation constraints and temporary pressure.

**Integration role**
- Provides the quantitative model that lets ACO predict and minimize VGPR/SGPR pressure.
- Encodes correctness constraints for operand reuse/copying during instruction lowering and RA.

**Risks / caveats**
- Flag invariants are strict; violating compatibility rules (`isCopyKill` vs `isFirstKill`, `isLateKill` vs `isClobbered`) can break correctness.
- Mis-marked kill timing inflates register pressure or causes illegal register overlap.
- Vector/tied-operand edge cases can silently force copies and alter demand unexpectedly.

**Study notes**
- Treat stage equations as the canonical debugging tool for pressure spikes.
- When inspecting regressions, validate operand flags first, then compare `get_live_changes` vs `get_temp_registers`.
- Keep the equivalence identities handy; they allow local reasoning between adjacent instructions without recomputing full liveness.

