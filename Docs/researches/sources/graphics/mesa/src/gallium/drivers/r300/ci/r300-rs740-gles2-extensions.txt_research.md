# Research: sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rs740-gles2-extensions.txt

Source group: `group-021098-1609e32eea3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/deqp-r300-piglit.toml`
- **Purpose:** Minimal CI suite definition to run Piglit GPU profile only.
- **Important symbols/configuration:** `[[piglit]]`, `piglit_folder="/piglit"`, `profile="gpu"`, `process_isolation=true`.
- **Dependencies:** Piglit runtime and whatever runner consumes this TOML schema.
- **Integration role:** Reused as a lightweight `DEQP_SUITE` for jobs that only need Piglit expectations (`fails/flakes/skips`) without dEQP blocks.
- **Risks:** No renderer/version/extension guard here; wrong GPU environment could still start and produce misleading results.
- **Study notes:** Useful baseline for isolating Piglit-only regressions from dEQP/CTS churn.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/deqp-r300-rs740.toml`
- **Purpose:** Full CI test recipe for RS740: GLES2 dEQP, GLES2 KHR-CTS, plus Piglit.
- **Important symbols/configuration:** `version_check="GL ES 2.0.*git"`, `renderer_check="RS740"`, `extensions_check="/install/r300-rs740-gles2-extensions.txt"`, common hidden pbuffer args (`256x256`, `rgba8888d24s8ms0`).
- **Dependencies:** dEQP GLES modules, Khronos GL CTS binary, mustpass lists, extension snapshot file, Piglit.
- **Integration role:** Hardware-specific validation gate for RS740; combines conformance + regression workloads.
- **Risks:** Extension snapshot drift can fail jobs even without functional regressions; fixed pbuffer config may hide window-system-specific issues.
- **Study notes:** Compare this against RV380 TOML for near-identical structure and shared failure taxonomy.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/deqp-r300-rv380.toml`
- **Purpose:** RV380 (renderer string checked as `RV370`) GLES2 + KHR-CTS pipeline definition.
- **Important symbols/configuration:** Same deqp args as RS740, `renderer_check="RV370"`, `extensions_check="/install/r300-rv380-gles2-extensions.txt"`.
- **Dependencies:** Same test binaries/caselists as RS740, but RV380-specific extension manifest.
- **Integration role:** Core conformance lane for RV380-family hardware.
- **Risks:** Renderer check uses RV370 label, so hardware naming assumptions are brittle if driver stringing changes.
- **Study notes:** No Piglit block here; Piglit is invoked via separate suite/job wiring (`deqp-r300-piglit.toml` in CI YAML).

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/deqp-r300-rv410.toml`
- **Purpose:** RV410 suite with GLES2, KHR-CTS, EGL, and Piglit.
- **Important symbols/configuration:** Adds third `[[deqp]]` block for `/deqp-gles/modules/egl/deqp-egl-x11`; `renderer_check="RV410"` and RV410 extension snapshot.
- **Dependencies:** dEQP GLES2 + EGL modules, CTS GL module, EGL mustpass file, Piglit.
- **Integration role:** Broader coverage lane (includes EGL behavior) versus RV380/RS740 which skip EGL block.
- **Risks:** X11 EGL module dependency introduces extra environment fragility beyond surfaceless/pbuffer GLES tests.
- **Study notes:** This file is the only suite here explicitly testing EGL main mustpass in addition to GLES2.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/deqp-r300-rv530.toml`
- **Purpose:** RV530 GLES2 + KHR-CTS test definition.
- **Important symbols/configuration:** `renderer_check="RV530"`, RV530 extension manifest path, shared hidden pbuffer args.
- **Dependencies:** Same dEQP/CTS artifacts as other suites; no Piglit/EGL block in this file.
- **Integration role:** Conformance lane for R500-class RV530 via CI job mapping.
- **Risks:** Lacks in-file Piglit coverage; relies on separate job config to include Piglit expectations.
- **Study notes:** Good contrast point to RV410 for understanding when EGL/Piglit are embedded vs externally composed.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/gitlab-ci-inc.yml`
- **Purpose:** Reusable rule templates controlling when r300 jobs appear and whether they are manual.
- **Important symbols/configuration:** `.r300-rules`, `.r300-manual-rules`, YAML anchor `&r300_file_list` including driver/compiler/winsys and CI expectation files.
- **Dependencies:** Shared GitLab templates (`.test`, `.ondracka-farm-*`, `.gl-*`), variable expansion (`$DEQP_SUITE`, `$GPU_VERSION`).
- **Integration role:** Change-based trigger scoping; ensures r300 jobs run only when relevant paths are touched.
- **Risks:** Path-based gating can miss regressions caused by cross-component changes outside listed paths.
- **Study notes:** Anchor list is central maintenance point; adding new expectation artifact types requires updating this list.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/gitlab-ci.yml`
- **Purpose:** Concrete r300 job matrix for Ondracka farm hardware (RV530, RV380, RV410, RS740), with normal and ASAN variants.
- **Important symbols/configuration:** `.ondracka-generic` boot2container initramfs URLs and `modules_load=radeon`; DUT tags via `CI_TRON_DUT_SETUP_TAGS`; suite selection through `DEQP_SUITE`/`GPU_VERSION`; Piglit jobs use `PIGLIT_PLATFORM=gbm` and `HWCI_START_WESTON=1`.
- **Dependencies:** Included rule file, shared CI templates (`.ci-tron-*`, `.test-piglit`), farm labeling.
- **Integration role:** Binds suite TOMLs + fail/flake/skip manifests to real hardware runners.
- **Risks:** Many jobs are manual (`-manual` templates), so regressions can slip if not regularly invoked; URL/version coupling to `$B2C_VERSION` can break infra suddenly.
- **Study notes:** RV380/RV530 Piglit jobs intentionally use `DEQP_SUITE: r300-piglit` while GPU-specific expectation files are still selected via `GPU_VERSION`.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rs740-fails.txt`
- **Purpose:** Expected-failure baseline for RS740 across dEQP/CTS and Piglit.
- **Important symbols/configuration:** `testname,Fail/Timeout` format; heavy pattern clusters in shader precision/conversions, cube/3D texture filtering, uniform API, depth-texture sampling, GLX/EGL and multisample/FBO behavior.
- **Dependencies:** Consumed by deqp-runner/piglit orchestration in CI using `GPU_VERSION`.
- **Integration role:** Stabilizes CI signal by quarantining known-bad tests.
- **Risks:** Very large list can mask new regressions if failures map onto already broad patterns; comments indicate some entries are CI-only non-reproducible.
- **Study notes:** Comments document root-cause classes (HW limits, known bugs, issue links, piglit bug notes) and are valuable triage metadata, not just noise.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rs740-flakes.txt`
- **Purpose:** Known intermittent tests for RS740.
- **Important symbols/configuration:** Plain test IDs (no status suffix), includes GLSL frontfacing tests and fragment-op random/basic_shader cases.
- **Dependencies:** Same runner plumbing as fails list.
- **Integration role:** Separates nondeterministic failures from deterministic expected failures.
- **Risks:** Flake lists can grow and hide instability trends; some flakes overlap domains already in fails, complicating ownership.
- **Study notes:** First comment ties key flakes to uninitialized FS reads and a Mesa issue reference, suggesting compiler/backend nondeterminism focus.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rs740-gles2-extensions.txt`
- **Purpose:** Snapshot of expected GLES2 extension string set for RS740.
- **Important symbols/configuration:** Mix of `GL_EXT`, `GL_OES`, `GL_KHR`, `GL_NV`, and compressed texture families (S3TC/ASTC, etc.).
- **Dependencies:** Used by `extensions_check` in RS740 suite TOML.
- **Integration role:** Capability guard to detect accidental extension exposure/removal.
- **Risks:** Extension lists are brittle to intentional driver feature toggles and CTS/runtime differences.
- **Study notes:** Compare with RV380 extension list: appears identical in this dataset, implying shared capability profile for these two targets.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rs740-skips.txt`
- **Purpose:** Skiplist for RS740 tests expected to time out or unavailable.
- **Important symbols/configuration:** Wildcard skips for `KHR-GLES2.texture_3d.*linear_mipmap_linear` and one explicit missing-test workaround with issue link.
- **Dependencies:** Test runner pattern matching.
- **Integration role:** Prevents CI stalls/fail noise from pathological timeout cases.
- **Risks:** Wildcards may hide future fixes if not periodically audited.
- **Study notes:** Timeout patterns directly match dominant 3D texture timeout block seen in fails list.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv380-fails.txt`
- **Purpose:** Expected-failure baseline for RV380 (RV370 renderer lineage), combining dEQP/CTS and Piglit.
- **Important symbols/configuration:** Large deterministic fail inventory with annotated causes: HW limits (loop iterations, edgeflag), missing polygon stipple, precision regressions, NaN behavior, wrap-mode limits, and pending-MR references.
- **Dependencies:** CI runner fail expectation ingestion keyed by `GPU_VERSION`.
- **Integration role:** Primary noise filter for RV380 test lane.
- **Risks:** Massive list increases false-negative risk for regressions in same namespaces; comments show multiple causes mixed together (true HW limit vs software bug vs pending fix).
- **Study notes:** This file has richer rationale comments than RS740; it can be used as a knowledge base for classifying failures by “fixable vs architectural limit”.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv380-flakes.txt`
- **Purpose:** Intermittent-failure tracker for RV380.
- **Important symbols/configuration:** Mix of dEQP texture/fragment tests, GLSL frontfacing tests, max-varyings, and GLX threading/buffer-age tests.
- **Dependencies:** Runner flake handling.
- **Integration role:** Keeps flaky tests from hard-failing CI while preserving visibility.
- **Risks:** Includes `glx-visuals-stencil` and similar infra-sensitive tests that may indicate environment nondeterminism rather than driver logic alone.
- **Study notes:** Overlap with RS740 flakes suggests shared instability hotspots in GLSL frontfacing and GLX paths.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv380-gles2-extensions.txt`
- **Purpose:** Expected GLES2 extension set for RV380.
- **Important symbols/configuration:** Same family breadth as RS740 list (EXT/OES/KHR/NV plus ASTC/S3TC related entries).
- **Dependencies:** Referenced by RV380 TOML `extensions_check`.
- **Integration role:** Capability regression guard for RV380 jobs.
- **Risks:** If capability reporting diverges by kernel/firmware/runtime, extension check may become noisy.
- **Study notes:** Textually matches RS740 extension snapshot in this work item, indicating common exposed GLES2 feature envelope.

### FILE: `sources/graphics/mesa/src/gallium/drivers/r300/ci/r300-rv380-skips.txt`
- **Purpose:** Timeout-focused skip patterns for RV380.
- **Important symbols/configuration:** Two wildcard lines for `KHR-GLES2.texture_3d.filtering.*linear_mipmap_linear` combinations and sizes.
- **Dependencies:** Runner wildcard skip support.
- **Integration role:** Cuts expensive timeout-heavy CTS coverage to keep CI runtime bounded.
- **Risks:** Broad pattern skips reduce visibility into incremental progress in 3D texture filtering.
- **Study notes:** Narrower than RS740 skiplist (no “missing test” entry), suggesting slightly cleaner runner compatibility on RV380.

