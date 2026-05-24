# Research: sources/gaming/mangohud/.github/workflows/build-package.yml

Source group: `group-017889-e67741625b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/.github/workflows/arch-package.yml`
- **Purpose:** Manual Arch Linux package build (`workflow_dispatch`) inside `archlinux:latest`, then attach built `.tar.zst` packages to an existing GitHub release tag.
- **Important symbols/config:**
  - Job: `build-arch-pkg` on `ubuntu-latest` with Arch container.
  - Enables `[multilib]` in `/etc/pacman.conf`.
  - Computes `pkgver` from `git describe --tags` and rewrites `pkgbuild/PKGBUILD`.
  - Uses `hub release edit` with `GITHUB_TOKEN`; tag from `${GITHUB_REF##*/}`.
- **Dependencies:**
  - Actions: `actions/checkout@v3`.
  - System/tools: `base-devel`, `meson`, `python-mako`, `glslang`, `hub`, `python-numpy`, `python-matplotlib`, `sudo`, `git`.
  - Relies on local `pkgbuild/PKGBUILD` and `makepkg`.
- **Integration role:** Produces Arch-native release artifacts and publishes them to the project’s release entry.
- **Risks:**
  - Mutable base image (`archlinux:latest`) and full `pacman -Syu` reduce reproducibility.
  - `sed` rewrite of `PKGBUILD` is fragile if format changes.
  - Upload step assumes matching files exist (`./pkgbuild/*mangohud*.tar.zst`) and release tag already exists.
- **Study notes:** Check `pkgbuild/PKGBUILD` versioning expectations and whether release creation is guaranteed before this workflow is run.

## `sources/gaming/mangohud/.github/workflows/build-package.yml`
- **Purpose:** On release publish, build binary release packages on Ubuntu 24.04 and upload them to the GitHub release.
- **Important symbols/config:**
  - Trigger: `release: [published]`.
  - Installs i386 arch and mixed 64/32-bit deps.
  - Runs `./build-source.sh` then `./build.sh build -Dwerror=true package release`.
  - Uploads `./build/*.tar.*` via `gh release upload ... --clobber`.
  - “Prepare Artifact Git Info” uses legacy `##[set-output ...]`.
- **Dependencies:**
  - Actions: `actions/checkout@v3`, `actions/upload-artifact@v4`.
  - Build stack: `meson`, `ninja`, `pkgconf/pkg-config`, `python3-mako`, Mesa/X11/Wayland/DBus/NVIDIA headers.
  - External download: old `glslangValidator` zip from Khronos GitHub release.
- **Integration role:** Main release packaging pipeline for Ubuntu-hosted builds and release asset publication.
- **Risks:**
  - `set-output` is deprecated; also step has no `id`, but artifact step references `steps.git-vars.outputs...` (likely broken output wiring).
  - Pull-request branch logic is dead under `release` trigger.
  - External binary download pin is old and could disappear.
- **Study notes:** Verify current `build.sh` output naming and fix step output mechanism (`$GITHUB_OUTPUT` + `id`).

## `sources/gaming/mangohud/.github/workflows/build-source.yml`
- **Purpose:** Build source tarballs manually or on release publication, then attach source archives to release.
- **Important symbols/config:**
  - Triggers: `workflow_dispatch`, `release: published`.
  - Runs `./build-source.sh`, collects `./MangoHud-*-Source*.tar.*`.
  - Uses `hub release edit` to attach assets.
- **Dependencies:**
  - Actions: `actions/checkout@v3`, `actions/upload-artifact@v4`.
  - Ubuntu packages: compiler toolchain, Meson/Ninja, `glslang-tools`, `hub`, X11/Wayland/DBus/NVIDIA dev libs.
- **Integration role:** Source-distribution artifact producer, complementary to binary package workflows.
- **Risks:**
  - Upload artifact step references nonexistent `steps.git-vars.outputs.artifact-metadata` (same wiring issue as above).
  - Artifact path (`.../build/MangoHud-*tar.gz`) may not match source tar output location.
  - Uses `hub` (legacy) rather than unified `gh` CLI used elsewhere.
- **Study notes:** Confirm `build-source.sh` actual output directory/pattern and align artifact upload path/naming.

## `sources/gaming/mangohud/.github/workflows/mingw.yml`
- **Purpose:** CI compile check for MinGW cross-build on pushes/PRs.
- **Important symbols/config:**
  - Trigger: `[push, pull_request]`.
  - Arch container install: `mingw-w64-gcc`, `mingw-w64-headers`, `meson`, `glslang`, `python-mako`.
  - Configure with `meson setup --cross-file mingw64.txt build64`; build via `ninja -C build64`.
- **Dependencies:**
  - `actions/checkout@v3`.
  - Requires repo cross file `mingw64.txt`.
- **Integration role:** Early detection of Windows cross-compilation breakage.
- **Risks:**
  - No test/install/package stage; only compile success is validated.
  - Uses rolling Arch updates (`pacman -Syu`) with reproducibility variability.
- **Study notes:** Inspect `mingw64.txt` and Meson options to see which MangoHud features are intentionally disabled/enabled on MinGW.

## `sources/gaming/mangohud/.github/workflows/param-check.yml`
- **Purpose:** Guard consistency of parameter definitions/docs when key files change.
- **Important symbols/config:**
  - Triggered only when `src/overlay_params.h`, `README.md`, or `data/MangoHud.conf` change.
  - Runs `tests/params.py` under Python `3.11.2`.
- **Dependencies:**
  - `actions/checkout@v3`, `actions/setup-python@v4`.
  - Local script: `tests/params.py`.
- **Integration role:** Lightweight semantic/documentation consistency gate focused on user-exposed parameters.
- **Risks:**
  - Narrow path filter may miss related changes outside listed files.
  - No explicit Python dependency install; script must rely on stdlib or preinstalled packages.
- **Study notes:** Review `tests/params.py` assertions to understand exact policy (doc sync, defaults, formatting, etc.).

## `sources/gaming/mangohud/.github/workflows/ubuntu.yml`
- **Purpose:** Primary Linux CI build-and-install test matrix across `clang` and `gcc` on Ubuntu 24.04.
- **Important symbols/config:**
  - Trigger: `[push, pull_request]`.
  - Matrix: `compiler: [clang, gcc]`.
  - Meson config enables docs, X11, Wayland, DBus, `mangoapp`, `mangohudctl`, tests, and `--werror`.
  - Build command: `meson compile ... || ninja ...` fallback.
- **Dependencies:**
  - `actions/checkout@v3`.
  - Build/test libs: `appstream`, `glslang-tools`, `libcmocka-dev`, Mesa, Wayland/XKB, DBus, GLFW, NVIDIA control, Meson/Ninja/Python packaging tools.
- **Integration role:** Baseline quality gate for feature-complete Linux build across compilers.
- **Risks:**
  - Fallback `|| ninja` can mask issues in preferred Meson invocation.
  - Unpinned package versions and action versions (`@v3`) may cause drift.
  - Multi-line `run:` for Meson configure is style-sensitive; verify command folding remains correct.
- **Study notes:** Correlate enabled Meson flags with `meson_options.txt` to confirm CI coverage matches intended supported feature set.

