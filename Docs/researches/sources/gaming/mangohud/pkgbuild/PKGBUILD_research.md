# Research: sources/gaming/mangohud/pkgbuild/PKGBUILD

Source group: `group-017898-6a9b02992f58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/mangohud/pkgbuild/PKGBUILD`

### Purpose
Arch Linux `PKGBUILD` for split packaging of MangoHud into:
- `mangohud` (64-bit main package with tools)
- `lib32-mangohud` (32-bit Vulkan layer artifacts for multilib use)

It builds from upstream git plus pinned vendored subproject tarballs/patches.

### Important symbols and configuration
- `pkgname=('mangohud' 'lib32-mangohud')`: split package output.
- `pkgver=0.8.3.r2.gee672429` + `pkgver()`:
  - Runtime version derived from `git describe --tags`, transformed to Arch-compatible format.
- `source=(...)`:
  - Upstream MangoHud + minhook from git.
  - Pinned versions for `imgui`, `spdlog`, Vulkan headers/util libs, `implot`, plus Meson wrap patches.
- `sha256sums`:
  - Git sources use `SKIP`; archive sources are checksummed.
- `_build_args`:
  - `-Dappend_libdir_mangohud=false`
  - `-Dwith_xnvctrl=disabled`
  - `-Dtests=disabled`
- `prepare()`:
  - Rebinds minhook submodule to local source tree.
  - Populates Meson `subprojects` via symlinks/copies.
- `build()`:
  - 64-bit build (`build64`) enables `mangoapp` and `mangohudctl`.
  - 32-bit build (`build32`) sets `CC/CXX -m32`, custom `PKG_CONFIG_PATH`, `LLVM_CONFIG`, disables app/ctl.
- `package_mangohud()` / `package_lib32-mangohud()`:
  - Install from respective build dirs.
  - `lib32` package removes `/usr/bin` and `/usr/share`, then reinstalls 32-bit implicit Vulkan layer JSON.

### Dependencies
- Build-time: `meson`, `gcc`, `git`, `pkgconf`, `vulkan-headers`, X11 headers/libs, etc.
- Runtime: GL/Vulkan stack (`glslang`, `libglvnd`, `glfw`) and Python plotting deps (`numpy`, `matplotlib`), plus XKB/XRandR and lib32 counterparts.
- Assumes multilib-capable toolchain/environment for 32-bit build.

### Integration role
- Provides Arch packaging glue between upstream Meson/submodule layout and distro split-package policy.
- Ensures both 64-bit and 32-bit MangoHud layers are installable for native + Proton/Wine gaming workflows.
- Replaces legacy `vulkan-mesa-layer-mango` package path.

### Risks / fragility
- Tracks MangoHud `master` branch; version is git-derived, so reproducibility and stability depend on upstream state at build time.
- `sha256sums='SKIP'` for git sources reduces source integrity guarantees vs pinned commits.
- Hardcoded paths/assumptions:
  - `/usr/bin/llvm-config32`
  - inclusion of `/usr/lib/i386-linux-gnu/pkgconfig` in `PKG_CONFIG_PATH`
- Manual subproject linking/copying is sensitive to upstream directory/layout changes.
- Manual reinstall of `MangoHud.x86.json` from build tree is brittle if output paths/names change.

### Study notes
- Verify whether upstream now supports fully pinned commit sources to improve reproducibility.
- Confirm if `i386-linux-gnu` pkg-config path is actually needed on target Arch build hosts.
- Review Meson options for `with_xnvctrl` and disabled tests to understand feature/test coverage tradeoffs.
- Check if 32-bit JSON install can be handled directly by Meson install rules to reduce packaging patchwork.

