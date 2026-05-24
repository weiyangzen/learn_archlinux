# Research: sources/graphics/mesa/.gitlab-ci/container/fedora/x86_64_build.sh

Source group: `group-020560-b0e1387810b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/.gitlab-ci/container/fedora/gitlab-ci.yml`

**Purpose**
Defines GitLab CI container build/use templates for the Fedora x86_64 Mesa build image, including image tag/version wiring and optional dependency on image-generation jobs.

**Important symbols / configuration**
- `fedora/x86_64_build` job:
  - Extends `.fdo.container-build@fedora` and `.container`.
  - `FDO_DISTRIBUTION_VERSION: 42` pins Fedora base version.
  - `MESA_IMAGE_TAG: ${FEDORA_X86_64_BUILD_TAG}` (anchor `&fedora-x86_64_build`) externalizes image versioning to tag vars.
  - `LLVM_VERSION: 20` (anchor `&fedora-x86_64-llvm`) standardizes toolchain major.
- `.use-fedora/x86_64_build` template:
  - Runner tag: `$FDO_RUNNER_JOB_PRIORITY_TAG_X86_64`.
  - Extends `.set-image` and sets:
    - `MESA_IMAGE_PATH: "fedora/x86_64_build"`
    - `MESA_IMAGE_TAG` and `LLVM_VERSION` from anchors.
  - `needs` includes optional `sanity` and optional `fedora/x86_64_build`.

**Dependencies**
- Relies on hidden templates (`.fdo.container-build@fedora`, `.container`, `.set-image`) defined elsewhere.
- Relies on external CI variables (`FEDORA_X86_64_BUILD_TAG`, runner tag variable).

**Integration role**
Acts as the contract between image production and downstream jobs: downstream jobs can use a stable image tag while still allowing pipeline runs where image build/sanity may be skipped or already available.

**Risks**
- Tag reuse without bumping can cause nondeterministic behavior over time (documented in comments).
- Drift between `LLVM_VERSION` here and actual installed LLVM in image script can break assumptions.
- Optional `needs` can hide missing fresh image builds if registry image is stale or inconsistent.

**Study notes**
- Comments encode policy: prefer tag bumps over deleting/replacing old images.
- Anchors (`&...` / `*...`) are used to keep build/use templates consistent; this is key for maintenance.


## FILE: `sources/graphics/mesa/.gitlab-ci/container/fedora/x86_64_build.sh`

**Purpose**
Builds the Fedora x86_64 CI image contents: installs toolchains/deps, builds/pins selected components, then removes ephemeral build-only packages to produce a lean runtime build image.

**Important symbols / configuration**
- `set -e` and `set -o xtrace`: fail-fast + verbose command tracing.
- Tag-coupling note: editing this script requires bumping `FEDORA_X86_64_BUILD_TAG` in `.gitlab-ci/image-tags.yml`.
- Package groups:
  - `EPHEMERAL`: temporary build helpers (autotools/cmake/git/pip/etc.) removed later.
  - `DEPS`: persistent Mesa/toolchain/runtime build deps (gcc/clang/llvm, Vulkan/X11/XCB/DRM related pkgconfig deps, Python build deps, SPIR-V stack).
- `dnf install ... --setopt=install_weak_deps=False`: reduces uncontrolled dependency expansion.
- Explicit pinned source build:
  - `XORGMACROS_VERSION=util-macros-1.19.0` fetched from X.Org releases and installed manually.
- Sequential sourced build helpers:
  - `container_pre_build.sh`
  - `install-meson.sh`
  - `build-rust.sh build`
  - `build-bindgen.sh`
  - `build-mold.sh`
  - `build-libdrm.sh`
  - `build-wayland.sh`
  - `container_post_build.sh`
- Cleanup: `dnf remove -y "${EPHEMERAL[@]}"`.

**Dependencies**
- Local CI helper scripts under `.gitlab-ci/container/`.
- Fedora `dnf` repositories for most packages.
- Network access to `xorg.freedesktop.org` for util-macros tarball.

**Integration role**
Implements the concrete filesystem/toolchain state for the `fedora/x86_64_build` image referenced by CI YAML templates and consumed by later Mesa build/test jobs.

**Risks**
- External tarball fetch introduces network/supply-chain/availability risk.
- Manual install of util-macros can diverge from distro package expectations.
- Mismatch risk between declared CI `LLVM_VERSION` and installed LLVM packages if distro changes package content.
- Removing `EPHEMERAL` assumes no runtime scripts depend on those tools later.

**Study notes**
- Script intentionally mixes distro packages with source-built pinned tools for determinism where needed.
- The “bump image tag when changed” rule is essential to keep CI reproducible across historic commits.
- Good candidate for dependency provenance review: especially sourced scripts (`build-*`) and tarball verification strategy.

