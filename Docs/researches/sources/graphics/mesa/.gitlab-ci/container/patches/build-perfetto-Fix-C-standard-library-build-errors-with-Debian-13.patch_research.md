# Research: sources/graphics/mesa/.gitlab-ci/container/patches/build-perfetto-Fix-C-standard-library-build-errors-with-Debian-13.patch

Source group: `group-020561-db826d2b6ed9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-deqp-Delay-SPIR-V-assembly-type-test-case-creation-to-ini.patch`
- **Purpose:** Reduce dEQP-VK SPIR-V type test memory spikes by deferring heavy test-case materialization from group construction to `init()`.
- **Important symbols/configuration:**
  - `SpvAsmTypeTests<T>::createTests(...)` now stores params in `m_*TestsParams` vectors.
  - New `doCreateTests(...)` overloads perform the actual old work.
  - New `init()` override replays deferred params and conditionally calls `createSwitchTests()`.
  - `getConstantDataset` now takes `const vector<T>&` input.
  - Multiple `deinit()` overrides now explicitly call `tcu::TestCaseGroup::deinit()`.
- **Dependencies:** Vulkan CTS test-group lifecycle semantics (`init`/`deinit`), child-node ownership cleanup in `tcu::TestCaseGroup`, SPIR-V assembly type test generators.
- **Integration role:** Enables lower peak RSS during test-tree expansion (commit message reports ~920MB -> ~380MB) without large refactor of data-generation code paths.
- **Risks:**
  - Lifecycle ordering sensitivity: deferred creation now depends on `init()` always being invoked.
  - Potential behavior drift if callers assumed children already existed pre-`init()`.
  - Extra attention needed for groups overriding `deinit()`; this patch fixes several missing base calls.
- **Study notes:** This is both a memory optimization and a correctness hardening of teardown behavior across several Vulkan CTS groups.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-deqp-android-Implement-headless-WSI-fallback-using-AImageR.patch`
- **Purpose:** Make Android native-exe dEQP (`DEQP_ANDROID_EXE`) run EGL/Vulkan WSI tests without NativeActivity window by providing an off-screen `ANativeWindow` via `AImageReader`.
- **Important symbols/configuration:**
  - `ImageQueue` listener drains frames (`onImageAvailable`) to avoid producer stalls.
  - `acquireImageReaderWindow(...)` shared helper creates reader + listener + `ANativeWindow`.
  - `ImageReaderNativeWindow` (EGL) and `ImageReaderVulkanWindow` (Vulkan) wrappers own reader lifecycle.
  - API guards: `DE_ANDROID_API >= 24` for `AImageReader`, `>= 26` async fence APIs + hardware buffer usage flags.
  - `android.cmake` links `mediandk` for API > 23.
  - Error policy adjusted to `ResourceError` when no window path exists.
- **Dependencies:** Android NDK media APIs (`NdkImageReader`, `NdkImage`), optional `AHardwareBuffer` flags, thread primitives (`std::mutex`, `std::atomic`), Vulkan/EGL window abstractions.
- **Integration role:** Restores/extends headless WSI coverage (`dEQP-EGL.*`, `dEQP-VK.wsi.android.*`) in CI/device shell runs.
- **Risks:**
  - Concurrency edge cases in callback teardown despite lock/atomic safeguards.
  - API-level divergence (<24 fallback path still fails by design).
  - Buffer format/usage assumptions (`AIMAGE_FORMAT_RGBA_8888`, usage flags) may differ across vendors.
- **Study notes:** The “null compositor” drain loop is the key operational fix for intermittent swapchain timeouts, not just window creation.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-deqp-gl_Build-Don-t-build-Vulkan-utilities-for-GL-builds.patch`
- **Purpose:** Strip Vulkan platform/util code from GL-only dEQP builds.
- **Important symbols/configuration:**
  - Removes Vulkan platform source files from `framework/platform/CMakeLists.txt`.
  - Drops `vkutil` link from `tcutil-platform`.
  - Removes `vk::Platform` inheritance and Vulkan methods from Android/LNX/surfaceless platform classes.
- **Dependencies:** Build-system target composition (`tcutil-platform`), platform-specific source lists, interface inheritance tree.
- **Integration role:** Reduces unnecessary Vulkan coupling for GL builds, likely improving build reliability/minimalism in constrained environments.
- **Risks:**
  - Any latent GL-path code still expecting Vulkan symbols could break link/compile.
  - Patch interaction with other Android/Vulkan patches must be branch-target aware (GL-only vs mixed builds).
- **Study notes:** This is a build-scope partitioning patch; it changes architecture boundaries more than runtime behavior.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-perfetto-Fix-C-standard-library-build-errors-with-Debian-13.patch`
- **Purpose:** Fix Perfetto build failures on Debian 13 toolchains due to missing standard headers.
- **Important symbols/configuration:**
  - Adds `#include <algorithm>` to `producer_support.cc`.
  - Adds `#include <optional>` to `sys_stats_data_source.h`.
- **Dependencies:** C++ standard library feature availability and stricter header requirements in newer compilers/libstdc++.
- **Integration role:** Unblocks container builds until upstream Perfetto version is updated (commit message says fixed in v48/v49).
- **Risks:** Very low; include-only patch. Minor risk is patch becoming obsolete/conflicting after dependency bump.
- **Study notes:** Classic downstream backport; should be removed once pinned Perfetto reaches fixed versions.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_BUILD.gn.patch`
- **Purpose:** Relax GN visibility for `skia_private` config.
- **Important symbols/configuration:** Changes `visibility = [ ":*" ]` to `visibility = [ "*" ]` in `BUILD.gn`.
- **Dependencies:** GN visibility rules and how downstream targets reference Skia internal config.
- **Integration role:** Allows wider target access to `skia_private`, likely needed by Mesa/CI integration targets outside the original local scope.
- **Risks:** Weaker encapsulation; internal config can leak to unintended targets and mask layering issues.
- **Study notes:** Small diff with broad policy impact; check if this can be narrowed later.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_fetch_gn.patch`
- **Purpose:** Modernize GN bootstrap script for Python 3 and current GN distribution endpoint/layout.
- **Important symbols/configuration:**
  - Replaces `urllib2`/SHA1 blob fetch flow with zip download from Chrome infra package endpoint.
  - Adds platform/CPU mapping via `platform.machine()`.
  - Extracts `gn`/`gn.exe` from zip and sets executable bits.
