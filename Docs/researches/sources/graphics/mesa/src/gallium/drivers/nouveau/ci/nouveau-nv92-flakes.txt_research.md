# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv92-flakes.txt

Source group: `group-021073-48f13ec1529b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv49-fails.txt`

- **Purpose**: Baseline expected failures for NV49-class Nouveau CI, mostly for `deqp-gles2` functional/performance coverage.
- **Important symbols/configuration**:
  - Format is `test-id,Fail` per line.
  - No skips/crashes here; this file is a pure fail expectation list.
  - Dominant clusters: clipping/point rasterization, FBO depth/stencil/recreate/resize/share paths, polygon offset, massive shader control-flow/indexing/loop/operator coverage, and 2D/cube texture filtering+mipmap behavior.
- **Dependencies**: dEQP GLES2 test naming and whatever CI parser maps these lines into expected outcomes.
- **Integration role**: Prevents known NV49 regressions from failing the pipeline while still running the tests and tracking the rest.
- **Risks**:
  - Extremely broad shader and texture failure surface can mask real fixes/regressions if not periodically pruned.
  - Large static lists are prone to drift when upstream test names change.
- **Study notes**:
  - Prioritize by subsystem buckets (shader compiler/control-flow, texture/cube sampling, FBO depth-stencil) instead of individual tests.
  - The breadth of loop/indexing/math failures suggests compiler/backend limits are a primary bottleneck.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv49-skips.txt`

- **Purpose**: NV49 skip list for tests considered unsafe to run.
- **Important symbols/configuration**:
  - Comment documents rationale: `# Currently is causing hardlocks`.
  - One wildcard skip: `dEQP-GLES2.functional.fragment_ops.depth.*`.
- **Dependencies**: Pattern-matching behavior in CI test runner.
- **Integration role**: Hard safety gate to avoid GPU/system lockups during CI.
- **Risks**:
  - Broad wildcard can hide unrelated depth-fragment regressions.
  - “Hardlock” class issues are high severity and should be isolated/retested carefully.
- **Study notes**:
  - Track whether the hardlock still reproduces on current kernels/firmware before narrowing the pattern.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv92-fails.txt`

- **Purpose**: Expected fail/crash baseline for NV92-class Nouveau across KHR-GL33, dEQP GLES2/3/31, and piglit-style `spec@...` tests.
- **Important symbols/configuration**:
  - Mixed outcomes: many `,Fail`, some `,Crash`.
  - Inline comments capture known limitations/root causes (for example no true seamless cube support pre-nva0, known allocator/assert crashes, integer border behavior notes, order-dependent pass/fail note).
  - Heavy failure concentrations:
    - Cube-map/seamless-cube/filtering/shadow/mipmap coverage.
    - Texture border color for integer/stencil/depth formats.
    - Legacy fixed-function/GL compatibility areas (`edgeflag`, rasterpos, minmax, etc.).
    - GLSL built-in constants/interpolation/control-flow edge cases.
    - MSAA/depth-stencil blit/read/resolve behavior.
    - GLES31 compute/image-load-store/SSBO sync/layout/state-query paths.
- **Dependencies**: dEQP + piglit test namespaces and CI parser that understands exact case-sensitive IDs and status suffixes.
- **Integration role**: Central compatibility ledger for a broad legacy GPU target that advertises newer APIs with known gaps.
- **Risks**:
  - Crash entries indicate potential driver instability beyond conformance mismatch.
  - Comments indicate some fails are architectural/feature-claim mismatches, not just implementation bugs.
  - Order-dependent tests (“passes alone, fails in suite”) imply hidden synchronization/state leakage.
- **Study notes**:
  - Separate “known hardware limitation” failures from “probable fixable driver bugs” to avoid wasting triage cycles.
  - Crash-tagged tests should be treated as highest-priority stabilization candidates.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv92-flakes.txt`

- **Purpose**: Intermittent failures list for NV92 CI.
- **Important symbols/configuration**:
  - Plain test IDs (no explicit `,Fail` status), implying flake classification is file-based.
  - Contains one GLES3 FBO blit case and two GLES31 compute/UBO randomness cases.
- **Dependencies**: CI logic that treats this file as “allowed intermittent” expectations.
- **Integration role**: Keeps CI signal usable while preserving visibility of unstable tests.
- **Risks**:
  - Flakes can hide true regressions if they become permanent failures.
  - Random/shared-atomic tests often indicate nondeterministic synchronization issues.
- **Study notes**:
  - Re-run these with stress/repetition and isolation to decide promote-to-fail, keep-flaky, or fix.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/ci/nouveau-nv92-skips.txt`

- **Purpose**: NV92 skip patterns for unsupported, environment-specific, or timeout-prone tests.
- **Important symbols/configuration**:
  - Wildcard skips for KHR-GL33 subsets, size/memory tests, and `glx@` when running GBM.
  - Explicit GLES31 gather/shared-atomic skips with note that HW cannot do them under `MESA_GLES_VERSION_OVERRIDE=3.1`.
  - Explicit large draw-indirect compute interop cases skipped for 60s timeout.
- **Dependencies**: Pattern matching and runtime environment assumptions (GBM vs GLX, GLES override behavior).
- **Integration role**: Prevents invalid/too-slow test execution from polluting CI outcomes.
- **Risks**:
  - Skipping based on environment can accidentally suppress coverage in contexts where tests are valid.
  - Timeout-based skips can hide severe performance regressions.
- **Study notes**:
  - Distinguish “unsupported by design” skips from “temporarily too slow” skips; only the latter should be revisited regularly.

