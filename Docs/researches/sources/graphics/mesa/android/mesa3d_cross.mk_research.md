# Research: sources/graphics/mesa/android/mesa3d_cross.mk

Source group: `group-020572-eb84518ee73f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/android/Android.mk`

**Purpose**
- Top-level Android Make integration for Mesa when `BOARD_MESA3D_USES_MESON_BUILD=true`.
- Decides feature/library wiring from board config, then exposes Mesa outputs as vendor prebuilt `.so` modules for EGL/GLES/GBM/Vulkan.

**Important symbols and configuration**
- Build gate: `ifneq ($(filter true, $(BOARD_MESA3D_USES_MESON_BUILD)),)`.
- Driver selectors:
  - `BOARD_MESA3D_GALLIUM_DRIVERS`
  - `BOARD_MESA3D_VULKAN_DRIVERS`
  - `BOARD_MESA3D_BUILD_LIBGBM`
  - `BOARD_MESA3D_FORCE_SOFTPIPE`
- Meson metadata inputs:
  - `LIBDRM_VERSION` parsed from `external/libdrm/meson.build`.
  - `LLVM_VERSION_MAJOR` auto-detected from `external/llvm-project` or SwiftShader LLVM dir.
  - `MESON_GEN_PKGCONFIGS` synthesized dependency list for cross build.
- Vulkan HAL naming map: `MESA_VK_LIB_SUFFIX_*` (e.g., `amd -> radeon`, `swrast -> lvp`).
- Reusable module macro: `mesa3d-lib(name, subdir, source_var, export_headers)` creates prebuilt modules for primary and optional secondary arch.

**Dependencies**
- Shared libs: libc, libdl, libdrm(+driver-specific variants), libm, liblog, libcutils, libc++, libnativewindow, libsync, libhardware; conditional `libvulkan`, HIDL/mapper libs, `libui` (SDK >= 35).
- Static libs: `libexpat`, `libarect`, `libelf`, conditional `DirectX-Guids`, `libzstd`.
- Header libs: `libnativebase_headers`, `hwvulkan_headers`, conditional `DirectX-Headers`.
- LLVM linkage:
  - SwiftShader static LLVM (`libLLVM*_swiftshader`) or
  - shared `libLLVM<major>`.

**Integration role**
- Prepares all board/SDK/arch-conditioned inputs, then includes `mesa3d_cross.mk` once per ABI (`LOCAL_MULTILIB` and optional `TARGET_2ND_ARCH`).
- Publishes install artifacts as vendor modules:
  - `libgallium_dri`, `libEGL_mesa`, `libGLESv1_CM_mesa`, `libGLESv2_mesa`
  - `vulkan.<suffix>`
  - optional `libgbm(_mesa)` and `dri_gbm`.

**Risks**
- Heavy reliance on shell parsing (`grep/sed`) for versions; fragile if upstream file formats change.
- Driver-name remapping (`radeon` vs `amd`) can silently misroute Vulkan artifact naming if board values drift.
- Conditional LLVM stub behavior is subtle; wrong detection can cause link/runtime mismatch.
- SDK-conditional dependency branches (`>=30`, `>=35`) may break on platform API transitions.

**Study notes**
- Read together with `mesa3d_cross.mk`: this file defines *what* to build and package; cross file defines *how* Meson/Ninja is invoked.
- Track all `BOARD_MESA3D_*` variables from device/product makefiles to understand final module set.


## `sources/graphics/mesa/android/mesa3d_cross.mk`

**Purpose**
- Bridges AOSP Make internals to Meson cross-compilation for Mesa.
- Generates Meson cross config and fake pkg-config `.pc` files from Android build vars, runs Meson/Ninja, then exposes artifact paths back to Android.mk.

**Important symbols and configuration**
- Path and arch setup:
  - `AOSP_ABSOLUTE_PATH`, `relative-to-absolute`
  - `M_TARGET_PREFIX` (`my_2nd_arch_prefix`)
  - `MESA3D_LIB_DIR` (`lib`/`lib64`)
- Output roots:
  - `MESON_OUT_DIR`, `MESON_GEN_DIR`, `MESON_GEN_FILES_TARGET`
- Artifact vars:
  - `MESA3D_*_BIN` for Gallium/EGL/GLES/GBM and per-driver Vulkan bins.
- Meson invocation template `MESON_GEN_NINJA`:
  - sets Android platform, SDK version, gallium/vulkan driver lists, GBM path, EGL/LLVM toggles, and extra board args.
- Make-to-Meson flag translation:
  - `m-lld-flags`, `m-lld-flags-cleaned`
  - `m-cpp-flags`, `m-c-flags`, `filter-c-flags`
  - include normalization via `nospace-includes` and `abs-include`.

**Dependencies**
- Depends on many AOSP internal vars produced by `BUILD_SHARED_LIBRARY` include (`my_cc`, `my_cflags`, `built_*_libraries`, crt objects, etc.).
- Uses host tools: `meson`, `ninja`, `pkg-config`, `cp`, `find`.
- Optional LLVM stub subproject generated when `MESON_GEN_LLVM_STUB` is set.

**Integration role**
- Creates a dummy shared module solely to materialize AOSP compiler/linker internals.
- Writes `aosp_cross` with compiler/linker binaries and flags.
- Generates local `.pc` files for deps listed in `MESON_GEN_PKGCONFIGS`.
- Copies Mesa source tree to intermediates to avoid source timestamp churn, then builds/installs Meson outputs.
- Declares Make targets so Android prebuilt modules in `Android.mk` can depend on produced `.so` files.

**Risks**
- Tight coupling to non-public AOSP make internals; upstream build-system refactors can break variable availability/semantics.
- Flag cleaning/filtering may drop needed options or retain incompatible ones as toolchains evolve.
- Source tree copy (`cp -r`) and full `rm -rf` rebuild steps are costly and can hide incremental issues.
- `find -L` dependency on full tree may create large dependency graphs and sensitivity to symlink/layout quirks.

**Study notes**
- Key to debug failures: inspect generated `$(MESON_GEN_DIR)/aosp_cross` and synthesized `.pc` files first.
- If link failures occur, compare `m-lld-flags` vs `m-lld-flags-cleaned` output for removed/rewritten args.
- Understand this as an adaptation layer: Android Make computes toolchain context; Meson executes actual Mesa build with that transplanted context.

