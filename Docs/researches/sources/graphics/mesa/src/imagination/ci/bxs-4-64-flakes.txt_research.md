# Research: sources/graphics/mesa/src/imagination/ci/bxs-4-64-flakes.txt

Source group: `group-021426-7f98d8655dbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/imagination/ci/bxs-4-64-fails.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/bxs-4-64-fails.txt)
- **Purpose:** Expected to track known deterministic failures for `bxs-4-64`.
- **Important symbols/config:** None; file is empty.
- **Dependencies:** Consumed by the CI/deqp expectation pipeline (via `$GPU_VERSION-fails.txt` naming pattern in CI config).
- **Integration role:** Acts as the “hard fail allowlist” companion to flakes/skips for this GPU target.
- **Risks:** Empty state can mean “no known hard fails” or “not curated yet”; ambiguity makes regression triage harder.
- **Study notes:** Check git history/CI scripts to confirm whether empty is intentional policy or missing data.

## [sources/graphics/mesa/src/imagination/ci/bxs-4-64-flakes.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/bxs-4-64-flakes.txt)
- **Purpose:** Catalog of intermittently failing Vulkan CTS (`dEQP-VK`) cases for `bxs-4-64`.
- **Important symbols/config:** Large list of case IDs spanning copy/blit, synchronization, pipeline, shader/GLSL, image atomic/format reinterpretation, stencil, renderpass, ycbcr, etc.
- **Dependencies:** Requires stable test naming from Vulkan CTS; tied to CI logic that treats listed tests as flaky expectations.
- **Integration role:** Stabilizes CI signal by quarantining non-deterministic failures without fully skipping those areas.
- **Risks:** Very broad flake surface may hide real deterministic regressions if misclassified; stale entries can persist after fixes.
- **Study notes:** Prioritize clustering by subsystem (sync, copy/blit, stencil/pipeline look largest) to target root-cause reduction.

## [sources/graphics/mesa/src/imagination/ci/bxs-4-64-skips.txt](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/bxs-4-64-skips.txt)
- **Purpose:** Hard skip list, explicitly labeled `# Timeout`.
- **Important symbols/config:** 6 skipped cases, mainly object-management max-concurrent and memory mapping implicit unmap paths.
- **Dependencies:** Same CTS name stability and CI expectation handling as flakes/fails.
- **Integration role:** Prevents timeout-driven job failures and controls runtime for this target.
- **Risks:** Permanent skips reduce coverage in concurrency/mapping stress areas.
- **Study notes:** Track per-test runtime and periodically revalidate whether skips can be moved to active execution.

## [sources/graphics/mesa/src/imagination/ci/deqp-pvr-vk.toml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/deqp-pvr-vk.toml)
- **Purpose:** Defines the PowerVR Vulkan CTS test suite entry.
- **Important symbols/config:** `deqp` binary path, `caselists = [vk-main.txt]`, `renderer_check = "PowerVR"`, `tests_per_group = 10000`.
- **Dependencies:** `/deqp-vk` runtime image layout and Vulkan CTS mustpass file availability.
- **Integration role:** Selected by `DEQP_SUITE=pvr-vk` in CI job variables; drives which tests run.
- **Risks:** Path/layout coupling to container image; large `tests_per_group` can reduce sharding granularity and complicate timeout behavior.
- **Study notes:** Verify grouping strategy against current device throughput and 45m overall timeout.

## [sources/graphics/mesa/src/imagination/ci/gitlab-ci-inc.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/gitlab-ci-inc.yml)
- **Purpose:** Shared GitLab CI templates/rules for Imagination Vulkan jobs.
- **Important symbols/config:**  
  - `.imagination-rules` and `.imagination-manual-rules` with `changes` filters including source + CI expectation files.  
  - `.imagination-ci-tron` sets CI Tron farm, first-console-activity retry/timeouts, DUT tags.  
  - `.imagination-ti-am68-sk:arm64` defines hardware lane: `parallel: 12`, TI AM68 DTB URL/match, `GPU_VERSION=bxs-4-64`, `FDO_CI_CONCURRENT=3`.
- **Dependencies:** External rule anchors (`.test`, `.vulkan-rules`, farm rules), CI Tron infrastructure, Boot2Container release artifacts.
- **Integration role:** Supplies reusable job building blocks consumed by concrete jobs in `gitlab-ci.yml`.
- **Risks:** External artifact URL/version drift (`B2C_VERSION`), hardware tag mismatch risk, and potential fragility if change-pattern variable interpolation behavior differs from assumptions.
- **Study notes:** Confirm effective parallelism/concurrency behavior and whether manual vs automatic rule split matches intended trigger policy.

## [sources/graphics/mesa/src/imagination/ci/gitlab-ci.yml](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/imagination/ci/gitlab-ci.yml)
- **Purpose:** Declares the concrete `bxs-4-64-vk` CI job.
- **Important symbols/config:** Extends `.ci-tron-arm64-test-vk`, `.imagination-ti-am68-sk:arm64`, `.imagination-manual-rules`; `timeout: 50m`; `CI_TRON_TIMEOUT__OVERALL__MINUTES: 45`; `DEQP_SUITE=pvr-vk`; `VK_DRIVER=powervr_mesa`; `MESA_VK_IGNORE_CONFORMANCE_WARNING=1`; `PVR_I_WANT_A_BROKEN_VULKAN_DRIVER=1`.
- **Dependencies:** Included shared config plus inherited Vulkan/CI Tron job templates.
- **Integration role:** Entry point job that binds hardware lane + suite config + driver env for this GPU.
- **Risks:** Manual-rule inheritance can reduce continuous signal; explicit “broken driver” opt-in flag indicates known non-conformant path and should be tightly scoped.
- **Study notes:** Validate whether timeout layering (`50m` job vs `45m` CI Tron overall) is intentional to avoid premature termination.

