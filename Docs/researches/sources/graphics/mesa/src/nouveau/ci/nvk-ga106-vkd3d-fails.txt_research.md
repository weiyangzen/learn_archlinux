# Research: sources/graphics/mesa/src/nouveau/ci/nvk-ga106-vkd3d-fails.txt

Source group: `group-021651-2392f1cae980`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/ci/deqp-nvk.toml`
- **Purpose:** Defines the Vulkan CTS (`deqp-vk`) test suite entry for NVK CI runs.
- **Important symbols/config:** `deqp` binary path, `caselists` pointing to `vk-main.txt`, and `tests_per_group = 10000` for sharding/granularity.
- **Dependencies:** Requires mounted/available `/deqp-vk` tree and CTS mustpass file layout.
- **Integration role:** Consumed by CI jobs that set `DEQP_SUITE=nvk` and load `deqp-$DEQP_SUITE.toml`.
- **Risks:** Absolute paths are brittle if runner image layout changes; large `tests_per_group` can reduce parallel balancing.
- **Study notes:** Correlate `tests_per_group` with job timeout behavior in `gitlab-ci.yml`.

### `sources/graphics/mesa/src/nouveau/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared CI templates/rules for NVK jobs on Valve farm hardware.
- **Important symbols/config:**  
  - `.nvk-valve-rules` / `.nvk-valve-manual-rules` gate runs on Vulkan/test contexts and NVK file changes.  
  - `&nvk_file_list` anchors change-tracked Nouveau/NVK source + CI expectation files.  
  - `.nvk-ci-tron-common` sets CI-TRON initramfs URLs, warning regex, Nouveau kernel module loading, and GSP enable cmdline.  
  - `.nvk-vkcts` sets Vulkan driver env (`VK_DRIVER=nouveau`) and NVK warning override flags.  
  - `.nvk-ga106-valve` and `.nvk-ad106-valve` define per-GPU concurrency, farm location, DUT tags, firmware keep regex.
- **Dependencies:** References external templates (`.test`, `.valve-farm-*`, `.vulkan-*`), CI-TRON infrastructure, boot2container release artifacts.
- **Integration role:** Base layer inherited by concrete jobs in `gitlab-ci.yml`.
- **Risks:**  
  - Variable-expanded file patterns (`$DEQP_SUITE`, `$GPU_VERSION`) can silently miss triggers if unset/mismatched.  
  - Firmware keep regex errors can break boot/runtime on DUTs.  
  - GSP forcing (`NvGspRm=1`) couples CI to firmware/driver maturity.
- **Study notes:** Check where `.test` and `.ci-tron-*` are defined to understand full pipeline semantics.

### `sources/graphics/mesa/src/nouveau/ci/gitlab-ci.yml`
- **Purpose:** Declares concrete NVK CI jobs for GA106 and AD106, covering Vulkan CTS and vkd3d-proton testing.
- **Important symbols/config:**  
  - Includes `gitlab-ci-inc.yml`.  
  - `nvk-*-vkcts-valve` jobs are manual, with per-GPU timeout and AD106 `parallel: 2`.  
  - `nvk-*-vkd3d-valve` adds `.test-vkd3d-proton`, hard-sets `FDO_CI_CONCURRENT=1` due to random parallel instability.
- **Dependencies:** Inherited templates `.ci-tron-x86_64-test-vk-manual`, `.test-vkd3d-proton`, and all `.nvk-*` blocks from include.
- **Integration role:** Entry points maintainers trigger for targeted regression/compat validation on specific NVIDIA generations.
- **Risks:** Timeout margins are tight; manual-only rules may reduce continuous signal; duplicated GA106/AD106 job definitions can drift.
- **Study notes:** Compare actual historical runtime variance against `CI_TRON_TIMEOUT__OVERALL__MINUTES` to tune flake rate.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-flakes.txt`
- **Purpose:** Known intermittent failures for AD106 Vulkan CTS runs.
- **Important symbols/config:** Plain test-id list; includes exact tests and wildcard families (`*.multisample_resolve.*`).
- **Dependencies:** Consumed by CI harness that classifies flaky results separately from hard fails.
- **Integration role:** Prevents noisy red pipelines from non-deterministic cases while preserving visibility.
- **Risks:** Over-broad wildcards can mask real regressions; stale flakes can hide fixed tests that should be re-enabled.
- **Study notes:** Clustered domains suggest instability in dynamic rendering multisample resolve, WSI display paths, semaphore/timeline sync, and some shader-layer paths.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-skips.txt`
- **Purpose:** Explicitly skipped AD106 Vulkan CTS cases (mostly timeouts + upstream CTS issues).
- **Important symbols/config:**  
  - Commented rationale sections (`timeout'ing`, linked Khronos CTS issues `#546`, `#553`).  
  - Many sparse/descriptor-buffer and large barrier workloads.
