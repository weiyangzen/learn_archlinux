# Research: sources/graphics/mesa/src/gallium/drivers/softpipe/ci/softpipe-asan-fails.txt

Source group: `group-021140-5544da6fc8db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/deqp-softpipe-asan.toml`
- **Purpose:** Defines the ASAN-focused dEQP suite for softpipe, limited to GLES 3.1.
- **Important symbols/config:**
  - `[[deqp]]` single entry.
  - `deqp` binary: `/deqp-gles/modules/gles31/deqp-gles31`.
  - `caselists`: `gles31-main.txt`.
  - Fixed headless args: `256x256`, `pbuffer`, `rgba8888d24s8ms0`, hidden visibility.
  - Gating checks: `version_check = "GL ES 3.1.*git"`, `renderer_check = "softpipe"`.
- **Dependencies:** dEQP GLES module path layout, mustpass files, softpipe renderer exposure, CI runner image with ASAN-capable Mesa build.
- **Integration role:** Selected by CI via `DEQP_SUITE=softpipe-asan` (see `gitlab-ci.yml`) for sanitizer regression detection.
- **Risks:** Narrow scope (GLES31 only) may miss ASAN issues in GLES2/3/GL CTS paths; strict version/renderer checks can fail if strings change.
- **Study notes:** Compare with non-ASAN suite to track sanitizer-only crashes versus functional fails.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/deqp-softpipe.toml`
- **Purpose:** Main softpipe CI test manifest for dEQP/CTS plus piglit.
- **Important symbols/config:**
  - Multiple `[[deqp]]` blocks for GLES2, GLES3, GLES31, GLES KHR sets, and GL33 KHR CTS.
  - Shared deterministic surface args (small pbuffer, hidden rendering) for CI stability/speed.
  - GL CTS block adds `--deqp-terminate-on-device-lost=disable` due to missing robustness support (explicitly documented).
  - `[[piglit]]`: `profile = "gpu"` (skips glslparser), `process_isolation = true`.
- **Dependencies:** dEQP modules, KHR-CTS modules, mustpass list files, piglit installation, deqp/piglit runner support for this TOML schema.
- **Integration role:** Core suite consumed by `DEQP_SUITE=softpipe`; defines breadth of conformance and regression coverage in software renderer lane.
- **Risks:** Large surface area increases runtime and expected-failure maintenance burden; using only GL33 main list relies on CTS-includes behavior remaining true.
- **Study notes:** This file is the authoritative “what to run”; fail/flake/skip lists are the authoritative “how to interpret outcomes.”

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared GitLab CI templates/rules for softpipe test jobs.
- **Important symbols/config:**
  - `.softpipe-rules` binds execution to generic test rules plus file-change triggers under softpipe/winsys software paths.
  - `.softpipe-test` sets software-rendering env: `LIBGL_ALWAYS_SOFTWARE=true`, `GALLIUM_DRIVER=softpipe`, `DRIVER_NAME/GPU_VERSION`.
  - `.softpipe-deqp-test` composes `.test-gl + .deqp-test + .softpipe-test + .softpipe-rules` (with explicit ordering constraint).
- **Dependencies:** Project-wide anchor templates (`.test`, `.gl-rules`, `.test-gl`, `.deqp-test`) from other CI includes.
- **Integration role:** Prevents duplication and standardizes env/rules for all softpipe jobs.
- **Risks:** Template ordering is fragile (comment warns rule breakage if reordered); inherited anchors changing upstream can silently alter behavior.
- **Study notes:** This file controls *when* softpipe jobs run and *under what runtime env*.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/gitlab-ci.yml`
- **Purpose:** Concrete softpipe CI jobs using the shared include template.
- **Important symbols/config:**
  - `softpipe` job: `DEQP_SUITE=softpipe`, `DEQP_FRACTION=4`, 15m timeout, extends deqp + piglit templates.
  - Script sets runtime library paths, prepares Weston, then runs `deqp-runner.sh`.
  - `softpipe-asan-gles31` job: `DEQP_SUITE=softpipe-asan`, `DEQP_FORCE_ASAN=1`, `DEQP_FRACTION=10`, dedicated ASAN artifact (`mesa-x86_64-asan-debugoptimized`), timeout 10m.
  - ASAN job `needs` both regular GL prep and ASAN build.
