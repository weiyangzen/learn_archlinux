# Research: sources/graphics/mesa/src/microsoft/ci/spirv2dxil_reference.txt

Source group: `group-021640-91b5bbd4be78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/microsoft/ci/deqp-dozen.toml`

- **Purpose:** Defines a Dozen (D3D12 Vulkan driver) dEQP test run profile for Mesa CI on Windows/WARP.
- **Important symbols/config:**
  - `deqp` points to Vulkan CTS binary: `/deqp/external/vulkancts/modules/vulkan/deqp-vk.exe`.
  - Fixed surface setup (`256x256`, `pbuffer`, `rgba8888d24s8ms0`, hidden visibility) for deterministic offscreen runs.
  - `caselists = ["/deqp/mustpass/vk-main.txt"]` selects main Vulkan mustpass.
  - `skips`, `flakes` load local allowlists from `_install`.
  - `renderer_check` regex requires `Microsoft Basic Render Driver` (WARP).
  - `tests_per_group = 5000` controls sharding granularity.
- **Dependencies:** dEQP artifacts, generated `_install/warp-skips.txt` and `_install/warp-flakes.txt`, and CI runner with D3D12/WARP.
- **Integration role:** Consumed by the Dozen test runner script/job to execute and partition CTS coverage.
- **Risks:** Renderer string drift can hard-fail runs; stale skip/flake lists can hide regressions or create noise; group size may affect timeout/flakiness balance.
- **Study notes:** Track how `DEQP_FRACTION` in CI job interacts with `tests_per_group` and this config’s skip/flake files.

## `sources/graphics/mesa/src/microsoft/ci/gitlab-ci-inc.yml`

- **Purpose:** Shared GitLab CI rule/tag templates for Microsoft/Windows jobs.
- **Important symbols/config:**
  - `.windows-docker-tags` vs `.windows-shell-tags` select runner types.
  - `.windows-build-rules` aggregates many referenced rule sets plus explicit `changes` lists; defines anchor `&d3d12_file_list`.
  - `.spirv2dxil-test-rules` defines anchor `&spirv2dxil_file_list` (`src/microsoft/ci`, `compiler`, `spirv_to_dxil`).
  - `.dozen-test-rules` and `.dozen-manual-rules` gate Vulkan Dozen tests (auto vs manual/nightly).
- **Dependencies:** External template fragments referenced via `!reference` (e.g., `.test`, `.vulkan-rules`, `.microsoft-farm-rules`) must exist in broader Mesa CI config.
- **Integration role:** Centralizes trigger logic so concrete jobs in `gitlab-ci.yml` inherit consistent Windows and path-based conditions.
- **Risks:** YAML anchor/reference misuse can silently break triggers; duplicated rule blocks (noted in comment) increase maintenance drift risk.
- **Study notes:** Verify anchor expansion behavior in GitLab (`changes: *anchor` vs list nesting) when editing these rules.

## `sources/graphics/mesa/src/microsoft/ci/gitlab-ci.yml`

- **Purpose:** Declares concrete Microsoft CI test jobs by extending shared templates.
- **Important symbols/config:**
  - Includes `gitlab-ci-inc.yml`.
  - `test-spirv2dxil-windows`: runs `_install/spirv2dxil_run.ps1`, `timeout: 15m`, captures `spirv2dxil_results.txt` on failure.
  - `test-dozen-deqp`: runs `_install/deqp_runner_run.ps1`, sets:
    - `DZN_AGILITY_RELATIVE_PATH="D3D12\\"`
    - `DZN_AGILITY_SDK_VERSION=619`
    - `DEQP_FRACTION=4` (partial run)
  - `test-dozen-deqp-full`: manual/nightly full run with `DEQP_FRACTION=1`, `timeout: 1h`.
  - `GIT_STRATEGY: none` indicates tests consume build artifacts, not source checkout.
- **Dependencies:** Upstream jobs `windows-msvc` and optional `windows_test_msvc`; PowerShell scripts under `_install`; Windows runner environment with Agility SDK setup.
- **Integration role:** Entry points that execute translator (SPIR-V→DXIL) checks and Vulkan CTS on Dozen in pipeline stages.
- **Risks:** Artifact dependency mismatch can produce false negatives; fractioned runs may miss regressions until full/manual job; SDK version pin can go stale.
- **Study notes:** Correlate failure artifacts (`results/junit.xml`, `spirv2dxil_results.txt`) with skip/flake policy files for triage.

