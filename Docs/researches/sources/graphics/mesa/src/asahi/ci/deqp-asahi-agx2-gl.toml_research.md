# Research: sources/graphics/mesa/src/asahi/ci/deqp-asahi-agx2-gl.toml

Source group: `group-020790-2e219e1c6e4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/ci/asahi-agx2-fails.txt`
**Purpose**
- Expected-failure list for Asahi AGX2 Vulkan CTS runs, split by known baseline (`VKCTS 1.4.4.0`) and regressions/new fails introduced across `1.4.4.2 -> 1.4.5.3`.

**Important symbols/config**
- Format: `<test-case>,Fail`.
- Coverage in this snapshot:
  - `reconvergence.terminate_invocation` (`bit_count`).
  - Multiple `sparse_resources.buffer.*` null-address and sparse residency strictness tests.
  - Newer fails in shader object paths (`shader_object_binary`, `shader_object_spirv`, tessellation HLSL point mode).
  - WSI timing failure on XCB (`present_timing.basic.timing_queue`).

**Dependencies**
- Depends on dEQP/VK CTS naming stability and runner support for expectation files.
- Coupled to CTS version churn (explicit comments track version transitions).

**Integration role**
- Acts as CI signal-control: keeps known AGX2 Vulkan issues from flipping pipelines red while preserving visibility of non-listed regressions.

**Risks**
- Stale expectations can hide fixes (tests keep marked fail after issue resolved).
- CTS rename/restructure can silently invalidate entries.
- Version-mixed comments can become ambiguous if CI CTS version changes again.

**Study notes**
- Track each line to upstream Mesa/Asahi issue IDs.
- Revalidate on each CTS uprev; prune fixed cases aggressively.
- Separate “driver bug” vs “infra/WSI environment” failures for clearer ownership.

---

## `sources/graphics/mesa/src/asahi/ci/asahi-agx2-flakes.txt`
**Purpose**
- Placeholder for flaky-test expectations on AGX2.

**Important symbols/config**
- Currently empty (no patterns, no cases).

**Dependencies**
- Same expectation-file consumer path as fail/skip lists (implied by naming and directory convention).

**Integration role**
- If populated, would quarantine nondeterministic tests without declaring permanent failure.

**Risks**
- Empty file is good only if true flake rate is near zero; otherwise flakes will surface as intermittent CI noise.
- Teams may overuse flakes list if governance is weak.

**Study notes**
- Confirm whether flakes are tracked elsewhere; if not, this file is the canonical insertion point.
- Add timestamp/issue tags per flake entry when first introduced.

---

## `sources/graphics/mesa/src/asahi/ci/asahi-agx2-skips.txt`
**Purpose**
- AGX2-specific Vulkan skip patterns for known problematic WSI Xlib maintenance1 tests.

**Important symbols/config**
- Glob patterns:
  - `dEQP-VK.wsi.xlib.maintenance1.present_modes.*`
  - `dEQP-VK.wsi.xlib.maintenance1.present_fence.fifo.*`
- Anchored with issue reference: `mesa/-/issues/15116`.

**Dependencies**
- Relies on CTS test hierarchy/pattern matching semantics.
- Depends on external issue tracker lifecycle for eventual removal.

**Integration role**
- Prevents known broken/unsupported Xlib maintenance1 scenarios from blocking CI.

**Risks**
- Broad wildcard may skip newly added tests beyond the originally intended failing subset.
- Issue link rot or unresolved issue aging can leave permanent blind spots.

**Study notes**
- Periodically test a narrowed subset to see if skip scope can be reduced.
- Keep skip comments synchronized with issue status and driver milestones.

---

## `sources/graphics/mesa/src/asahi/ci/asahi-skips.txt`
**Purpose**
- Shared Asahi skip list (not AGX2-only) for very slow OpenGL subgroup double-precision CTS paths.

**Important symbols/config**
- Skip patterns:
  - `KHR-Single-GL46.subgroups.*double.*`
  - `KHR-Single-GL46.subgroups.*dvec[234]*`
- Rationale embedded: softfp64 subgroup CTS causes timeouts.

**Dependencies**
- Depends on KHR GL46 case naming and regex/glob support in CI harness.
- Tied to runtime characteristics (timeout budget, softfp64 performance).

**Integration role**
- Controls CI duration and timeout reliability by excluding known impractical stress areas.

**Risks**
- Performance-driven skips can mask correctness regressions in fp64 subgroup functionality.
- If timeout budget or implementation performance improves, list may become unnecessarily conservative.

**Study notes**
- Consider periodic sampled runs outside gating CI (nightly/weekly) to monitor hidden regressions.
- Record baseline runtime metrics to justify continued skips.

---

## `sources/graphics/mesa/src/asahi/ci/deqp-asahi-agx2-gl.toml`
**Purpose**
- Defines AGX2 OpenGL/GLES/EGL CI test jobs and execution parameters.

**Important symbols/config**
- Multiple `[[deqp]]` blocks:
  - GLES OpenGL CTS module with six mustpass lists (`gles2/3/31` + `*-khr` variants).
  - GL CTS module with only `gl46-main.txt` (comment explains KHR-GL inclusion behavior).
  - EGL wayland and EGL x11 runs with `prefix` tags (`wayland-`, `x11-`).
- Common execution args:
  - `--deqp-surface-width/height=256`
  - `--deqp-surface-type=pbuffer`
  - `--deqp-visibility=hidden`
  - `--deqp-gl-config-name=rgba8888d24s8ms0`
- Guards/scaling:
  - `renderer_check = "Apple M[12]"`
  - `tests_per_group = 1000`
  - `version_check = "GL ES 3.2.*git"` (on GLES block).

**Dependencies**
- dEQP binaries/paths: `/deqp-gles/...`, `/deqp-gl/...`.
- Requires EGL platforms for wayland/x11 modules in CI environment.
- Depends on Apple M1/M2 renderer identity matching.

**Integration role**
- Primary AGX2 GL-family test matrix specification for Mesa CI sharding and platform coverage.

**Risks**
- Hardcoded binary/caselist paths can break with container/image layout changes.
- `renderer_check` regex may fail on naming changes (new SoCs or string format differences).
- Pbuffer-only setup may miss onscreen/window-system-specific rendering issues.

**Study notes**
- Validate whether `tests_per_group=1000` balances runtime vs flake risk.
- Confirm if GL `version_check` is needed/desired for non-GLES blocks too.
- Keep wayland/x11 parity checks to catch backend-specific regressions.

---

## `sources/graphics/mesa/src/asahi/ci/deqp-asahi-agx2-vk.toml`
**Purpose**
- Minimal Vulkan CTS job definition for AGX2.

**Important symbols/config**
- Single `[[deqp]]` block:
  - Binary: `/deqp-vk/external/vulkancts/modules/vulkan/deqp-vk`
  - Caselist: `/deqp-vk/mustpass/vk-main.txt`
  - `tests_per_group = 10000`
  - `renderer_check = "Apple M[12]"`

**Dependencies**
- Vulkan CTS binary and mustpass list availability in expected container paths.
- Case sharding behavior from `tests_per_group`.

**Integration role**
- Core Vulkan conformance/gating entry for AGX2 CI, paired with fail/skip expectation files.

**Risks**
- Large `tests_per_group` may create long-running shards and less granular failure isolation.
- Same renderer regex fragility as GL config.
- Single caselist setup assumes `vk-main.txt` remains authoritative for target coverage needs.

**Study notes**
- Compare shard runtime distribution; reduce group size if timeout/flake pressure appears.
- Reassess coverage strategy when CTS main list composition changes.