- **Dependencies:** Installed Mesa artifacts in CI, Weston helper script, deqp-runner wrapper, upstream template anchors.
- **Integration role:** Entry point wiring suites to actual pipeline jobs and sharding fractions.
- **Risks:** Fraction values/timeouts are tight; env/path mistakes break all rendering tests; optional `needs` can mask missing prerequisite job scenarios.
- **Study notes:** Use this file to map test manifests to pipeline lanes and artifact provenance.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/softpipe-asan-fails.txt`
- **Purpose:** Expected-failure allowlist specific to ASAN GLES31 run.
- **Important symbols/config:**
  - Line format: `<test-id>,<Fail|Crash>`.
  - Contains geometry-shading crash cases and cube-array filtering failures.
- **Dependencies:** Consumed by deqp-runner/result triage logic for expected-fail handling.
- **Integration role:** Keeps ASAN lane signal-focused by suppressing known issues.
- **Risks:** Very small list may go stale quickly; crash expectations can hide real regressions if root-cause scope broadens.
- **Study notes:** Good high-priority bug seeds because ASAN crashes are often memory-safety defects.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/softpipe-fails.txt`
- **Purpose:** Large expected-failure baseline for non-ASAN softpipe (dEQP, KHR-CTS, piglit, GLX/EGL paths).
- **Important symbols/config:**
  - Mixed namespaces: `dEQP-*`, `KHR-*`, `spec@...`, `glx@...`, plus explicit `Crash` entries.
  - Includes comment blocks annotating known X errors, CTS version uprevs, and newly introduced failure cohorts.
  - Dominant failure clusters:
    - Wide line/point rasterization and clipping.
    - Multisample/FBO completeness/blit behavior.
    - Texture filtering/wrap (especially 3D/cube-array, NPOT, format variants).
    - Derivative ops (`dfdx/dfdy/fwidth`) in MSAA contexts.
    - Transform feedback / geometry / cull-distance related conformance.
- **Dependencies:** Used by CI result filtering; tightly coupled to CTS/Piglit version and softpipe feature maturity.
- **Integration role:** Encodes current conformance debt so CI can detect *new* regressions rather than fail on known gaps.
- **Risks:** Extremely high maintenance cost; false confidence risk if over-broad expected-fail set absorbs regressions; comments indicate churn after test-suite uprevs.
- **Study notes:** Best analyzed by clustering failures by subsystem, not individual test names; prioritize Crash-marked and newly-added cohorts first.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/softpipe-flakes.txt`
- **Purpose:** Known flaky-test list to reduce CI noise.
- **Important symbols/config:**
  - Plain test identifiers, grouped by comments.
  - Noted themes: GLX multithreading races, intermittent crashes, runner-environment sensitivity (Google/Hetzner migration notes).
- **Dependencies:** Test runner’s flake-handling mechanism.
- **Integration role:** Separates nondeterministic failures from stable regressions.
- **Risks:** Overuse can normalize real bugs; environment-specific flakes may disappear/reappear with runner changes.
- **Study notes:** Threading-related flakes are prime candidates for deterministic repro harnesses and stress loops.

---

### `sources/graphics/mesa/src/gallium/drivers/softpipe/ci/softpipe-skips.txt`
- **Purpose:** Regex-based skip list for tests too slow, too memory-heavy, unreliable, or crashing in CI.
- **Important symbols/config:**
  - Header warning: non-comment lines are regex deletions from test lists.
  - Skips cover:
    - Consistent timeout tests.
    - High-memory piglit cases on shared runners.
    - Long-running shader/statistics tests.
    - Whole feature families (e.g., higher GLSL versions, tessellation-related buckets).
    - Specific crashers with issue reference (`mesa/-/issues/7610`).
- **Dependencies:** Runner pipeline that applies regex removals before execution.
- **Integration role:** Runtime-budget and stability control layer on top of suite definitions.
- **Risks:** Regex patterns can unintentionally over-match and reduce coverage; manual piglit skipping is coarse and can drift from actual capability.
- **Study notes:** Treat as performance/stability policy file; audit periodically to retire skips and tighten regex scope.

