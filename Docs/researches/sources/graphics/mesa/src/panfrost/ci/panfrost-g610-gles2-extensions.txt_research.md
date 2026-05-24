# Research: sources/graphics/mesa/src/panfrost/ci/panfrost-g610-gles2-extensions.txt

Source group: `group-021714-9759fc7155f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g52-piglit.toml`
- **Purpose:** Piglit CI suite for Mali-G52 GL path, plus an AFBC-P smoke variant.
- **Key config:** Two `[[piglit]]` jobs on `quick_gl`; `process_isolation=true`; AFBC run filters `spec@.*texture`, prefixes results with `afbcp-`, sets `PAN_MESA_DEBUG=forcepack`.
- **Dependencies / integration:** Requires `/piglit`; consumed via `DEQP_SUITE=panfrost-g52-piglit` in CI job wiring.
- **Risks:** AFBC smoke coverage is texture-focused only; behavior changes in non-texture paths may be missed.
- **Study notes:** `process_isolation` mitigates cross-test contamination, important for known crashy Piglit tests.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g52-vk.toml`
- **Purpose:** Vulkan CTS run definition for G52/panvk.
- **Key config:** `deqp-vk` binary, `vk-main.txt`, `renderer_check="Mali-G52"`, `tests_per_group=10000`.
- **Dependencies / integration:** Needs Vulkan CTS tree at `/deqp-vk`; matched by `DEQP_SUITE=panfrost-g52-vk`.
- **Risks:** Large `tests_per_group` can amplify timeout/OOM sensitivity depending on external concurrency settings.
- **Study notes:** No explicit env flags here; stability tuning lives mostly in GitLab job variables/skips.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g52.toml`
- **Purpose:** Main GLES/GL CTS matrix for G52, including smoke variants for spilling and AFBC-P.
- **Key config:** GLES2/3/31 + KHR GLCTS lists; fixed pbuffer args (`256x256`, hidden, `rgba8888d24s8ms0`); identity checks (`version_check`, `renderer_check`, `extensions_check`); smoke jobs use `prefix` (`spill-`, `afbcp-`), `fraction=2`, targeted `include` regex; env toggles `BIFROST_MESA_DEBUG=spill` and `PAN_MESA_DEBUG=forcepack`.
- **Dependencies / integration:** Depends on `/deqp-gles` modules and extension manifest file; tied to `DEQP_SUITE=panfrost-g52`.
- **Risks:** `fraction=2` only samples smoke subsets; regressions outside included patterns can slip.
- **Study notes:** This file is the core baseline for G52 GL conformance expectations and debug-mode sanity checks.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g57-piglit.toml`
- **Purpose:** Piglit GL suite for G57 with AFBC-P smoke path.
- **Key config:** Same structure as G52 Piglit: `quick_gl`, `process_isolation`, AFBC texture-filtered run with `PAN_MESA_DEBUG=forcepack`.
- **Dependencies / integration:** `/piglit`; selected by `DEQP_SUITE=panfrost-g57-piglit`.
- **Risks:** Narrow AFBC include scope.
- **Study notes:** Near-clone of G52 Piglit definition; differences mainly live in per-GPU expectations files.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g57.toml`
- **Purpose:** Main GLES/GL CTS for G57 with spill/AFBC smoke checks.
- **Key config:** Same run structure as G52; `renderer_check="Mali-G57"` and G57 extension baseline; spill and AFBC smoke sub-runs.
- **Dependencies / integration:** `/deqp-gles` + `/install/panfrost-g57-gles2-extensions.txt`; `DEQP_SUITE=panfrost-g57`.
- **Risks:** Debug-mode smoke tests are partial and can diverge from full-suite behavior.
- **Study notes:** Strongly parallel to G52 config, enabling cross-GPU comparison of expectation deltas.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g610-piglit.toml`
- **Purpose:** Piglit GL suite for G610 (Valhall/panthor era), including AFBC-P smoke.
- **Key config:** Uses heavier `profile="gpu"`; sets `PIGLIT_NO_WINDOW=1`; AFBC smoke run adds `PAN_MESA_DEBUG=forcepack` and `afbcp-` prefix.
- **Dependencies / integration:** `/piglit`; activated by `DEQP_SUITE=panfrost-g610-piglit`.
- **Risks:** Headless mode (`NO_WINDOW`) may not exercise window-system-specific behavior.
- **Study notes:** Compared with G52/G57, this suite is tuned for broader GPU profile coverage.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g610-vk-asan.toml`
- **Purpose:** Vulkan CTS definition for ASan-instrumented G610 runs.
- **Key config:** Same CTS list as normal VK, with `prefix="asan-"`, `renderer_check="Mali-G610"`, `tests_per_group=10000`.
- **Dependencies / integration:** Used by ASan Vulkan CI job (`DEQP_SUITE=panfrost-g610-vk-asan`).
- **Risks:** ASan overhead raises memory/time pressure; requires tighter concurrency controls elsewhere.
- **Study notes:** Prefixing separates ASan expectations from normal VK expectations in shared fail files.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g610-vk.toml`
- **Purpose:** Standard Vulkan CTS configuration for G610.
- **Key config:** `vk-main.txt`, `renderer_check="Mali-G610"`, `tests_per_group=10000`.
- **Dependencies / integration:** `/deqp-vk`; linked to `DEQP_SUITE=panfrost-g610-vk`.
- **Risks:** Group sizing plus high pipeline complexity can interact badly with CI parallel width.
- **Study notes:** Minimal suite file; most behavior shaping is done in CI variables/skips.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g610.toml`
- **Purpose:** Main GLES/GL CTS for G610 with spill and AFBC smoke variants.
- **Key config:** Same structure as G52/G57; `renderer_check="Mali-G610"` and G610 extension baseline; spill (`BIFROST_MESA_DEBUG=spill`) and AFBC (`PAN_MESA_DEBUG=forcepack`) smoke jobs.
- **Dependencies / integration:** `/deqp-gles`, extension snapshot file, and CI suite selection.
- **Risks:** Uses Bifrost debug flag on a Valhall-targeted suite; semantics depend on driver internals remaining compatible.
- **Study notes:** Shared template eases maintenance but can hide architecture-specific tuning gaps.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g72.toml`
- **Purpose:** Core GLES/GL suite for G72 without extra smoke sub-runs.
- **Key config:** GLES2/3/31 + GLCTS KHR lists; identity checks (`GL ES 3.1.*git`, `Mali-G72`, extensions file).
- **Dependencies / integration:** `/deqp-gles` and `panfrost-g72-gles2-extensions.txt`.
- **Risks:** No spill/AFBC smoke lanes means less targeted debug coverage than newer suites.
- **Study notes:** Cleaner baseline for stability; fewer special modes to diagnose.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-g925-vk.toml`
- **Purpose:** Vulkan CTS suite for latest-class G925 job (renderer string checks `Mali-G725`).
- **Key config:** `vk-main.txt`, `renderer_check="Mali-G725"`, `tests_per_group=10000`.
- **Dependencies / integration:** Used by `panfrost-g925-vk` CI job.
- **Risks:** Name mismatch (`g925` file vs `G725` renderer) is intentional but easy to misread during maintenance.
- **Study notes:** Track mapping carefully when correlating job names with hardware generations.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-t720.toml`
- **Purpose:** Minimal GLES2-only suite for older Midgard T720.
- **Key config:** Single GLES2 list; `version_check="GL ES 2.0.*git"`, `renderer_check="Mali-T720"`, extension snapshot.
- **Dependencies / integration:** Legacy board job with manual/nightly-oriented scheduling.
- **Risks:** Narrow coverage by design; GLES3+ regressions are out of scope.
- **Study notes:** Represents EOL-constrained hardware validation footprint.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-t760.toml`
- **Purpose:** GLES2/3/31 coverage for T760.
- **Key config:** Common pbuffer args; renderer/version/extension checks on GLES2 entry.
- **Dependencies / integration:** Used by arm32 T760 CI jobs.
- **Risks:** Older hardware and arm32 environment likely increase runtime variance and timeout risk.
- **Study notes:** No GLCTS KHR block here, so scope is narrower than Bifrost/Valhall configs.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-t860-cl.toml`
- **Purpose:** Piglit OpenCL profile for T860 via Rusticl.
- **Key config:** `profile="cl"`, `process_isolation=true`, env `RUSTICL_ENABLE=panfrost`.
- **Dependencies / integration:** Requires Piglit CL tests and Rusticl enablement; job sets `DEQP_SUITE=panfrost-t860-cl`.
- **Risks:** Rusticl path may have different maturity than GL path; coverage depends on Piglit CL profile depth.
- **Study notes:** Explicitly isolates CL testing from GLES suites.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-t860-egl.toml`
- **Purpose:** EGL conformance coverage for T860 across Wayland and X11.
- **Key config:** Two `[[deqp]]` entries (`deqp-egl-wayland`, `deqp-egl-x11`) with `wayland-` / `x11-` prefixes.
- **Dependencies / integration:** Needs EGL CTS modules and compositor/window-system startup in CI (`HWCI_START_WESTON` from job side).
- **Risks:** Platform-specific failures can be masked if only one backend is healthy.
- **Study notes:** Prefixes are critical for per-platform expectation triage.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panfrost-t860.toml`
- **Purpose:** Main GLES suite for T860.
- **Key config:** GLES2/3/31; GLES2 entry has identity checks; GLES31 entry uses `fraction=4` (subset sampling).
- **Dependencies / integration:** `/deqp-gles` + T860 extension manifest.
- **Risks:** `fraction=4` reduces GLES31 coverage depth to control runtime.
- **Study notes:** Balanced suite for constrained hardware: broad API span with sampling tradeoff.

### `sources/graphics/mesa/src/panfrost/ci/deqp-panvk-angle.toml`
- **Purpose:** ANGLE-on-panvk GLES testing matrix, including multisample-specific runs.
- **Key config:** GLES2/3/31 + GLCTS KHR with `prefix="angle-"`; `renderer_check="ANGLE.*Mali"`; multisample suites switch config to `rgba8888d24s8ms4` and `angle-multisample-` prefix.
- **Dependencies / integration:** Requires ANGLE test plumbing (`.test-angle` job extension) and panvk backend.
- **Risks:** Explicit note hints unsupported config paths (e.g., 565/no-depth/no-stencil on X11); expectation drift likely after ANGLE/VKCTS updates.
- **Study notes:** Good example of layered stack testing (GLES frontend over Vulkan backend).

### `sources/graphics/mesa/src/panfrost/ci/gitlab-ci-inc.yml`
- **Purpose:** Shared CI rule anchors, board templates, and common variable presets for Panfrost/PanVK jobs.
- **Key config/symbols:** Rule groups (`.panfrost-*-rules`), change-detection anchors (`&panfrost_common_file_list`, etc.), test presets (`.panfrost-test`, `.panfrost-traces`), and LAVA board variable blocks per device/GPU.
- **Dependencies / integration:** Included by `gitlab-ci.yml`; relies on top-level shared templates (`.lava-arm*`, `.test`, `.gl-rules`, `.vulkan-rules`).
- **Risks:** Rule complexity/anchors can cause accidental non-triggering or over-triggering; kernel tags are board-specific and occasionally pinned for known issues.
- **Study notes:** This file defines trigger policy and hardware mapping; suite TOMLs only define test content.

### `sources/graphics/mesa/src/panfrost/ci/gitlab-ci.yml`
- **Purpose:** Concrete Panfrost/PanVK job matrix (GL/VK/Piglit/Traces/ASan/ANGLE) using shared includes.
- **Key config/symbols:** Job-level `extends`, `parallel`, `DEQP_SUITE`, `DRIVER_NAME`, `PANVK_DEBUG`, concurrency knobs (`FDO_CI_CONCURRENT`), manual-vs-auto rules, and board selection.
- **Dependencies / integration:** Pulls rule/device definitions from `gitlab-ci-inc.yml`; binds each job to a suite TOML and expectations files by naming convention.
- **Risks:** High coupling between job vars and suite/expectation names; misaligned `DEQP_SUITE` or concurrency can silently degrade signal quality.
- **Study notes:** Comments document empirical tuning (OOMs, Weston asserts, kernel issues), valuable for future CI regressions.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g52-fails.txt`
- **Purpose:** Known deterministic failure/crash expectations for G52 across Piglit and Vulkan CTS.
- **Key contents:** Large clusters in transform feedback, legacy GL fixed-function behaviors, texture LOD/rectangle paths, ASTC precision, many `afbcp-` mirrored failures, extensive VK WSI direct_drm crash set.
- **Dependencies / integration:** Consumed by deqp-runner expectation handling for G52 jobs (GL, Piglit, VK variants).
- **Risks:** Very large list can mask real regressions if stale; mixed root causes (driver bugs, CTS bugs, platform limits) complicate cleanup.
- **Study notes:** Inline comments mark provenance (uprevs, known CTS bugs, MR regressions), useful for prioritizing debt reduction.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g52-flakes.txt`
- **Purpose:** Intermittent failures/timeouts catalog for G52.
- **Key contents:** GLX/Piglit sporadics, AFBC-prefixed sporadics, VK pipeline barrier timeouts, simulate_oom WSI instability, version-uprev-induced flakes.
- **Dependencies / integration:** Used to classify non-deterministic failures separately from hard fails.
- **Risks:** Over-broad wildcard patterns (e.g., `dEQP-VK.wsi.*.swapchain.simulate_oom.*`) can hide new real failures in same family.
- **Study notes:** Comments include first-seen dates and hardware-specific intermittency, aiding triage reproducibility.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g52-gles2-extensions.txt`
- **Purpose:** Expected GLES2 extension set baseline for G52 identity checking.
- **Key contents:** Broad EXT/KHR/OES feature exposure list including ASTC, texture/view, robustness, shader/PLS features.
- **Dependencies / integration:** Referenced by `extensions_check` in G52 suite TOML.
- **Risks:** Any extension add/remove requires synchronized manifest update or CI identity failures.
- **Study notes:** Functions as ABI-like contract for feature exposure on this GPU class.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g52-skips.txt`
- **Purpose:** Regex skiplist for unstable/too-slow/crashy tests on G52.
- **Key contents:** Long-running tests, GPU-timeout/OOM paths, known crashers (especially Piglit texture-rectangle/tex-miplevel), Vulkan barrier/WSI trouble spots, maintenance1/present_timing classes.
- **Dependencies / integration:** Applied before run execution; comments stress regex semantics.
- **Risks:** Skips reduce coverage and can accumulate technical debt; regex imprecision may skip unintended tests.
- **Study notes:** Distinguishes skip rationale categories clearly (timeout, OOM, CTS bug, platform bug).

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g57-fails.txt`
- **Purpose:** Known hard failures/crashes for G57, including AFBC-prefixed mirrors.
- **Key contents:** Similar families as G52 (GLX, transform feedback, tex miplevel, ASTC, legacy GL behavior), plus timer-query and dma_buf-import entries.
- **Dependencies / integration:** G57 expectation source for GL/Piglit suite outcomes.
- **Risks:** Size and duplication (`afbcp-` prefixed parallels) make maintenance error-prone.
- **Study notes:** Good comparative dataset to isolate architecture-vs-common driver issues between G52 and G57.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g57-flakes.txt`
- **Purpose:** Flaky test catalog for G57.
- **Key contents:** Close to G52 flake families; includes initial board-specific flakes for mt8195 and post-uprev notes.
- **Dependencies / integration:** Non-deterministic expectation filter for G57 jobs.
- **Risks:** Duplicate/repeated entries indicate manual drift potential.
- **Study notes:** Board-specific comments help separate GPU-driver issues from platform instability.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g57-gles2-extensions.txt`
- **Purpose:** GLES2 extension baseline for G57 identity checks.
- **Key contents:** Similar to G52 with added entries like `GL_EXT_texture_query_lod` / `GL_EXT_texture_compression_astc_decode_mode`.
- **Dependencies / integration:** Used by G57 `extensions_check`.
- **Risks:** Mismatch with runtime-advertised extensions causes suite gate failures.
- **Study notes:** Diffing this against G52/G610 reveals capability progression.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g57-skips.txt`
- **Purpose:** G57 skiplist for unstable/slow/crashing tests.
- **Key contents:** Similar crash/timeout skip patterns as G52 but shorter VK-focused tail; includes uprev-related flaky timeouts.
- **Dependencies / integration:** Applied by G57 jobs before execution.
- **Risks:** Shared-pattern inheritance may skip tests already fixed if not pruned.
- **Study notes:** Keeps explicit rationale comments; good place to track recovery work.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g610-fails.txt`
- **Purpose:** Deterministic failure/crash expectations for G610 (GL, AFBC, VK, ASan-prefixed case).
- **Key contents:** One explicit VK loop crash (also `asan-`), extensive GL/Piglit failure families (LOD, transform feedback, legacy GL), and selected VK regressions.
- **Dependencies / integration:** Consumed across G610 GL/VK/ASan jobs via shared expectation handling.
- **Risks:** Cross-domain mixing (GL+VK+ASan in one file) increases chance of stale or mis-scoped expectations.
- **Study notes:** Contains many “uprev” annotations; useful for temporal regression archaeology.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g610-flakes.txt`
- **Purpose:** G610 flaky/timeout expectation list, heavily Vulkan-centric.
- **Key contents:** Large spread of VK categories (copy/blit, conversions, swizzles, synchronization, renderpass/pipeline, WSI simulate_oom), plus a few GL flakes and dated note for May 4, 2026.
- **Dependencies / integration:** Applied as flaky expectations for G610 and partly mirrors G720 flake corpus.
- **Risks:** Massive breadth can hide signal if not periodically culled; wildcard WSI entries are broad.
- **Study notes:** Indicates CI/kernel sensitivity and workload-scale instability rather than single-feature bugs.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g610-gles2-extensions.txt`
- **Purpose:** GLES2 extension snapshot for G610.
- **Key contents:** Very similar to G57 with modern extension set breadth.
- **Dependencies / integration:** Referenced by G610 `extensions_check`.
- **Risks:** Snapshot staleness after feature toggles.
- **Study notes:** Baseline parity across newer GPUs suggests common driver feature policy.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g610-skips.txt`
- **Purpose:** G610 skiplist, mainly for slow Vulkan tests and ASan-specific problematic direct_drm classes.
- **Key contents:** Slow external sync tests, WSI simulate_oom case, ASan-prefixed direct_drm skip patterns, known xlib maintenance1 issue patterns.
- **Dependencies / integration:** Guards normal + ASan VK runs from pathological tests.
- **Risks:** ASan-prefixed regex scope must stay aligned with naming (`asan-...`) to be effective.
- **Study notes:** Focused list compared to G52/G57 indicates tighter curation on newer stack.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g72-fails.txt`
- **Purpose:** G72 hard-fail expectation file placeholder.
- **Key contents:** Empty.
- **Dependencies / integration:** Still part of naming convention expected by CI.
- **Risks:** Empty file may mean either very clean baseline or missing triage updates.
- **Study notes:** Interpret together with non-empty flakes file; instability may be treated as flaky rather than hard fail.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g72-flakes.txt`
- **Purpose:** G72 flaky test list.
- **Key contents:** Primarily GLES2/3/31 texture/shader/fragdepth/sample-variable-related intermittency.
- **Dependencies / integration:** Used in G72 GL job expectations.
- **Risks:** Pattern-based entries can suppress early regression signals in texture/shader areas.
- **Study notes:** Small list suggests lighter instability profile than G52/G57/G610.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g72-gles2-extensions.txt`
- **Purpose:** GLES2 extension baseline for G72 checks.
- **Key contents:** Broad extension inventory close to G52 profile.
- **Dependencies / integration:** Referenced from G72 suite TOML.
- **Risks:** Needs synchronization with runtime feature changes.
- **Study notes:** Presence of `GL_EXT_base_instance` matches Bifrost-class capability level.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g720-fails.txt`
- **Purpose:** Best-effort fail list for G720 reference runs (explicitly not regularly maintained).
- **Key contents:** Warning header + very small set (dma_buf_import crash and one VK loop crash).
- **Dependencies / integration:** Used as expectation reference where G720-related jobs/results exist.
- **Risks:** Staleness is explicitly acknowledged; high chance of drift versus real current behavior.
- **Study notes:** Treat as advisory baseline, not authoritative conformance ledger.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g720-flakes.txt`
- **Purpose:** Best-effort flaky list for G720, likewise marked non-regularly updated.
- **Key contents:** Very large Vulkan-heavy flake corpus, largely mirroring G610 flake families.
- **Dependencies / integration:** Flaky expectation reference for G720-class testing.
- **Risks:** Stale mirror behavior may overfit old instability and hide new regressions.
- **Study notes:** Strong overlap with G610 suggests shared underlying panthor/panvk instability classes.

### `sources/graphics/mesa/src/panfrost/ci/panfrost-g720-skips.txt`
- **Purpose:** G720 skiplist focused on very slow Vulkan SSBO/UBO layout and object-management tests.
- **Key contents:** Extensive explicit test IDs, mostly long-running `ssbo.phys.layout.*` and related stress cases.
- **Dependencies / integration:** Applied to reduce runtime risk in G720-oriented suites.
- **Risks:** Heavy skip volume significantly narrows stress-coverage in buffer layout correctness.
- **Study notes:** List is precision-targeted (specific IDs) rather than broad regex, which is safer but maintenance-heavy.

