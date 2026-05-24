# Research: sources/graphics/mesa/docs/ARB_color_buffer_float.txt

Source group: `group-020578-4fe519333e05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/docs/ARB_color_buffer_float.txt`
- **Purpose:** Tracks known edge-case behavior in Mesa’s `ARB_color_buffer_float` implementation.
- **Important symbols/config:** Mentions `FIXED_ONLY` fragment clamping, polygon smoothing, mixed MRT targets (fixed + float), and `ARB_fog_*` fragment program options.
- **Dependencies:** OpenGL spec interpretation for clamping/fog ordering and MRT behavior.
- **Integration role:** Acts as a caveat document for driver/runtime correctness expectations around color clamping.
- **Risks:** Behavior is marked “depends on spec interpretation,” so app-visible output differences are possible across implementations.
- **Study notes:** Validate behavior with targeted tests: mixed-format MRT + polygon smooth, and fog-enabled fragment programs under different clamping modes.

## `sources/graphics/mesa/docs/README.UVD`
- **Purpose:** Legal/licensing/warranty notice for UVD-related software distribution.
- **Important symbols/config:** Third-party codec patent coverage caveats (H.264/H.265/HEVC/MPEG-2/MPEG-4/AVC/VC-1), liability cap (`$100`), export restriction notice.
- **Dependencies:** External patent pools/licensors (e.g., MPEG LA) and jurisdiction-specific legal enforceability.
- **Integration role:** Packaged legal artifact included in docs/static outputs (also referenced in Sphinx config).
- **Risks:** Compliance risk if users assume codec rights are granted by Mesa/AMD binaries.
- **Study notes:** Treat as redistributor-facing legal metadata, not technical behavior documentation.

## `sources/graphics/mesa/docs/README.VCE`
- **Purpose:** Legal/licensing/warranty notice for VCE-related software distribution.
- **Important symbols/config:** Similar third-party codec licensing caveats; MPEG-2 “Intermediate Products” wording differs from UVD text.
- **Dependencies:** Patent licensing ecosystem and applicable export/legal policy.
- **Integration role:** Static legal documentation alongside UVD notice.
- **Risks:** Patent/commercial-use misunderstanding if this file is omitted or ignored in packaging.
- **Study notes:** Compare with `README.UVD` when auditing codec-related redistributions.

## `sources/graphics/mesa/docs/amber.rst`
- **Purpose:** Explains Mesa Amber branch scope after legacy driver removal from mainline.
- **Important symbols/config:** `-Damber=true`; migration guidance (`i965` -> `Iris/Crocus`, `i915` -> `i915g`).
- **Dependencies:** Meson build config and branch-specific maintenance process.
- **Integration role:** User/developer migration and build guidance for deprecated-but-maintained drivers.
- **Risks:** Building Amber without `-Damber=true` can cause coexistence/packaging conflicts with modern Mesa.
- **Study notes:** Useful for distro maintainers supporting old hardware stacks.

## `sources/graphics/mesa/docs/android.rst`
- **Purpose:** End-to-end Android build/deploy workflow for Mesa drivers (NDK, AOSP, ChromeOS ARC++).
- **Important symbols/config:** Meson cross-file settings, `-Dplatforms=android`, `-Dplatform-sdk-version`, `-Dandroid-stub`, `-Dallow-fallback-for=libdrm`, `os_get_option()` mapping to Android system properties, SONAME patching via `patchelf`.
- **Dependencies:** Android NDK, Rust target setup for `nvk`, ADB tooling, ChromeOS container layout, AOSP build system, SELinux policy rules.
- **Integration role:** Primary operational doc for Android/ARC driver development and system image integration.
- **Risks:** Easy to break runtime loading via wrong SONAME, SELinux contexts, property namespace, or vendor partition workflow; root/verity changes are high-risk.
- **Study notes:** Separate “stock Android swap-in” from “AOSP prebuilts integration”; they are different deployment models.

## `sources/graphics/mesa/docs/application-issues.rst`
- **Purpose:** Catalogs known app-specific OpenGL issues and workarounds.
- **Important symbols/config:** `MESA_EXTENSION_MAX_YEAR`; driconf workaround “Create all visuals with a depth buffer.”
- **Dependencies:** App behavior quirks (`Topogun`, older games), GLX visual selection, extension string handling.
- **Integration role:** Practical troubleshooting page linked from user docs.
- **Risks:** Workarounds can mask app bugs and potentially alter behavior/performance globally.
- **Study notes:** Good reference before filing Mesa bugs for legacy app crashes/render glitches.

