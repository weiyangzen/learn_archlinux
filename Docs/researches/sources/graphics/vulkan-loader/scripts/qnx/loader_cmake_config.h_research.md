# Research: sources/graphics/vulkan-loader/scripts/qnx/loader_cmake_config.h

Source group: `group-021925-f2e5a6b69d4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-loader/scripts/qnx/Makefile`
- **Purpose:** Minimal entry makefile for QNX script subtree; delegates build traversal.
- **Important symbols/configuration:**
  - `LIST=OS` defines recursion target set.
  - `include recurse.mk` imports shared recursive build logic.
- **Dependencies:** Requires `recurse.mk` in include path and expected recursive build framework.
- **Integration role:** Entry point that hands control to common QNX recursive make infrastructure rather than defining build logic directly.
- **Risks:**
  - Behavior is opaque without `recurse.mk`; failures likely surface as missing include/target resolution.
  - `LIST=OS` is fragile if recursive conventions change upstream.
- **Study notes:** Trace `recurse.mk` and how `OS` maps to concrete directories/targets to understand actual build graph.

### `sources/graphics/vulkan-loader/scripts/qnx/README.md`
- **Purpose:** Explains why QNX has a modified Vulkan loader path and intended usage scenarios.
- **Important symbols/configuration:**
  - Loader on QNX uses **Screen Composition Manager** for layer/driver configuration instead of Linux-style `/etc` JSON discovery.
  - Notes legacy/transition use: pre-official Vulkan support testing and some current offscreen/compute Vulkan-SC use cases.
- **Dependencies:**
  - Runtime dependency on QNX Screen config stack (for standard mode).
  - External reference doc: QNX Screen configuration manual section for Vulkan/EGL settings.
- **Integration role:** Architectural context for why QNX scripts/build differ from default upstream loader assumptions.
- **Risks:**
  - Divergence from upstream loader behavior can cause feature drift or compatibility surprises.
  - Dual mode expectations (SCM-driven vs Linux-like loading) can create deployment confusion.
- **Study notes:** Confirm in code where configuration source switches happen (SCM vs filesystem), and whether both modes are still actively maintained.

### `sources/graphics/vulkan-loader/scripts/qnx/common.mk`
- **Purpose:** Core QNX build definition for producing `libvulkan.so` (SONAME/versioned Vulkan ICD loader library).
- **Important symbols/configuration:**
  - `ICD_ROOT=$(CURDIR)/../../../../..` anchors source tree root.
  - Include/source paths:
    - `scripts/gn`
    - `external/Vulkan-Headers/include`
    - `loader`, `loader/generated`
  - Library identity:
    - `SO_VERSION=1`
    - `NAME=vulkan`
    - `INSTALLDIR=usr/lib`
  - Source set includes loader core files (`loader.c`, `trampoline.c`, `terminator.c`, `settings.c`, etc.) plus `cJSON.c`.
  - Link/compile flags:
    - Strict undefined handling: `-Wl,--unresolved-symbols=report-all -Wl,--no-undefined`
    - PIC/visibility/warnings and QNX platform macros:
      - `-DVK_USE_PLATFORM_SCREEN_QNX=1`
      - `-DVK_ENABLE_BETA_EXTENSIONS`
  - `LIBS += m` for `pow()` used by cJSON.
- **Dependencies:**
  - QNX build system (`qconfig.mk`, `qtargets.mk`, `MKFILES_ROOT`).
  - Vulkan-Headers include tree.
  - Loader and generated sources in repo.
  - System math library (`libm`).
- **Integration role:** Main build contract binding upstream loader sources into a QNX-compatible shared library with platform-specific compilation defines.
- **Risks:**
  - Relative `ICD_ROOT` is path-fragile if script location changes.
  - Enabling beta extensions (`VK_ENABLE_BETA_EXTENSIONS`) may expose unstable API surface.
  - Heavy warning suppressions may hide real defects.
  - Strict no-undefined link policy can break builds when dependency/link ordering changes.
- **Study notes:** Verify generated sources lifecycle (how/when `loader/generated` is refreshed) and confirm ABI/versioning expectations around `SO_VERSION=1`.

### `sources/graphics/vulkan-loader/scripts/qnx/loader_cmake_config.h`
- **Purpose:** QNX-specific CMake config override indicating secure getenv variants are unavailable/disabled.
- **Important symbols/configuration:**
  - `#undef HAVE_SECURE_GETENV`
  - `#undef HAVE___SECURE_GETENV`
- **Dependencies:** Consumed by loader build/config logic that conditionally uses secure environment accessors.
- **Integration role:** Forces fallback code paths for environment variable handling on QNX.
- **Risks:**
  - Environment handling may be less hardened than secure-getenv-enabled platforms.
  - Behavior differences in privilege-sensitive execution contexts may exist.
- **Study notes:** Inspect `loader_environment.*` to confirm fallback semantics and whether privilege checks are replicated without secure APIs.

