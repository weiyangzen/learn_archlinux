# Research: sources/graphics/mesa/src/gallium/drivers/svga/ci/deqp-vmware-vmx-piglit.toml

Source group: `group-021147-f8669c49783e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/deqp-vmware-vmx-piglit.toml`
- **Purpose:** Defines the Piglit suite config used by the SVGA VMware VMX CI run (`DEQP_SUITE=vmware-vmx-piglit` in CI).
- **Important symbols/config:** `piglit_folder="/piglit"`, `profile="gpu"`, `process_isolation=true`, `PIGLIT_PLATFORM="mixed_glx_egl"`.
- **Dependencies:** Piglit runtime in `/piglit`; harness that loads deqp-style suite TOML; GLX+EGL-capable test environment.
- **Integration role:** Connects CI job selection to concrete Piglit invocation behavior for SVGA.
- **Risks:** Mixed GLX/EGL and process isolation can expose environment/process-setup fragility; hardcoded `/piglit` path is infra-sensitive.
- **Study notes:** Verify how this suite pulls in `svga-fails.txt`/`svga-flakes.txt`/`svga-skips.txt` in the shared Piglit wrapper.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/gitlab-ci-inc.yml`
- **Purpose:** Centralizes VMware SVGA CI rule logic for automatic and manual/nightly pipelines.
- **Important symbols/config:** `.vmware-rules`, `.vmware-manual-rules`, `&vmware_file_list` anchor, `changes:` trigger set.
- **Dependencies:** Shared rule blocks (`.test`, `.vmware-farm-rules`, `.gl-rules`, manual variants) from broader Mesa CI config.
- **Integration role:** Gatekeeper for when SVGA jobs appear, especially on changes under `svga`, `winsys/svga`, `nir`, `draw`, and `util`.
- **Risks:** `src/util/**/*` and `nir` paths are broad, so unrelated changes may still fan out CI load; missing critical paths would under-trigger.
- **Study notes:** The split between auto and manual rules suggests cost control for VMware farm capacity.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/gitlab-ci.yml`
- **Purpose:** Declares VMware-specific jobs and binds them to shared Mesa CI templates/rules.
- **Important symbols/config:**  
  - `.vmware-qemu-traces:x86_64` (nightly/manual trace replay) with `PIGLIT_TRACES_FILE=traces-vmware.yml`, `PIGLIT_REPLAY_DEVICE_NAME=gl-vmware-llvmpipe`.  
  - `vmware-vmx-piglit:x86_64` (main SVGA Piglit) with `GALLIUM_DRIVER=svga`, `DEQP_SUITE=vmware-vmx-piglit`, `parallel=4`, `FDO_CI_CONCURRENT=2`.
- **Dependencies:** Included `gitlab-ci-inc.yml`; base templates (`.lava-x86_64-test-gl`, `.test-piglit`, `.lava-x86_64-piglit-traces`); VMware farm/LAVA infra.
- **Integration role:** Primary execution layer for SVGA functional tests and trace regression checks.
- **Risks:** High parallelism plus farm concurrency can produce contention/noise; empty `FDO_HTTP_CACHE_URI` may hurt reproducibility/perf.
- **Study notes:** Two complementary signals exist: Piglit conformance vs trace-image checksum stability.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/svga-fails.txt`
- **Purpose:** Baseline expected hard failures/crashes for SVGA Piglit so CI can detect *new* regressions.
- **Important symbols/config:** Line format is `test-id,status`; statuses include mostly `Fail`, with some `Crash`; comment blocks mark context changes (e.g., “uprev Piglit in Mesa”).
- **Dependencies:** Piglit result names must match exactly; consumed by Piglit expectation/filter logic in CI harness.
- **Integration role:** Large compatibility mask for known SVGA gaps (legacy GL, border color paths, copy-image formats, sample shading, image load/store, tessellation, texture view, EGL extensions).
- **Risks:** Very broad fail list can hide real improvements/regressions if not pruned; duplicated/forked expectation blocks after Piglit uprev can drift.
- **Study notes:** Prioritize clustering by subsystem for maintenance: `texwrap bordercolor`, `arb_shader_image_load_store`, `arb_tessellation_shader`, `arb_texture_view`, `copy_image`, `stencil/depth blits`.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/svga-flakes.txt`
- **Purpose:** Tracks nondeterministic tests (intermittent pass/fail) separately from deterministic failures.
- **Important symbols/config:** Plain test IDs only (no explicit status); section comments for event-based additions (“uprev Piglit”, “weston with no xwayland decor”).
- **Dependencies:** Piglit flake-handling in CI tooling; stable test naming.
- **Integration role:** Prevents pipeline noise from known unstable cases while preserving visibility of true regressions.
- **Risks:** Overuse can downgrade signal quality; environment-specific flakes may persist if root cause is never isolated.
- **Study notes:** Entries overlap with fragile domains seen in fails (`tessellation`, `texture_view`, `query/timer`, `shader_image_load_store`), indicating systemic stability issues.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/svga-skips.txt`
- **Purpose:** Hard skip list for tests with severe issues (timeouts, crashes, asserts, OOM, low-frequency infra-breakers).
- **Important symbols/config:** Commented rationale per cluster (timeouts, malformed vertex declaration assert, intermittent OOM, specific extension crash sets).
- **Dependencies:** CI harness skip parser; exact Piglit test naming.
- **Integration role:** Keeps SVGA jobs runnable by excluding tests that currently block throughput or reliability.
- **Risks:** Skips create blind spots larger than fails/flakes because no runtime signal is collected; stale skips can hide fixed behavior.
- **Study notes:** Good candidate for periodic “unskip audit” with bounded retries on nightly infrastructure.

### `sources/graphics/mesa/src/gallium/drivers/svga/ci/traces-vmware.yml`
- **Purpose:** Defines trace-replay corpus and golden expectations for VMware llvmpipe trace CI.
- **Important symbols/config:**  
  - `traces-db.download-url` points to Mesa public trace bucket.  
  - Per-trace expectations under `gl-vmware-llvmpipe` with `checksum` or `label` metadata (`skip`, `slow`, `broken`, `unsupported`) and optional diagnostic `text`.
- **Dependencies:** Trace replay pipeline (`PIGLIT_TRACES_FILE` in CI), external trace storage, stable replay determinism for checksums.
- **Integration role:** Complements Piglit by catching rendering regressions on real app workloads (bgfx, paraview, blender, games).
- **Risks:** Checksum sensitivity to nondeterminism/driver drift; external download availability; label-based skips can accumulate and reduce coverage.
- **Study notes:** Blender and some game traces are explicitly non-passing categories; these labels are key when interpreting nightly failures.