## `sources/graphics/mesa/docs/bugs.rst`
- **Purpose:** Bug-reporting guidelines for Mesa issue tracker.
- **Important symbols/config:** Requires reproducibility artifacts (`glxinfo/wglinfo`, gdb stack trace, apitrace/testcase).
- **Dependencies:** GitLab issues, debugging tools.
- **Integration role:** Standardizes triage input quality.
- **Risks:** Sparse reports slow triage and can leave bugs unresolved.
- **Study notes:** This is process-critical for contributor effectiveness.

## `sources/graphics/mesa/docs/codingstyle.rst`
- **Purpose:** Coding conventions and formatting workflow.
- **Important symbols/config:** `ninja -C build clang-format`, `.clang-format-include`, `git config blame.ignoreRevsFile .git-blame-ignore-revs`, style rules (3 spaces, ~78 cols, function naming conventions, bool preference).
- **Dependencies:** `clang-format`, editor integration (Vim/Emacs), git hooks.
- **Integration role:** Maintains consistency across a large, mixed-era codebase.
- **Risks:** Inconsistent formatting/name patterns increase review friction and merge churn.
- **Study notes:** Local style can override global via `.editorconfig`/`.dir-locals.el`; check neighboring code first.

## `sources/graphics/mesa/docs/conf.py`
- **Purpose:** Sphinx build configuration for Mesa docs.
- **Important symbols/config:** Custom extensions (`bootstrap`, `depfile`, `formatting`, `hawkmoth`, `nir`), `html_extra_path` includes legal/static files, extensive `linkcheck_ignore`, `hawkmoth_clang` include path setup using `MESA_BUILD_ROOT`.
- **Dependencies:** Python, Sphinx, Hawkmoth, Clang include discovery, Mesa source/build tree layout.
- **Integration role:** Central doc build/runtime behavior and C-doc extraction settings.
- **Risks:** Missing `MESA_BUILD_ROOT` or include paths can break API extraction; stale linkcheck filters can hide dead links.
- **Study notes:** `default_role = 'c:expr'` and `highlight_language='none'` are deliberate for C-heavy docs.

## `sources/graphics/mesa/docs/conform.rst`
- **Purpose:** Clarifies Mesa conformance model (driver-team certification, not project-wide).
- **Important symbols/config:** Points to Khronos conformant products list; submission path via member org or X.Org/SFC.
- **Dependencies:** Khronos membership/process and CTS result submission.
- **Integration role:** Governance/process guidance for teams shipping conformant stacks.
- **Risks:** Misunderstanding this can lead to incorrect marketing/claims about Mesa-wide certification.
- **Study notes:** Distinguish “Mesa supports API” from “specific product certified.”

## `sources/graphics/mesa/docs/developing-extensions.rst`
- **Purpose:** Policy + implementation guidance for developing/landing new Mesa and Khronos extensions.
- **Important symbols/config:** `MESA` prefix policy (Mesa MR + spec MR linkage + CTS + complete implementation before release), `bin/khronos_update.py`, per-API header/XML locations, `implemented_capabilities`/`supported_capabilities`.
- **Dependencies:** Khronos process (public vs NDA), CTS infrastructure, Mesa codegen and registry assets.
- **Integration role:** Canonical contributor playbook for extension lifecycle from spec drafting to driver advertisement.
- **Risks:** Skipping generated update scripts or CTS requirements can create drift/regressions/spec mismatch.
- **Study notes:** Vulkan extension enablement usually requires updating extension/feature/property tables in multiple places.

## `sources/graphics/mesa/docs/dispatch.rst`
- **Purpose:** Deep technical explanation of OpenGL dispatch mechanics and optimizations.
- **Important symbols/config:** `GET_DISPATCH`, `_mesa_glapi_tls_Dispatch`, TLS vs pthread paths, assembly stubs, fixed-length stubs, `glprocs.h`, build hooks in `glapi.c/glapi_dispatch.c`.
- **Dependencies:** Thread-local storage model, ABI/calling convention behavior, generated assembly stubs.
- **Integration role:** Developer reference for maintaining call dispatch performance/correctness.
- **Risks:** Dispatch path mistakes can cause correctness bugs across threading/context modes or severe perf regressions.
- **Study notes:** Understand separation between context pointer and dispatch table pointer per thread.

## `sources/graphics/mesa/docs/download.rst`
- **Purpose:** User-facing release download/unpack instructions and related artifact links.
- **Important symbols/config:** Archive URL patterns (`mesa-Y.N.P`), RC naming, tar formats.
- **Dependencies:** Archive hosting, GPG key distribution (`release-maintainers-keys.asc`).
- **Integration role:** Entry path for source consumers not using git.
- **Risks:** Version-scheme assumptions may become stale; FTP link longevity may vary.
- **Study notes:** Also documents split repos for GLUT/GLU/demos.

