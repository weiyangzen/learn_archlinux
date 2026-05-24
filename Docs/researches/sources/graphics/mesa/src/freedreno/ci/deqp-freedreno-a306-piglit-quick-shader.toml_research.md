# Research: sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a306-piglit-quick-shader.toml

Source group: `group-020912-68cc6e01da26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a200.toml`
- **Purpose:** CI test manifest for Freedreno `FD200` GLES2 + GLES2 KHR conformance.
- **Important config:** `version_check = "GL ES 2.0.*git"`, `renderer_check = "FD200"`, fixed pbuffer surface args, `extensions_check` gate file.
- **Dependencies:** dEQP binaries (`deqp-gles2`, `glcts`), mustpass lists, extension baseline file.
- **Integration role:** Baseline compatibility gate for the oldest listed Adreno generation; validates reported version/renderer/extensions before broad pass/fail evaluation.
- **Risks:** Tight `extensions_check` can fail on intentional extension changes; only GLES2 KHR list here (no GLES3+ coverage).
- **Study notes:** A200 is treated as strict capability-locked target; compare with newer manifests to understand feature growth.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a306-piglit-quick-gl.toml`
- **Purpose:** Fast Piglit smoke on GL path for A306.
- **Important config:** `profile = "quick_gl"`, `process_isolation = true`, `PIGLIT_PLATFORM = "mixed_glx_egl"`.
- **Dependencies:** Piglit repo/runtime with both GLX and EGL paths available.
- **Integration role:** Quick regression detector for desktop-GL-facing behavior.
- **Risks:** Mixed platform execution can produce environment-sensitive flakes.
- **Study notes:** Use alongside `quick_shader` for shorter triage loops than full `gpu`.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a306-piglit-quick-shader.toml`
- **Purpose:** Fast Piglit shader-centric sweep for A306.
- **Important config:** `profile = "quick_shader"`, `mixed_glx_egl`, process isolation.
- **Dependencies:** Piglit shader tests + GLX/EGL support.
- **Integration role:** Early warning for compiler/backend regressions.
- **Risks:** Quick profile can miss non-shader pipeline regressions.
- **Study notes:** Pairs well with fail lists to detect “unexpected pass/fail” churn.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a306-piglit.toml`
- **Purpose:** Main Piglit GPU profile for A306.
- **Important config:** `profile = "gpu"`, `PIGLIT_NO_WINDOW = "1"`, isolation enabled.
- **Dependencies:** Headless-capable Piglit execution.
- **Integration role:** Broader GL regression coverage than quick profiles.
- **Risks:** Headless mode can hide WSI/window-system-specific issues.
- **Study notes:** Check against `a306-skips/flakes/fails` for expected noise budget.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a306.toml`
- **Purpose:** Main GLES/GLCTS CI set for A306-class device.
- **Important config:** GLES2+GLES3 mustpass, GLES2 KHR only (explicit GLES3 KHR hang note), `version_check = "GL ES 3.0.*git"`, `renderer_check = "FD307"`, special `nouboopt` re-run with `IR3_SHADER_DEBUG = "nouboopt"` and `include = ["functional.*ubo"]`.
- **Dependencies:** dEQP GLES2/3 + GLCTS modules, mustpass lists, IR3 debug env handling.
- **Integration role:** Core correctness gate plus targeted compiler-path validation (UBO optimization bypass).
- **Risks:** Known hangs constrain coverage; duplicate gles3-main block with include filter can complicate result interpretation.
- **Study notes:** `nouboopt-` prefix is a diagnostic lane, not general conformance.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a530-piglit.toml`
- **Purpose:** A530 Piglit GPU coverage.
- **Important config:** `profile = "gpu"`, `PIGLIT_NO_WINDOW = "1"`, isolation.
- **Dependencies:** Piglit headless pipeline.
- **Integration role:** Supplemental GL coverage next to dEQP.
- **Risks:** No explicit quick split; runtime heavier than smoke jobs.
- **Study notes:** Structurally same as A306/A618 GPU Piglit base manifest.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a530.toml`
- **Purpose:** A530 GLES2/3/3.1 + KHR CTS coverage, plus shader-focused Piglit lane.
- **Important config:** `version_check = "GL ES 3.1.*git"`, `renderer_check = "FD530"`, `fraction = 2` on GLES3/GLES31 for sharding/sampling, KHR lists up to GLES31; Piglit `quick_shader` with GBM (`PIGLIT_PLATFORM`, `WAFFLE_PLATFORM`).
- **Dependencies:** dEQP GLES2/3/31 + GLCTS, Piglit GBM backend.
- **Integration role:** Mid-generation conformance + shader stress in Linux/GBM stack.
- **Risks:** Fractioned runs reduce immediate full-surface detection; GBM-specific behavior may diverge from GLX/EGL mix.
- **Study notes:** This file blends dEQP and Piglit in one manifest, unlike some split layouts.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-gles-asan.toml`
- **Purpose:** ASAN-enabled GLES31 test lane for A618.
- **Important config:** single GLES31 mustpass entry, `renderer_check = "FD618"`, `prefix = "asan-"`, `fraction = 1`.
- **Dependencies:** ASAN-instrumented build/runtime; dEQP GLES31.
- **Integration role:** Memory-safety-focused pass for GLES path.
- **Risks:** ASAN overhead can alter timing and expose/non-expose races differently from release builds.
- **Study notes:** Narrow scope (GLES31 only) implies complementary non-ASAN lanes are required for breadth.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-piglit-full.toml`
- **Purpose:** Full A618 Piglit GPU run.
- **Important config:** `profile = "gpu"`, `timeout = 180.0`, headless.
- **Dependencies:** Piglit full GPU suite.
- **Integration role:** Deep GL validation lane; likely slower but higher confidence.
- **Risks:** Long timeout can hide latent hangs; runtime cost significant.
- **Study notes:** Compare with fractioned `a618-piglit.toml` for day-to-day vs full validation.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-piglit.toml`
- **Purpose:** Regular A618 Piglit with split GL + OpenCL coverage.
- **Important config:** GPU profile `fraction = 6`, plus `profile = "cl"` with `RUSTICL_ENABLE = "msm"`.
- **Dependencies:** Piglit GL and CL test sets; Rusticl MSM backend.
- **Integration role:** Combines graphics and compute sanity in a cost-controlled schedule.
- **Risks:** Fractioning may delay detection of non-sampled regressions; CL lane depends on Rusticl stability.
- **Study notes:** Useful signal for cross-stack regressions (GL changes breaking shared infrastructure).

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-skqp.toml`
- **Purpose:** Run SKQP (Skia quality program) on A618.
- **Important config:** `skqp` binary path + assets path only.
- **Dependencies:** SKQP artifact bundle.
- **Integration role:** Non-dEQP rendering quality coverage.
- **Risks:** Minimal config means behavior is mostly externalized to SKQP defaults.
- **Study notes:** Treat as complementary graphics correctness signal, not conformance.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-vk-asan.toml`
- **Purpose:** ASAN Vulkan CTS lane for A618 + forced spilling diagnostic.
- **Important config:** main VKCTS entry `fraction = 100`, `timeout = 180`, `tests_per_group = 3500`, renderer regex; second entry targets one graphicsfuzz test with `IR3_SHADER_DEBUG = "spillall"` and raised `FREEDRENO_HANGCHECK_MS = "2000"`.
- **Dependencies:** Turnip Vulkan driver, VK CTS, ASAN runtime, IR3 debug controls.
- **Integration role:** Memory-safety and spill-path stress for Vulkan backend.
- **Risks:** Heavy fraction value and debug forcing may be expensive/fragile; hangcheck tuning can mask responsiveness issues.
- **Study notes:** The single-test spill lane is intentionally surgical for memory footprint observation.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618-vk.toml`
- **Purpose:** Main Vulkan CTS matrix for A618 with targeted debug-mode sub-lanes.
- **Important config:** base lane enables `tu_enable_softfloat32 = "true"`; additional lanes: `gmem` forcebin, spill tests (`IR3_SHADER_DEBUG=spillall`), non-binning gmem (`TU_DEBUG=gmem,nobin`), sysmem bypass lane (`TU_DEBUG=sysmem`), each with specific include/fraction/groups.
- **Dependencies:** Turnip debug env knobs, vk-main mustpass list.
- **Integration role:** Validates both default/autotuned path and forced execution modes likely to hide corner bugs.
- **Risks:** Multiple prefixed lanes can overlap/fork semantics; forced modes may produce false positives if misread as product defaults.
- **Study notes:** Strong example of CI-as-diagnostic-harness, not just conformance runner.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a618.toml`
- **Purpose:** Broad A618 GLES/GL CTS coverage with many targeted stress configurations.
- **Important config:** GLES2/3/31 + GLES KHR + GL46 KHR lists, renderer/version checks; extra lanes for `gmem`, `sysmem` bypass, `nouboopt`, RGB565 no-Z/S, MSAA configs (`ms4`), spillall shader subset, EGL X11 and Wayland runs.
- **Dependencies:** dEQP GLES/GL/EGL modules, many mustpass lists, env toggles (`FD_MESA_DEBUG`, `IR3_SHADER_DEBUG`).
- **Integration role:** Comprehensive functional gate spanning API levels, pixel formats, memory path modes, shader compiler behavior, and WSI backends.
- **Risks:** High complexity; prefix collisions or overlapping test inclusion can complicate dashboard interpretation; environment-dependent WSI variance.
- **Study notes:** This is a reference “full-featured” manifest pattern reused on newer gens.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a660-vk-full.toml`
- **Purpose:** Fuller Vulkan CTS run for A660 with forced-path subtests.
- **Important config:** long `timeout = 300`, base + `gmem`/`nobin`/`sysmem` lanes, `tu_enable_softfloat32=true`, renderer regex for 660.
- **Dependencies:** Turnip, VK CTS, debug env flags.
- **Integration role:** High-confidence Vulkan validation lane with path forcing.
- **Risks:** Expensive; debug lanes may amplify flaky hardware behavior under long runs.
- **Study notes:** Similar structure to A618 VK but tuned fractions/timeouts for stronger hardware.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a660-vk.toml`
- **Purpose:** Regular (less exhaustive) Vulkan CTS for A660.
- **Important config:** base `fraction = 6`, `gmem` lane `fraction = 20`; commented-out spill/stale-regs blocks with explicit crash rationale.
- **Dependencies:** Turnip VK + VK CTS.
- **Integration role:** Daily/regular Vulkan regression lane with reduced cost.
- **Risks:** Disabled stress lanes reduce visibility into known-problem areas; comments indicate unresolved instability.
- **Study notes:** Commented blocks document historical/debug intent and are valuable triage breadcrumbs.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a660.toml`
- **Purpose:** A660 GLES/GL CTS plus targeted debug scenarios and CL Piglit.
- **Important config:** mirrors A618 comprehensive pattern (gmem/sysmem/noubo/565/MSAA/spill) with `FD660` checks; includes Piglit `cl` lane (`RUSTICL_ENABLE=msm`).
- **Dependencies:** dEQP suites + Piglit CL + Rusticl.
- **Integration role:** Unified graphics + compute validation for A660 generation.
- **Risks:** Multi-lane complexity and mixed API scopes increase triage overhead.
- **Study notes:** Near-template parity with A618 suggests intentional cross-gen consistency.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a750-vk.toml`
- **Purpose:** Advanced Vulkan CI for A750, including concurrent-binning and dynamic-rendering stress, plus VKD3D tests.
- **Important config:** base VKCTS, forced gmem+forcebin+forcecb, unaligned store lane, concurrent-binning lane (`tu_allow_concurrent_binning=true`), sysmem lane, dynamic rendering emulation (`TU_DEBUG=dynamic`), disabled spill/stale-regs blocks due to severe instability, `[[vkd3d]]` section with `prefix="vkd3d-"`.
- **Dependencies:** Turnip, VK CTS, VKD3D-Proton tests, TU debug flags.
- **Integration role:** Exercises modern/complex execution modes on latest listed GPU gen; adds D3D-over-Vulkan compatibility signal.
- **Risks:** Explicit notes of board crashes/Sahara mode and hang-heavy paths; high operational fragility.
- **Study notes:** This manifest encodes active risk management by selectively disabling catastrophic lanes.

### `sources/graphics/mesa/src/freedreno/ci/deqp-freedreno-a750.toml`
- **Purpose:** Main GLES/GL conformance for A750 plus CL Piglit.
- **Important config:** GLES2/3/31, GLES KHR + GL46 KHR, `FD750`/`GL ES 3.2.*git` checks, Piglit CL (`RUSTICL_ENABLE=msm`).
- **Dependencies:** dEQP GLES/GL, GLCTS, Piglit CL.
- **Integration role:** Baseline non-Vulkan validation for newest gen here.
- **Risks:** Lacks explicit debug-forced sublanes seen in A618/A660 manifests, so some corner-path coverage may depend on VK lanes.
- **Study notes:** Cleaner than A618/A660; likely relying on separate specialized manifests for deeper stress.

### `sources/graphics/mesa/src/freedreno/ci/deqp-tu-android.toml`
- **Purpose:** Android-specific Turnip/ANGLE validation mix (GLES probe + Vulkan + EGL Android).
- **Important config:** GLES2 single include test for version/renderer sanity (`ANGLE.*Adreno`), AHB Vulkan subset, Android WSI subset, fractioned VKCTS (`fraction = 600`, `skips` file, timeout 120), EGL Android set.
- **Dependencies:** Android-deployed dEQP binaries/data paths (`/data/deqp/...`), skip list.
- **Integration role:** Device-on-Android smoke + targeted platform feature validation (AHB/WSI/EGL).
- **Risks:** Heavy fractioning and skip usage can hide broad regressions; ANGLE version string check is brittle to branding changes.
- **Study notes:** Distinct path/layout from Linux runners; keep Android-specific assumptions isolated.

### `sources/graphics/mesa/src/freedreno/ci/deqp-tu-angle.toml`
- **Purpose:** ANGLE-backed GLES/GLCTS conformance lane on Adreno.
- **Important config:** prefixed `angle-` runs across GLES2/3/31 and GLES KHR lists; multisample sub-lanes with `ms4`; `version_check = "GL ES 3.2"` and `renderer_check = "ANGLE.*Adreno"`.
- **Dependencies:** ANGLE stack plus deqp-gles and GLCTS modules.
- **Integration role:** Verifies translation-layer behavior versus native driver lanes.
- **Risks:** Version check lacks `.*git` flexibility; comments indicate unsupported 565/no-depth-no-stencil path.
- **Study notes:** Good A/B surface against native Freedreno manifests for bug attribution.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a200-fails.txt`
- **Purpose:** Expected-fail/crash/timeout baseline for A200 jobs.
- **Important symbols/config:** CSV-like `testname,status` entries (`Fail`, `Crash`, `Timeout`), with occasional explanatory comments.
- **Dependencies:** Consumed by CI result filtering/expectation logic.
- **Integration role:** Stabilizes CI signal by classifying known bad tests, enabling regression detection on deltas.
- **Risks:** Very large, broad suppression set can normalize real regressions; stale entries may hide fixes (unexpected-pass debt).
- **Study notes:** Failure clusters heavily include texture/filtering/mipmap/cube, shader math/trig, buffer writes, depth/stencil/blend semantics, and many legacy-format paths.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a200-flakes.txt`
- **Purpose:** Flaky test matcher list for A200.
- **Important config:** Plain regex-like lines; comments explain historical intermittent timeout and suspected commit window.
- **Dependencies:** CI pre/post-processing that removes or de-weights matching tests.
- **Integration role:** Prevents transient noise from failing pipelines.
- **Risks:** Declaring flakes can mask deterministic regressions if not revisited.
- **Study notes:** Tiny list suggests conservative flake labeling compared to fails.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a200-gles2-extensions.txt`
- **Purpose:** Golden extension list for A200 GLES2 environment.
- **Important config:** One extension token per line; includes OES/EXT/KHR/MESA/NV/ANGLE families.
- **Dependencies:** Referenced by `extensions_check` in A200 TOML.
- **Integration role:** Capability contract: detects unintended extension exposure/removal.
- **Risks:** Driver feature evolution requires coordinated baseline updates; mismatches can break CI despite functional correctness.
- **Study notes:** Presence of `GL_OES_texture_3D` aligns with many 3D-texture failures in fail list, suggesting partial/buggy support.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a200-skips.txt`
- **Purpose:** A200 skip regex file.
- **Important config:** Currently empty.
- **Dependencies:** CI skip parser still reads it.
- **Integration role:** Placeholder for future hard skips separate from expected fails.
- **Risks:** Empty file means all suppression burden falls on fails/flakes mechanisms.
- **Study notes:** Distinguish semantic intent: skip removes from run; fail keeps in run but expects bad result.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a306-fails.txt`
- **Purpose:** Expected failures/crashes baseline for A306 across dEQP + Piglit namespaces.
- **Important config:** Mixed naming formats (`dEQP-*`, `spec@...`, `glx@...`, `shaders@...`) and rich comments documenting causes/history (unsupported features, uprev fallout, regressions, issue links, MR references).
- **Dependencies:** CI expectation filtering; implied dependence on Piglit/deqp test naming stability.
- **Integration role:** Central known-issues map for A306, spanning GLES2/3, desktop GL, GLX/EGL, formats, MSAA, transform feedback, texture wrap/NPOT, etc.
- **Risks:** Extremely large and evolving list can drift from reality; comment-context may age and mislead triage.
- **Study notes:** Notable themes: MSAA fragility, NPOT/texwrap breadth failures, depth/stencil format behavior, transform feedback, extension-feature gaps, and regression annotations tied to CTS/piglit uprevs.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a306-flakes.txt`
- **Purpose:** Regex-based flaky test suppression list for A306.
- **Important config:** Explicit warning that non-comment non-empty lines are regex removals; includes broad patterns and specific tests; records “unexpected pass” temporary handling.
- **Dependencies:** CI list-pruning mechanism using regex matching.
- **Integration role:** Keeps A306 CI stable amid intermittent or non-deterministic tests.
- **Risks:** Regex breadth can over-match and hide unrelated tests; temporary flakes can become permanent debt.
- **Study notes:** Large occlusion-query block suggests timing/order sensitivity rather than pure correctness failure.

### `sources/graphics/mesa/src/freedreno/ci/freedreno-a306-skips.txt`
- **Purpose:** Hard skip list (regex) for A306 Piglit/deqp contexts.
- **Important config:** Categories include unsupported Vulkan/MSAA, extension families, long-running tests, OOM-prone tests, hangchecks, and unsupported legacy GL features (edgeflag/stipple), with operational comments.
- **Dependencies:** CI test-list filtering before execution.
- **Integration role:** Runtime control and stability guardrail, reducing known non-actionable or too-expensive workload.
- **Risks:** Aggressive skips reduce coverage and can conceal improvements/regressions in skipped domains.
- **Study notes:** This file encodes resource-management policy as much as functional policy; revisit periodically when hardware/driver improves.

