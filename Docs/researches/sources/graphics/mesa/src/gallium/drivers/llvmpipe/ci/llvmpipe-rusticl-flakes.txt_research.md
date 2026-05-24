# Research: sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-rusticl-flakes.txt

Source group: `group-021070-1891e5d8c779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/deqp-android-llvmpipe.toml`
- **Purpose:** Android-specific dEQP EGL run for llvmpipe (`deqp-egl-android`, `egl-main.txt`).
- **Key config:** Fixed 256x256 pbuffer, `rgba8888d24s8ms0`, hidden visibility.
- **Dependencies:** Android test image must provide `/data/deqp/*`; consumed by Mesa CI dEQP runner.
- **Integration role:** Minimal Android smoke/conformance gate for EGL behavior under software rasterization.
- **Risks / study notes:** Pbuffer-only + hidden mode may miss surface/compositor issues; only EGL caselist here (no GLES suites).

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/deqp-llvmpipe-asan.toml`
- **Purpose:** ASan-instrumented GLES 3.1 dEQP run on llvmpipe.
- **Key symbols:** `version_check = "GL ES 3.2.*git"`, `renderer_check = "llvmpipe"`, `[deqp.env] LD_PRELOAD=libasan.so.8`.
- **Dependencies:** ASan runtime ABI (`libasan.so.8`), gles31 module, mustpass list.
- **Integration role:** Memory-safety-focused CI lane; catches issues not visible in normal correctness runs.
- **Risks / study notes:** Hardcoded ASan soname can break on toolchain bump; scope is GLES31-only so memory bugs in other paths may escape.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/deqp-llvmpipe-rusticl.toml`
- **Purpose:** Piglit OpenCL (`profile = "cl"`) run for Rusticl on llvmpipe.
- **Key config:** `process_isolation = true`, `timeout = 120.0`, `RUSTICL_ENABLE = "llvmpipe"`.
- **Dependencies:** Piglit tree at `/piglit`; Rusticl OpenCL target built/enabled.
- **Integration role:** OpenCL conformance/regression coverage for software backend.
- **Risks / study notes:** Single timeout/value may be brittle on slow runners; process isolation improves fault containment but increases overhead.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/deqp-llvmpipe.toml`
- **Purpose:** Main llvmpipe CI test manifest spanning GLES2/3/3.1, KHR-CTS GLES+GL, EGL X11/Wayland, and piglit quick.
- **Key symbols/config:** Multiple `[[deqp]]` stanzas with uniform pbuffer args; `version_check`/`renderer_check`; `prefix = "x11-"|"wayland-"`; GLES3.1 block sets `NIR_DEBUG="clone,serialize"`.
- **Dependencies:** dEQP/CTS module binaries and mustpass lists under `/deqp-gles` and `/deqp-gl`; piglit folder.
- **Integration role:** Core graphics validation matrix for llvmpipe across APIs and window systems.
- **Risks / study notes:** Repeated arg blocks are easy to drift; NIR debug mode increases runtime (~30% comment) and can mask perf expectations.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/gitlab-ci-inc.yml`
- **Purpose:** Reusable GitLab CI templates/rules for llvmpipe jobs.
- **Key symbols:** `.llvmpipe-rules`, `.llvmpipe-manual-rules`, `.llvmpipe-cl-rules`, `.llvmpipe-rusticl-rules`, `.llvmpipe-test`, `.llvmpipe-piglit-cl`, `.llvmpipe-deqp-test`.
- **Dependencies:** Cross-file rule references (`.test`, `.gl-rules`, `.gallium-core-rules`, `.rusticl-rules`, etc.) from global CI config.
- **Integration role:** Controls trigger scope via `changes:` lists and sets shared vars (`LIBGL_ALWAYS_SOFTWARE`, `GALLIUM_DRIVER=llvmpipe`, `GPU_VERSION`, `GALLIVM_PERF=nopt`).
- **Risks / study notes:** Comment notes `.llvmpipe-cl-rules` is a stale copy of `.core-rules`; rule skew can cause under-triggering or over-triggering.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/gitlab-ci.yml`
- **Purpose:** Concrete llvmpipe job definitions using templates from `gitlab-ci-inc.yml`.
- **Key jobs:** `llvmpipe-piglit-rusticl`, `llvmpipe-traces`, `llvmpipe`, `llvmpipe-full` (manual/full fraction), `llvmpipe-deqp-asan`, `.android-llvmpipe`.
- **Dependencies:** Build/test jobs in `needs:` (e.g., `debian-x86_64`, `debian/x86_64_test-gl`, ASan build), Weston's setup script, `deqp-runner.sh`.
- **Integration role:** Orchestrates regular vs exhaustive vs sanitizer vs traces vs Android software-renderer coverage.
- **Risks / study notes:** Fraction-based sampling (`DEQP_FRACTION`) trades coverage for runtime; optional needs can hide broken prerequisites until specific pipelines.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-asan-fails.txt`
- **Purpose:** Expected-fail allowlist for llvmpipe ASan lane.
- **Current state:** Empty.
- **Integration role:** Implies ASan job currently expects zero known failures in this suppressions file.
- **Risks / study notes:** Good strictness, but any persistent ASan issue will fail pipeline until triaged/added elsewhere.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-fails.txt`
- **Purpose:** Known deterministic failures/crashes for default llvmpipe runs (dEQP, KHR-CTS, piglit, GLX/EGL/spec tests).
- **Important content:** Mix of `Fail` and `Crash`; includes contextual comments (MIT-SHM `BadDrawable`, Debian bookworm specifics, explicit regression window, linked pipeline ID).
- **Dependencies:** Test name taxonomy from dEQP/piglit runners (`x11-`, `glx@`, `spec@`, `KHR-*`).
- **Integration role:** Baselines CI so known issues are tracked without red pipelines.
- **Risks / study notes:** Large list can normalize real regressions; comments are valuable provenance and should be kept current with fixes/retests.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-flakes.txt`
- **Purpose:** Flaky-test quarantine list for llvmpipe.
- **Important content:** Includes assertion-related flakes, wildcard patterns, X11/Wayland variants, and migration-era instability notes.
- **Dependencies:** Runner must interpret patterns and map to test IDs.
- **Integration role:** Stabilizes signal/noise for merge gating by suppressing nondeterministic failures.
- **Risks / study notes:** Wildcards (e.g., `random.*copytex.*image`) may hide new distinct failures; periodic de-flaking review is necessary.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-rusticl-fails.txt`
- **Purpose:** Known failures for Rusticl+llvmpipe OpenCL piglit profile.
- **Important content:** API conformance mismatches (`clBuildProgram`, `clSetKernelArg`, etc.), numeric correctness issues, resource/environment constraints, unresolved symbol case.
- **Dependencies:** Piglit OpenCL tests and Rusticl runtime behavior.
- **Integration role:** Separates known Rusticl gaps from regressions in CI.
- **Risks / study notes:** Mix of spec-version expectation mismatches and real defects; each entry should track whether issue is test expectation, environment, or implementation bug.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-rusticl-flakes.txt`
- **Purpose:** Flake quarantine for Rusticl OpenCL tests.
- **Important content:** Memory-corruption-style symptoms (`corrupted size`, `malloc_consolidate`) with valgrind snippet for `program@execute@bswap`.
- **Integration role:** Keeps CI pass rate manageable while preserving breadcrumbs for hard-to-repro bugs.
- **Risks / study notes:** These look high severity (possible heap corruption), not just timing flakes; should be prioritized despite quarantine.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-rusticl-skips.txt`
- **Purpose:** Hard skip list for Rusticl lane.
- **Important content:** One timeout-prone generated sincos builtin test.
- **Integration role:** Removes known timeout outlier from normal CI budget.
- **Risks / study notes:** Single skip is manageable, but timeout root cause remains unvalidated for that path.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/llvmpipe-skips.txt`
- **Purpose:** Skip list for non-actionable/too-slow/unreliable llvmpipe tests.
- **Important content:** Timeouts, memory-heavy piglit tests, broken test note, scheduling-sensitive timer queries, LLVM-upgrade timeout regressions.
- **Integration role:** Enforces runtime budget on shared runners and avoids chronic false negatives.
- **Risks / study notes:** Skipped tests reduce coverage in historically problematic areas (robustness, timers, blending formats); revisit when infra/runtime improves.

### `sources/graphics/mesa/src/gallium/drivers/llvmpipe/ci/traces-llvmpipe.toml`
- **Purpose:** Trace replay conformance/perf-stability manifest for llvmpipe with golden checksums.
- **Key symbols/config:** `[traces_db].download_url` S3 source; many `[[traces]]` entries with per-device checksum; occasional `nonloopable = true`; rich inline exclusions/comments.
- **Dependencies:** Tracie/trace-runner infra, downloadable trace corpus, deterministic replay output for llvmpipe.
- **Integration role:** Complements synthetic tests with real-app workload snapshots (bgfx, gputest, paraview, valve, supertuxkart, etc.).
- **Risks / study notes:** Determinism sensitivity (timeouts/checksum drift) can cause churn; comments indicate explicit tradeoffs around 60s timeout ceiling and unsupported GL 4.6 traces.