## `sources/graphics/mesa/src/microsoft/ci/spirv2dxil_reference.txt`

- **Purpose:** Baseline expected outcomes for a very large SPIR-V-to-DXIL test corpus; mostly `Pass` lines with explicit known failures.
- **Important symbols/config:**
  - Line format: `Test:<name>.spvasm:<entry>|<stage>: <Pass|Fail|Crash>` with optional diagnostic text after failures.
  - Covers broad domains: image ops, CFG/structured control flow, arithmetic/logical ops, type conversion, module/function var parsing, GLSL std450 builtins, etc.
  - Notable explicit failures in this snapshot include:
    - `...BuiltinPosition_StorePosition_PerVertexStructOutOfOrderDecl...` (assertion on component count).
    - `...EmitBody_Kill_InsideLoop...` (DXIL validation: loop must have break).
    - `...Impl_GenericVulkanShader_VulkanMemoryModel...` (unsupported Vulkan memory model).
    - `...ValueFromBlockNotInBlockOrder...` (invalid SSA type).
- **Dependencies:** `spirv2dxil_run.ps1` likely compares live output against this reference; depends on stable test naming and deterministic diagnostics.
- **Integration role:** Golden file for CI regression detection in SPIR-V/DXIL compiler pipeline.
- **Risks:** Reference can normalize known-bad behavior if not pruned; diagnostic text changes can cause brittle diffs; huge file is hard to review manually.
- **Study notes:** Focus on clusters of expected fails as capability boundaries (memory model, CFG edge cases, validator constraints) when analyzing compiler gaps.

## `sources/graphics/mesa/src/microsoft/ci/warp-fails.txt`

- **Purpose:** Known-failure allowlist for WARP-based dEQP runs.
- **Important symbols/config:**
  - Entries are `testcase,status` (e.g., `Fail`, `Crash`).
  - Comments document rationale: CTS/spec mismatch around `OpKill`, regressions after fraction changes, pipeline-specific sightings, and a known WARP fp64 bug.
- **Dependencies:** Consumed by test runner logic (directly or via generated `_install` files) to classify expected failures.
- **Integration role:** Prevents known external/driver issues from failing Mesa CI signal.
- **Risks:** Can mask real regressions if entries become stale; comments reference external pipeline IDs that may be transient context.
- **Study notes:** Revalidate periodically against newer WARP/CTS versions; prioritize removal candidates tied to “pending CTS fix” or “WARP update fixes it”.

## `sources/graphics/mesa/src/microsoft/ci/warp-flakes.txt`

- **Purpose:** Flaky-test list for WARP runs.
- **Important symbols/config:** Four Vulkan dEQP cases (query pool, memory mapping, UBO layout access, secondary command recording).
- **Dependencies:** Read by dEQP runner/flakes handling path used in `deqp-dozen.toml`.
- **Integration role:** Downgrades intermittent failures to reduce false-red pipelines.
- **Risks:** Small list can quickly go stale; unbounded flake acceptance may hide race/regression trends.
- **Study notes:** Track frequency per case; promote persistent flakes to deterministic fail/skip handling with documented root cause.

## `sources/graphics/mesa/src/microsoft/ci/warp-skips.txt`

- **Purpose:** Skip list for tests considered too timeout-prone/unreliable on loaded Windows runners.
- **Important symbols/config:**
  - Comments identify environmental slowness risk (external load like gstreamer).
  - Includes explicit cases plus wildcard: `dEQP-VK.api.device_init.create_instance_device_intentional_alloc_fail.*`.
- **Dependencies:** Wired via `deqp-dozen.toml` skip path into dEQP execution.
- **Integration role:** Shields CI from infrastructure-induced timeout noise rather than product correctness issues.
- **Risks:** Infrastructure workaround can suppress meaningful coverage; wildcard skip may be broader than necessary.
- **Study notes:** Separate infra-induced skips from product/driver skips in reporting; revisit after runner capacity or isolation improvements.