- **Dependencies:** Skiplist parser in test harness; external CTS issue tracker context.
- **Integration role:** Keeps CI runtime bounded and avoids known invalid/noisy test areas.
- **Risks:** Skip creep reduces coverage in memory/sparse/cooperative-matrix paths; upstream issue closures may be missed if not revisited.
- **Study notes:** Distinguish “performance timeout” skips from “known CTS bug” skips for different retirement criteria.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ad106-vkd3d-fails.txt`
- **Purpose:** Expected failing/crashing vkd3d-proton test set for AD106.
- **Important symbols/config:** CSV-like `test_name,Fail|Crash`; header comments capture kernel/GSP MMU fault/channel-kill signature.
- **Dependencies:** vkd3d-proton test runner/expectation ingestion and Nouveau kernel logging.
- **Integration role:** Marks known D3D12 translation/driver failures so CI can focus on new regressions.
- **Risks:** Crash expectations may normalize severe GPU fault behavior; hardware-specific fault signature may hide broader root cause.
- **Study notes:** Failures concentrate in UAV counters, raw/structured aliasing semantics, tessellation, and large descriptor handling.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ga106-fails.txt`
- **Purpose:** Expected deterministic Vulkan CTS failures for GA106.
- **Important symbols/config:** Six failures all in `pipeline_cache.robustness2.storage` across multiple pipeline creation modes.
- **Dependencies:** dEQP expectation handling.
- **Integration role:** Documents a focused robustness2/pipeline-cache gap for GA106 CI.
- **Risks:** Pattern indicates a systemic feature-path issue; if fixed in one pipeline path only, others may remain latent.
- **Study notes:** Good candidate for root-cause unification across fast-linked/library/shader-object variants.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ga106-flakes.txt`
- **Purpose:** Known intermittent failures for GA106 across Vulkan, GL, GLES, and piglit-style tests.
- **Important symbols/config:** Large mixed list with wildcards (`dEQP-VK.pipeline.*.pipeline_cache.robustness2.storage`) and multiple API families.
- **Dependencies:** Multi-suite CI harness (Vulkan CTS + KHR-GL + GLES + GLX/spec tests).
- **Integration role:** Noise suppression for unstable cases while still recording the instability set.
- **Risks:** Very broad surface area suggests possible infrastructure instability (timing/resource contention) plus genuine driver nondeterminism; wildcard can conceal regressions.
- **Study notes:** Recurring clusters: descriptor buffer/sparse resources, multisample resolve, timeline semaphore sync, WSI display, FP64 GL builtins, and host image copy.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ga106-skips.txt`
- **Purpose:** GA106 Vulkan CTS skiplist for “Too slow” and “new timeouts in 1.4.1.0”.
- **Important symbols/config:** Pattern-heavy skips for descriptor-buffer scale tests, shader-layer stressors, reconvergence stress, and sparse descriptor variants.
- **Dependencies:** dEQP skip mechanism; implicit dependence on CTS version behavior (`1.4.1.0` note).
- **Integration role:** Runtime control to keep CI within manual job timeout budgets.
- **Risks:** Version-pinned timeout notes can become stale; skips overlap with flake domains, reducing confidence in heavy-path correctness.
- **Study notes:** Re-test periodically under adjusted sharding/concurrency to separate true perf deficits from CI runtime constraints.

### `sources/graphics/mesa/src/nouveau/ci/nvk-ga106-vkd3d-fails.txt`
- **Purpose:** Expected failing/crashing vkd3d-proton tests for GA106.
- **Important symbols/config:** Same failure/crash set and same GSP MMU fault/channel-kill log signature as AD106 file.
- **Dependencies:** vkd3d-proton expectation parser and Nouveau/GSP runtime behavior.
- **Integration role:** Stabilizes vkd3d CI signal by codifying known breakage.
- **Risks:** Cross-GPU identical list may hide generation-specific behavior differences; persistent crash expectations can delay urgent fault fixes.
- **Study notes:** Since AD106 and GA106 lists match, investigate shared backend path rather than per-architecture frontend differences first.