## `sources/graphics/mesa/docs/egl.rst`
- **Purpose:** Architecture and usage/build guidance for Mesa EGL (`libEGL` + drivers).
- **Important symbols/config:** Meson options (`-Degl`, `-Dplatforms`, `-Dgles1`, `-Dgles2`, `-Dshared-glapi`), runtime env vars (`EGL_PLATFORM`, `EGL_LOG_LEVEL`), lifecycle hooks (`Initialize`, `Terminate`, `MakeCurrent`), resource linkage/unlink semantics.
- **Dependencies:** Driver backends (`egl_dri2`, `haiku`), platform stacks (x11/wayland/android/etc).
- **Integration role:** Canonical reference for EGL consumers and driver developers.
- **Risks:** ABI instability between `libEGL` and drivers; resource lifetime and `EGL_RENDER_BUFFER` handling are subtle correctness hotspots.
- **Study notes:** `EGLDisplay` mutex guarantees serialization per display for dispatch calls.

## `sources/graphics/mesa/docs/envvars.rst`
- **Purpose:** Comprehensive runtime control/debug variable reference across Mesa subsystems/drivers.
- **Important symbols/config:** Large matrix of env vars (`MESA_*`, `LIBGL_*`, `DRI_PRIME`, driver-specific debug knobs, Vulkan loader vars, etc.).
- **Dependencies:** Driver-specific parsing paths and platform-specific behavior (Linux/Android/Windows distinctions).
- **Integration role:** Key operator/developer troubleshooting and instrumentation manual.
- **Risks:** Many variables are debug-only and can destabilize behavior/perf; cross-driver semantics are not uniform.
- **Study notes:** Android path uses system properties (see `android.rst`) rather than plain env vars in many cases.

## `sources/graphics/mesa/docs/extensions.rst`
- **Purpose:** Index of Mesa-specific extension spec documents, including obsolete set.
- **Important symbols/config:** Links to `specs/*.spec` and `specs/OLD/*.spec`.
- **Dependencies:** Spec files in docs tree.
- **Integration role:** Historical and reference pointer page rather than implementation details.
- **Risks:** Obsolete specs can be misread as active requirements without checking status.
- **Study notes:** Useful starting point when auditing MESA/WL extension history.

## `sources/graphics/mesa/docs/faq.rst`
- **Purpose:** Legacy FAQ with install/runtime/dev Q&A.
- **Important symbols/config:** Mentions old version baselines (e.g., Mesa 9.x/OpenGL 3.1), env var hints (`MESA_DEBUG`), install path guidance.
- **Dependencies:** External links and historical distro/tool assumptions.
- **Integration role:** Quick-start troubleshooting, but historically dated.
- **Risks:** Some statements are clearly stale and should not be treated as current capability claims.
- **Study notes:** Use for conceptual troubleshooting patterns, not authoritative current feature status.

## `sources/graphics/mesa/docs/favicon.svg`
- **Purpose:** Vector icon asset for docs site branding.
- **Important symbols/config:** SVG with multiple colored `<path>` elements; small `viewBox` (`0 0 12.8 12.9`).
- **Dependencies:** Browser/Sphinx static asset serving.
- **Integration role:** UI polish for generated docs.
- **Risks:** Minimal technical risk; mostly visual consistency.
- **Study notes:** Safe to treat as static binary-like asset for docs pipeline.

## `sources/graphics/mesa/docs/features.txt`
- **Purpose:** Large status matrix of OpenGL/OpenGL ES/Vulkan/Rusticl/OpenCL feature support by driver.
- **Important symbols/config:** Status vocabulary (`DONE`, `in progress`, `not started`, “all DONE” lists), per-version capability tables.
- **Dependencies:** Ongoing manual maintenance; reflects fast-moving driver support.
- **Integration role:** Planning, coverage tracking, and community visibility (`mesamatrix.net` link).
- **Risks:** Drift/staleness is likely due scale; not a strict machine-verified source.
- **Study notes:** Best used as directional map; confirm with code/tests/release notes for exact claims.

## `sources/graphics/mesa/docs/gitlab-ci-inc.yml`
- **Purpose:** Shared CI job template for docs build/deploy.
- **Important symbols/config:** `.docs-base`, Meson docs-only config (`-Dhtml-docs=enabled`, `-Dplatforms=`, `-Dglx=disabled`), artifacts path `public/`, timeout `10m`.
- **Dependencies:** Upstream CI anchors (`.build-common`, `.meson-build-only`, alpine image templates).
- **Integration role:** Baseline for docs jobs in main CI file.
- **Risks:** Anchor/variable coupling to root CI definitions can break silently if renamed upstream.
- **Study notes:** Explicitly disables broader feature auto-detection for faster deterministic docs jobs.

