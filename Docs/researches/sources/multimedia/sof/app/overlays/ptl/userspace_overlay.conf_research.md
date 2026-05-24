# Research: sources/multimedia/sof/app/overlays/ptl/userspace_overlay.conf

Source group: `group-025685-9602b1f1bace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/app/overlays/ptl/ctc_overlay.conf`

**Purpose**
- Enables a CTC-specific audio processing path in the PTL overlay build.

**Important symbols/config**
- `CONFIG_COMP_MODULE_ADAPTER=y`: turns on module-adapter component support.
- `CONFIG_COMP_GOOGLE_CTC_AUDIO_PROCESSING=y`: enables Google CTC audio processing component.

**Dependencies**
- CTC processing depends on module-adapter being enabled.
- Implies corresponding component code must be present in the SOF build tree.

**Integration role**
- Minimal feature overlay: adds only what is needed for CTC processing without extra runtime tuning knobs.

**Risks**
- If the CTC component is unavailable/misconfigured, build or runtime pipeline composition can fail.
- No explicit memory/stack/log tuning here; relies on defaults, which may be insufficient for some workloads.

**Study notes**
- Compare against other PTL overlays to see if CTC needs similar stack/heap/log adjustments as DAX/DTS.
- Trace where `CONFIG_COMP_GOOGLE_CTC_AUDIO_PROCESSING` is consumed in Kconfig/component registration.

---

## `sources/multimedia/sof/app/overlays/ptl/dax_overlay.conf`

**Purpose**
- Enables Dolby DAX processing and adds runtime sizing/timing settings likely needed by that path.

**Important symbols/config**
- Feature enablement:
  - `CONFIG_COMP_MODULE_ADAPTER=y`
  - `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING=y`
  - `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING_MOCK=n` (forces non-mock path)
- Runtime behavior:
  - `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL=n`
  - `CONFIG_SOF_STACK_SIZE=8192`
  - `CONFIG_IDC_TIMEOUT_US=50000`
- Extension/log memory:
  - `CONFIG_LLEXT_HEAP_SIZE=32`
  - `CONFIG_LOG_BUFFER_SIZE=8192`
  - `CONFIG_MTRACE_LOG_CACHE_BUF_SIZE=12288`

**Dependencies**
- DAX processing depends on module-adapter and Dolby component availability.
- LLEXT heap/log settings indicate dependency on extension/logging subsystems.

**Integration role**
- Full-feature overlay for a production DAX path: enables component plus compensating system settings (stack, timeout, buffers).

**Risks**
- Disabling dynamic clock control may increase power use.
- Fixed buffer sizes and stack may still under/over-provision depending on topology and debug level.
- Non-mock-only setting can complicate test environments lacking real DAX backend support.

**Study notes**
- Validate whether `LLEXT_HEAP_SIZE=32` is unit-consistent with DTS overlay (`64`).
- Check runtime telemetry for stack high-water marks and IDC timeout occurrences.

---

## `sources/multimedia/sof/app/overlays/ptl/dts_overlay.conf`

**Purpose**
- Enables DTS codec path with module adapter and IIR component support.

**Important symbols/config**
- `CONFIG_COMP_IIR=m`: IIR component built as module.
- `CONFIG_COMP_MODULE_ADAPTER=y`
- `CONFIG_DTS_CODEC=y`
- `CONFIG_LLEXT_HEAP_SIZE=64`
- `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL=n`
- `CONFIG_SOF_STACK_SIZE=8192`

**Dependencies**
- DTS codec path depends on module adapter and codec support.
- `COMP_IIR=m` and LLEXT heap sizing suggest runtime module loading/extension memory reliance.

**Integration role**
- DTS-focused overlay with explicit extension heap and stack adjustments for codec pipeline needs.

**Risks**
- Module-based IIR (`m`) introduces load/order and memory-allocation failure modes not present in fully built-in components.
- Dynamic clock control disabled: potential power/perf tradeoff.
- Heap size may be tight if additional modules are introduced.

**Study notes**
- Confirm why DTS needs `LLEXT_HEAP_SIZE=64` vs DAX `32`.
- Inspect DTS topology for IIR placement and module-load timing.

---

## `sources/multimedia/sof/app/overlays/ptl/fpga_overlay.conf`

**Purpose**
- PTL FPGA-target tuning: clocking, logging reduction, SRAM mode, and IPC timeout adjustments.

**Important symbols/config**
- Clocking:
  - `CONFIG_SYS_CLOCK_HW_CYCLES_PER_SEC=19200000`
  - `CONFIG_DAI_DMIC_HW_IOCLK=19200000`
- Runtime overhead/power/perf:
  - `CONFIG_SOF_LOG_LEVEL_ERR=y` (error-only logs)
  - `CONFIG_SRAM_RETENTION_MODE=n`
- IPC robustness:
  - `CONFIG_IDC_TIMEOUT_US=50000`

**Dependencies**
- Depends on FPGA platform assumptions for 19.2 MHz system/DMIC clocks.
- Log and SRAM settings tie into platform/runtime subsystems.

**Integration role**
- Hardware-bringup/perf overlay for FPGA environments, prioritizing deterministic timing and lower logging overhead.

**Risks**
- Wrong clock constants can break audio timing/capture.
- Error-only logging reduces diagnosability.
- Disabling SRAM retention may affect power behavior/state expectations.

**Study notes**
- Verify 19.2 MHz assumptions against board/FPGA clock tree.
- Correlate reduced logging with debugging strategy in FPGA test runs.

---

## `sources/multimedia/sof/app/overlays/ptl/userspace_overlay.conf`

**Purpose**
- Enables userspace execution mode and configures thread/memory behavior for module IPC/threading.

**Important symbols/config**
- Userspace/MMU/thread core:
  - `CONFIG_USERSPACE=y`
  - `CONFIG_XTENSA_MMU_NUM_L2_TABLES=86`
  - `CONFIG_MAX_THREAD_BYTES=4`
- Stack/debug/thread allocation:
  - `CONFIG_INIT_STACKS=n`
  - `CONFIG_THREAD_STACK_INFO=n`
  - `CONFIG_DYNAMIC_THREAD_PREFER_ALLOC=y`
  - `CONFIG_DYNAMIC_THREAD=y`
  - `CONFIG_DYNAMIC_THREAD_POOL_SIZE=4`
  - `CONFIG_DYNAMIC_THREAD_ALLOC=n`
  - `CONFIG_DYNAMIC_THREAD_STACK_SIZE=8192`
  - `CONFIG_SOF_STACK_SIZE=8192`
- SOF-specific integration:
  - `CONFIG_SOF_USERSPACE_MOD_IPC_BY_DP_THREAD=y`
- Inline comment indicates stack increase is required by IADK module-adapter buffer usage.

**Dependencies**
- Userspace mode requires MMU/tables and compatible thread model.
- SOF userspace module IPC depends on dedicated DP thread behavior and sufficient stack.

**Integration role**
- Establishes a constrained dynamic-thread userspace runtime tailored for SOF module IPC execution.

**Risks**
- Disabling stack init/info reduces debugging visibility for stack corruption/overflow.
- `DYNAMIC_THREAD=y` with `DYNAMIC_THREAD_ALLOC=n` can be confusing/misread; behavior depends on pool-only provisioning.
- Fixed pool size (`4`) can cap concurrency and lead to allocation starvation.

**Study notes**
- Confirm exact semantics of `CONFIG_DYNAMIC_THREAD_ALLOC=n` in this tree/version.
- Stress-test DP-thread IPC under load to validate pool size and 8192-byte stack sufficiency.