- **Dependencies:** Python runtime compatibility, Chrome infra package URL stability, zip extraction tooling in stdlib.
- **Integration role:** Keeps skqp toolchain bootstrap working in modern CI images where Python 2 and old GN URLs are unavailable.
- **Risks:**
  - Hardcoded `rev` can age out or mismatch expected GN behavior.
  - Narrow arch mapping may fail on uncommon CPU identifiers.
- **Study notes:** This patch removes integrity check-by-hash behavior from old script path; trust shifts to pinned revision endpoint.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_git-sync-deps.patch`
- **Purpose:** Update `git-sync-deps` for Python 3 and loosen dependency ref handling (not SHA-only), while improving checkout behavior.
- **Important symbols/configuration:**
  - `searchlist` includes `git.bat`.
  - Decode subprocess bytes (`toplevel.decode()`).
  - Replaces `execfile` with `exec(...)` wrapper for `Var`.
  - Replaces `basestring` with `str`.
  - Clone path uses `--no-checkout`, then explicit checkout.
  - Status output distinguishes changed vs unchanged (`>` vs `@`).
  - Error message now “please specify commit” (still split on `repo@ref`).
- **Dependencies:** Python 3 semantics, Git CLI behavior, DEPS file format assumptions.
- **Integration role:** Keeps Skia dependency sync usable in current environments and with broader ref styles.
- **Risks:**
  - Security/robustness concerns from `exec` on DEPS content remain.
  - “commit” wording may be stricter than actual accepted refs.
  - Behavior changes in clone/checkout flow may expose repos with unusual default states.
- **Study notes:** Functional modernization plus UX tweaks; not just syntax migration.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_gl.patch`
- **Purpose:** Correct skqp report accounting to include desktop GL backend separately from GLES/Vulkan.
- **Important symbols/configuration:**
  - Adds `gl` and `glErrorCount`.
  - Extends backend switch for `SkQP::SkiaBackend::kGL`.
  - HTML summary now reports GL, GLES, Vulkan error totals.
- **Dependencies:** `SkQP::RenderResult::fBackend` enum values and report generation path.
- **Integration role:** Improves test-report fidelity when GL backend runs are present.
- **Risks:** Low; reporting-only. Main risk is enum drift if backend names change.
- **Study notes:** Useful for mixed-backend CI triage where GL and GLES failures must be separated.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_include_cstdint.patch`
- **Purpose:** Fix missing integer type declarations in `SkSLString.h`.
- **Important symbols/configuration:** Adds `#include <cstdint>`.
- **Dependencies:** Compiler/header strictness and transitive include ordering.
- **Integration role:** Prevents fragile builds that previously relied on indirect inclusion of fixed-width integer types.
- **Risks:** Minimal; standard include hardening.
- **Study notes:** Typical portability patch for newer/stricter toolchains.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_is_clang.py.patch`
- **Purpose:** Fix GN script path resolution for clang detection helper.
- **Important symbols/configuration:** Changes `exec_script("gn/is_clang.py", ...)` to `exec_script("//gn/is_clang.py", ...)`.
- **Dependencies:** GN path semantics (`//` as source-root absolute).
- **Integration role:** Avoids failures when build file evaluation context makes relative `gn/...` ambiguous.
- **Risks:** Very low; path canonicalization.
- **Study notes:** Indicates prior build break likely from invocation directory differences.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/build-skqp_nima.patch`
- **Purpose:** Redirect Nima dependencies from googlesource mirror URLs to GitHub originals.
- **Important symbols/configuration:** In `DEPS`, swaps two repos:
  - `third_party/externals/Nima-Cpp`
  - `third_party/externals/Nima-Math-Cpp`
  while preserving pinned commit hashes.
- **Dependencies:** External repo availability/mirroring health, DEPS sync tooling.
- **Integration role:** Keeps dependency fetch working after upstream mirror disappearance.
- **Risks:** Supply-chain and availability profile changes when switching host; pinned hashes reduce drift risk.
- **Study notes:** Patch is effectively a targeted revert of a prior source-location migration.

---

### `sources/graphics/mesa/.gitlab-ci/container/patches/weston-no-xwm.patch`
- **Purpose:** Add build-time option to disable Xwayland WM decorations, avoiding cairo_xcb decoration paths.
- **Important symbols/configuration:**
  - New Meson option: `no-xwm-decorations` (boolean).
  - Sets `HAVE_NO_XWM_DECORATIONS` config define.
  - `xwayland/window-manager.c` adds many guards around frame/decor handling; allows `window->frame == NULL` flow.
- **Dependencies:** Meson options/config header propagation, Weston XWM frame/decor/cairo logic.
- **Integration role:** Enables leaner or dependency-constrained builds where decoration rendering is unwanted/unavailable.
- **Risks:**
  - Behavior/UI changes for Xwayland windows (no server-side decorations).
  - Potential edge-case regressions in input handling/state updates now gated on `window->frame`.
- **Study notes:** Patch is careful to prevent null-frame dereferences by adding checks in frame extents, draw, button/motion/enter/leave paths.