## `sources/graphics/mesa/docs/gitlab-ci.yml`
- **Purpose:** Declares docs CI jobs (`deploy-docs`, `test-docs`, `linkcheck-docs`) and trigger rules.
- **Important symbols/config:** `pages: true`, MR/manual gating, docs-or-ci change set, `allow_failure: true` for linkcheck, linkcheck summary printing from `public/output.txt`.
- **Dependencies:** Included template (`docs/gitlab-ci-inc.yml`) and shared rules anchors in root CI.
- **Integration role:** Controls when docs previews/pages and link validation run.
- **Risks:** Complex rules may skip expected runs; manual jobs can hide regressions if not triggered.
- **Study notes:** Distinguishes post-merge publish vs pre-merge/manual validation clearly.

## `sources/graphics/mesa/docs/glsl.rst`
- **Purpose:** GLSL tooling/debugging guide (env vars, shader capture/replacement, standalone compiler).
- **Important symbols/config:** `MESA_GLSL` flags (`dump`, `source`, `log`, etc.), `MESA_SHADER_*` paths, `MESA_SHADER_CAPTURE_PATH`, `-Dtools=glsl`, `glsl_compiler` options (`--dump-ast`, `--dump-hir`, `--version`).
- **Dependencies:** Mesa compiler pipeline (AST -> IR -> NIR), shader-db workflow.
- **Integration role:** Practical compiler developer and shader debugging reference.
- **Risks:** Replacement/capture paths can clobber data if misconfigured; debug flags may affect runtime behavior.
- **Study notes:** Document states all function calls are inlined in GLSL compiler flow.

## `sources/graphics/mesa/docs/gpu-perf-tracing.rst`
- **Purpose:** Landing page for GPU performance tracing docs.
- **Important symbols/config:** Minimal content + toctree (`u_trace`, `perfetto`, `gpuvis`).
- **Dependencies:** Child tracing docs pages.
- **Integration role:** Navigation hub only.
- **Risks:** Placeholder (“TODO”) indicates incomplete guidance.
- **Study notes:** Start here, then jump directly to backend-specific tracing docs.

## `sources/graphics/mesa/docs/gpuvis.rst`
- **Purpose:** How to capture/use Mesa trace annotations with Gpuvis.
- **Important symbols/config:** `trace-cmd` scripts, SteamOS `gpu-trace`, `PRESSURE_VESSEL_DEVEL=1` for Steam container trace markers.
- **Dependencies:** Linux ftrace ecosystem, gpuvis tooling, SteamOS scripts.
- **Integration role:** Concrete workflow doc for timeline-based GPU stall analysis.
- **Risks:** Workflow is platform/script dependent; missing setup yields empty markers.
- **Study notes:** SteamOS flow includes conversion step for portability (`trace-cmd convert ... --file-version 6`).

## `sources/graphics/mesa/docs/helpwanted.rst`
- **Purpose:** Contributor on-ramp listing high-value help areas.
- **Important symbols/config:** Priorities: old hardware testing, bug debugging, strict aliasing cleanup, Piglit test contributions.
- **Dependencies:** Bug tracker, Piglit, mailing list workflow.
- **Integration role:** Community contribution funnel.
- **Risks:** Guidance is broad; contributors still need subsystem mentorship to avoid duplicated effort.
- **Study notes:** Points to `features.txt` as a concrete backlog source.

## `sources/graphics/mesa/docs/history.rst`
- **Purpose:** Project historical narrative from 1993 onward.
- **Important symbols/config:** Milestone releases, DRI/Gallium evolution, hardware ecosystem growth.
- **Dependencies:** Historical external projects (SGI/OpenGL ARB, DRI, Gallium).
- **Integration role:** Context-setting documentation.
- **Risks:** Not operational guidance; historical snapshots may omit later corrections/details.
- **Study notes:** Useful for understanding why Mesa architecture is layered and heterogeneous.

## `sources/graphics/mesa/docs/index.rst`
- **Purpose:** Top-level docs homepage and toctree structure.
- **Important symbols/config:** Sectioned toctrees (Documentation, Install, User Topics, Drivers, Developer Topics, Testing, Links), external reference anchors.
- **Dependencies:** All referenced rst pages and external URLs.
- **Integration role:** Primary navigation spine for the entire docs site.
- **Risks:** Broken toctree/reference links degrade docs discoverability and CI linkcheck health.
- **Study notes:** This file defines information architecture; changes here impact overall doc UX significantly.

