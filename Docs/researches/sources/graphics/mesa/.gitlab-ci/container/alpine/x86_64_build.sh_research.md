# Research: sources/graphics/mesa/.gitlab-ci/container/alpine/x86_64_build.sh

Source group: `group-020558-ca939af82d95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.gitlab-ci/container/alpine/gitlab-ci.yml`

**Purpose**
- Defines the Alpine-based CI container job template and concrete `x86_64` image build job used by Mesa pipelines.
- Encodes image-tag discipline so old commits don’t silently rebuild against newer toolchains.

**Important symbols / configuration**
- `.alpine/x86_64_build-base`: shared base extending `.fdo.container-build@alpine` and `.container`.
- `FDO_DISTRIBUTION_VERSION: "3.21"` and `FDO_BASE_IMAGE: alpine:$FDO_DISTRIBUTION_VERSION`.
- `alpine/x86_64_build`:
  - `MESA_IMAGE_TAG: ${ALPINE_X86_64_BUILD_TAG}` (anchor `&alpine-x86_64_build`)
  - `LLVM_VERSION: 19` (anchor `&alpine-llvm_version`)
- `.use-alpine/x86_64_build` consumer template:
  - sets `MESA_IMAGE_PATH`, reuses anchored tag/version
  - `needs` on `sanity` and `alpine/x86_64_build` as optional
  - runner tag via `$FDO_RUNNER_JOB_PRIORITY_TAG_X86_64`
- Rule-order constraint is explicitly documented:
  - `linkcheck-docs` must be evaluated before `deploy-docs`/`test-docs`.

**Dependencies**
- Depends on external/shared CI templates/jobs: `.fdo.container-build@alpine`, `.container`, `.set-image`, `sanity`, docs rule references.
- Depends on tag variable definition in image-tags config (`ALPINE_X86_64_BUILD_TAG`).

**Integration role**
- Produces/addresses the canonical Alpine build image and exposes a reusable `.use-*` entrypoint for downstream jobs to run with consistent toolchain and LLVM version.

**Risks**
- Reusing an old tag with rebuilt image can cause non-reproducible historical pipelines.
- Rule ordering is fragile; reordering can change docs pipeline behavior.
- Optional `needs` can hide missing producer jobs if consumers assume image availability.

**Study notes**
- Track where `ALPINE_X86_64_BUILD_TAG` is bumped and enforced.
- Cross-read shared templates to understand when image is pulled vs built.
- Verify how docs-rule references interact with pipeline source types (nightly vs deploy paths).

---

### `sources/graphics/mesa/.gitlab-ci/container/alpine/x86_64_build.sh`

**Purpose**
- Builds the Alpine `x86_64` CI container environment: installs build/toolchain deps, Python doc tooling, Meson/Rust/libdrm/Wayland stack, then trims artifacts.

**Important symbols / configuration**
- Header note: changing script requires bumping `ALPINE_X86_64_BUILD_TAG`.
- `set -e`, `set -o xtrace`: fail-fast and verbose execution.
- `DEPS` includes core Mesa build stack:
  - compilers/tooling (`gcc`, `g++`, `clang-dev`, `clang${LLVM_VERSION}-dev`, `llvm${LLVM_VERSION}-dev/static`, `cmake`, `ninja-build`, `mold`)
  - graphics/dev libs (`glslang`, `libclc-dev`, `spirv-*`, `vulkan-headers`, `libva-dev`, `libpciaccess-dev`, `elfutils-dev`)
  - Python bits (`py3-*`, `python3-dev`, `pip`)
- Adds Ninja path via `/etc/profile.d/ninja-path.sh`.
- Pins Python docs tools: `sphinx===8.2.3`, `hawkmoth===0.19.0`.
- Sources shared build stages:
  - `container_pre_build.sh`
  - `install-meson.sh`
  - `build-rust.sh build`
  - `build-libdrm.sh`
  - `build-wayland.sh` with `EXTRA_MESON_ARGS='--prefix=/usr'`
- Cleanup:
  - prunes `/usr/share/clc` to keep only `spirv-mesa3d-.spv` and `spirv64-mesa3d-.spv`
  - removes `EPHEMERAL` packages (currently empty)
  - runs `container_post_build.sh`.

**Dependencies**
- Alpine package manager (`apk`) and package availability for the selected distro version.
- `LLVM_VERSION` supplied by CI YAML.
- Multiple internal helper scripts under `.gitlab-ci/container/`.
- Network/package indices and PyPI for `pip3 install`.

**Integration role**
- Concrete implementation behind the `alpine/x86_64_build` image job; defines actual runtime/toolchain contents used by downstream compile/test/doc jobs.

**Risks**
- Version skew: Alpine repo changes or PyPI package changes can break reproducibility despite pins.
- Dual clang packages (`clang-dev` and versioned clang dev) may introduce ABI/tool resolution ambiguity.
- Cleanup pattern in `/usr/share/clc` is aggressive; filename changes upstream could delete needed binaries.
- `EPHEMERAL` is empty, so `apk del` is currently a no-op; intent for temporary deps is not being used.

**Study notes**
- Validate which jobs require pinned Sphinx/Hawkmoth and whether lockfiles exist elsewhere.
- Check helper scripts for additional compilers/libs built from source (Rust/libdrm/Wayland versions matter).
- Confirm `LLVM_VERSION=19` compatibility with `spirv-llvm-translator-dev` package in Alpine 3.21.

