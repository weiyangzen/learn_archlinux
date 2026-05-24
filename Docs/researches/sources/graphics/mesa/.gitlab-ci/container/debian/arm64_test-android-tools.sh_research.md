# Research: sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-android-tools.sh

Source group: `group-020559-fc1a11baec8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/android_build.sh`
- **Purpose:** Build Debian Android cross-build container content: NDK toolchains, Rust targets, libdrm/libelf for Android arches, Android LLVM artifacts, bindgen tooling.
- **Important symbols/config:** `ANDROID_NDK_VERSION`, `ANDROID_SDK_VERSION`, `LIBELF_VERSION`, per-arch loops (`x86_64`, `i686`, `aarch64`, `arm-linux-androideabi`), generated Meson cross files, explicit MD5 check for libelf tarball.
- **Dependencies:** `autoconf`, `rdfind`, `unzip`, curl downloads from Google + fossies, many sourced helper scripts (`build-libdrm.sh`, `build-android-x86_64-llvm.sh`, `build-bindgen.sh`).
- **Integration role:** Produces Android-capable build image used by CI jobs that cross-compile Mesa components for Android.
- **Risks/study notes:** External mirrors are a supply-chain surface (libelf mitigated via checksum; NDK not checksum-verified here); repeated `export CC` and duplicated `unset CC` are minor script hygiene issues; relies heavily on helper scripts for correctness.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm32_test-base.sh`
- **Purpose:** Thin arch wrapper for armhf test-base image build.
- **Important symbols/config:** `DEBIAN_ARCH=armhf`.
- **Dependencies:** `.gitlab-ci/container/debian/test-base.sh`.
- **Integration role:** Selects ARMv7 variant of generic Debian test base pipeline.
- **Risks/study notes:** No local logic; behavior entirely inherited from `test-base.sh`.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm32_test-gl.sh`
- **Purpose:** Thin armhf wrapper for GL test container.
- **Important symbols/config:** `DEBIAN_ARCH="armhf"`.
- **Dependencies:** `test-gl.sh`.
- **Integration role:** Enables ARM32 GL test image specialization.
- **Risks/study notes:** All feature/risk surface is in shared script.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm32_test-vk.sh`
- **Purpose:** Thin armhf wrapper for Vulkan test container.
- **Important symbols/config:** `DEBIAN_ARCH="armhf"`.
- **Dependencies:** `test-vk.sh`.
- **Integration role:** ARM32 Vulkan image entrypoint (even though pipeline rules currently disable arm32 VK jobs elsewhere).
- **Risks/study notes:** Wrapper can drift from CI enablement state if yaml rules change.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_build.sh`
- **Purpose:** Build arm64-hosted Debian build image with Mesa toolchain dependencies and generated artifacts.
- **Important symbols/config:** requires `LLVM_VERSION`; sets `arch=armhf` for cross build flow; uses gfx-ci apt repo keyed by `PKG_REPO_REV`; installs/purges `EPHEMERAL`.
- **Dependencies:** apt package set (clang/llvm, glslang, Vulkan/X11/Wayland libs, Python tooling), helper scripts (`cross_build.sh`, `build-mold.sh`, `build-llvm-spirv.sh`, `build-libclc.sh`, `build-rust.sh`, `build-bindgen.sh`), `ci-fairy`.
- **Integration role:** Produces ARM64 build image used by non-x86 runners and downstream jobs.
- **Risks/study notes:** Cross-build target choice (`arch=armhf`) is non-obvious and worth tracing in `cross_build.sh`; uses trusted apt repo stanza (`trusted=yes`).

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-android-tools.sh`
- **Purpose:** Configure an x86_64 build-container variant that produces arm64 Android test tools.
- **Important symbols/config:** `ANDROID_ARCH=arm64`, `BUILD_CONTAINER=true`, `TEST_CONTAINER=false`, `DEBIAN_ARCH=amd64`.
- **Dependencies:** `test-android.sh`.
- **Integration role:** Builds artifacts (ANGLE/dEQP/etc.) for later consumption by arm64 Android test image.
- **Risks/study notes:** Correctness depends on S3 handoff path/tag consistency in shared script.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-android.sh`
- **Purpose:** Configure arm64 runtime Android test image variant.
- **Important symbols/config:** `ANDROID_ARCH=arm64`, `BUILD_CONTAINER=false`, `TEST_CONTAINER=true`, `DEBIAN_ARCH=arm64`.
- **Dependencies:** `test-android.sh`.
- **Integration role:** Runtime image that downloads prebuilt tools rather than compiling locally.
- **Risks/study notes:** Sensitive to artifact availability uploaded by the tools image.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-base.sh`
- **Purpose:** Thin arm64 wrapper for common test base image.
- **Important symbols/config:** `DEBIAN_ARCH=arm64`.
- **Dependencies:** `test-base.sh`.
- **Integration role:** AArch64 base image selector.
- **Risks/study notes:** No local logic.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-gl.sh`
- **Purpose:** Thin arm64 GL test wrapper.
- **Important symbols/config:** `DEBIAN_ARCH="arm64"`.
- **Dependencies:** `test-gl.sh`.
- **Integration role:** AArch64 GL image selector.
- **Risks/study notes:** No local logic.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/arm64_test-vk.sh`
- **Purpose:** Thin arm64 Vulkan test wrapper.
- **Important symbols/config:** `DEBIAN_ARCH="arm64"`.
- **Dependencies:** `test-vk.sh`.
- **Integration role:** AArch64 Vulkan image selector.
- **Risks/study notes:** No local logic.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/baremetal_arm32_test-gl.sh`
- **Purpose:** Baremetal ARM32 GL test wrapper.
- **Important symbols/config:** `arch=armhf`, `set -e`.
- **Dependencies:** `baremetal_arm_test.sh`.
- **Integration role:** Parameterizes shared baremetal image build for armhf.
- **Risks/study notes:** Any failure/behavior comes from shared script.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/baremetal_arm64_test-gl.sh`
- **Purpose:** Baremetal ARM64 GL test wrapper.
- **Important symbols/config:** `arch=arm64`.
- **Dependencies:** `baremetal_arm_test.sh`.
- **Integration role:** Parameterizes shared baremetal build for arm64 GL context.
- **Risks/study notes:** No per-GL logic here despite filename; handled downstream by job/tag wiring.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/baremetal_arm64_test-vk.sh`
- **Purpose:** Baremetal ARM64 VK test wrapper.
- **Important symbols/config:** `arch=arm64`.
- **Dependencies:** `baremetal_arm_test.sh`.
- **Integration role:** Parameterizes shared baremetal build for arm64 VK jobs.
- **Risks/study notes:** Same script path as GL wrapper; distinction is at CI job layer.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/baremetal_arm_test.sh`
- **Purpose:** Build Debian image payload for ARM baremetal testing infrastructure.
- **Important symbols/config:** uses externally-set `arch`; installs SNMP/serial/network tooling; adds gfx-ci apt repo via `PKG_REPO_REV`; fetches `SNMPv2-SMI.txt`.
- **Dependencies:** `setup-test-env.sh`, apt packages (`cpio`, `openssh-server`, `python3-serial`, etc.), `baremetal_build.sh`.
- **Integration role:** Common substrate for arm32/arm64 baremetal test container jobs.
- **Risks/study notes:** Pulls raw MIB file from GitHub without checksum; trusted apt repo mode broadens trust boundary.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/gitlab-ci.yml`
- **Purpose:** Defines Debian container image build matrix, tags, inheritance, and job wiring for Mesa CI.
- **Important symbols/config:** anchor-driven tags (`DEBIAN_*_TAG`, `PKG_REPO_REV`), `LLVM_VERSION` per image family, `.android-variables` (`ANDROID_NDK_VERSION=r29`, `ANDROID_SDK_VERSION=35`, Cuttlefish build identifiers), `needs` chains.
- **Dependencies:** Shared CI templates (`.fdo.container-build@debian`, `.container`, `.set-image*`, `.container-builds-*`) and all shell entrypoint scripts in this directory.
- **Integration role:** Central orchestration contract between image build scripts and downstream test/build jobs across x86_64, armhf, arm64, ppc64el, riscv64, s390x, Android, and baremetal variants.
- **Risks/study notes:** Tag bump discipline is critical for reproducibility; mixed host/target LLVM variables can be confusing; optional `needs` reduce hard-fail coupling but can hide missing image refresh issues.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/llvm-snapshot.gpg.key`
- **Purpose:** PGP public key material for LLVM apt snapshot repo trust.
- **Important symbols/config:** armored key block (Sylvestre Ledru identity).
- **Dependencies:** Intended for apt repo signing validation contexts.
- **Integration role:** Local key asset for deterministic CI repo bootstrap (though current script also supports fetching key via curl).
- **Risks/study notes:** Must be rotated/validated when upstream key changes; stale keys can silently break repo setup.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/maybe-add-llvm-repo.sh`
- **Purpose:** Conditionally add upstream LLVM apt repo when distro LLVM doesn’t match required version.
- **Important symbols/config:** case on `${FDO_DISTRIBUTION_VERSION%-*},${LLVM_VERSION}`; special-cases `trixie,19` as no extra repo needed; emits `LLVM_APT_REPO`.
- **Dependencies:** `curl`, `apt-key`, `/etc/apt/sources.list.d/`.
- **Integration role:** Shared helper used by base/build/test scripts to keep LLVM provisioning uniform.
- **Risks/study notes:** `apt-key` is deprecated; key fetched over network at runtime; trusted repo declaration increases risk if repo compromised.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/ppc64el_build.sh`
- **Purpose:** Thin wrapper for ppc64el cross-build image.
- **Important symbols/config:** `arch=ppc64el`.
- **Dependencies:** `cross_build.sh`.
- **Integration role:** Hooks architecture into common cross-build flow.
- **Risks/study notes:** No local error handling/setup; assumes shared script initializes environment.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/riscv64_build.sh`
- **Purpose:** Build riscv64 cross-build image with mold prebuild step.
- **Important symbols/config:** `arch=riscv64`, ephemeral `libssl-dev`.
- **Dependencies:** `setup-test-env.sh`, `build-mold.sh`, `cross_build.sh`.
- **Integration role:** Adds riscv64 lane to multi-arch Debian build matrix.
- **Risks/study notes:** Minimal package prep means shared scripts must supply most dependencies.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/s390x_build.sh`
- **Purpose:** Build s390x cross-build image with mold prebuild step.
- **Important symbols/config:** `arch=s390x`, ephemeral `libssl-dev`.
- **Dependencies:** `setup-test-env.sh`, `build-mold.sh`, `cross_build.sh`.
- **Integration role:** Adds s390x lane to cross-build matrix.
- **Risks/study notes:** Same operational assumptions as riscv64 wrapper.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/test-android.sh`
- **Purpose:** Shared Android test/build container script supporting three variants (x86_64 full, arm64-tools build, arm64 runtime).
- **Important symbols/config:** control booleans `BUILD_CONTAINER`/`TEST_CONTAINER`; arch mapping (`ANDROID_ARCH` -> `RUST_TARGET`/`ANDROID_ABI`/`ANGLE_ARCH`); NDK download by `ANDROID_NDK_VERSION`; Cuttlefish/CTS download and S3 artifact upload paths keyed by `DEBIAN_TEST_ANDROID_TAG`.
- **Dependencies:** large apt set by mode, helper scripts (`build-angle.sh`, `build-rust.sh`, `build-deqp*.sh`, `build-android-cts.sh`, `strip-rootfs.sh`), S3 via `ci-fairy`, Google NDK and project S3 buckets.
- **Integration role:** Core logic behind all Debian Android test-related images and artifact transfer between tools/runtime containers.
- **Risks/study notes:** Complex mode branching increases regression risk; remote artifact coupling can fail late; downloads generally not checksum-pinned; cleanup intentionally removes CTS from arm64 image for size.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/test-base.sh`
- **Purpose:** Build common Debian test-base image with broad runtime + build tools and prebuilt auxiliary tools.
- **Important symbols/config:** requires `LLVM_VERSION`; installs gfx-ci repo and optional LLVM repo; large `EPHEMERAL`/`DEPS`/`HW_DEPS` sets; purges build deps and uninstalls rustup at end.
- **Dependencies:** many system libs/tools, `ci-fairy`, `yq`, helper build scripts (`build-kdl`, `build-mold`, `build-llvm-spirv`, `build-libclc`, `build-weston`, `build-xwayland`, `build-crosvm`, etc.).
- **Integration role:** Foundational image inherited by GL/VK/Android/Video test images and arch-specific wrappers.
- **Risks/study notes:** Very broad dependency surface can affect reproducibility and image size; special `sysvinit-core libelogind0` install indicates systemd conflict handling; armhf conditional skips crosvm due to type-size issue.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/test-gl.sh`
- **Purpose:** Build GL-focused test image additions (ANGLE, piglit, dEQP GL/GLES, SKQP, validation layers).
- **Important symbols/config:** `LLVM_VERSION` required; detailed `PIGLIT_OPTS`; armhf conditionals skip ANGLE/SKQP.
- **Dependencies:** GL-related dev libs, Meson/CMake toolchain, helper scripts (`build-angle.sh`, `build-piglit.sh`, `build-deqp.sh`, `build-vulkan-validation.sh`, `build-skqp.sh`).
- **Integration role:** Extends test base into GL validation environment for CI.
- **Risks/study notes:** Large test-suite builds are expensive; architecture gating prevents unsupported paths but may hide armhf parity gaps.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/test-vk.sh`
- **Purpose:** Build Vulkan-focused test image additions (dEQP VK variants, Fossilize, gfxreconstruct, Wine, VKD3D-Proton).
- **Important symbols/config:** conditional Wine stack excluded on armhf; `DEQP_API=VK-main` only on amd64.
- **Dependencies:** Vulkan/X11/Wayland-related dev packages, Python build deps, helper scripts (`build-deqp.sh`, `build-fossilize.sh`, `build-gfxreconstruct.sh`, `build-wine.sh`, `build-vkd3d-proton.sh`).
- **Integration role:** Extends test base into Vulkan validation and translation stack environment.
- **Risks/study notes:** Wine dependency branch makes arch behavior materially different; artifact/runtime drift across arches should be watched.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/winehq.gpg.key`
- **Purpose:** PGP public key for WineHQ package signing trust.
- **Important symbols/config:** armored WineHQ key block.
- **Dependencies:** Used when enabling Wine package repositories in related build logic.
- **Integration role:** Security asset for authenticated package ingestion.
- **Risks/study notes:** Key expiry/rotation can break installs; ensure consumer scripts use it consistently.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_32_build.sh`
- **Purpose:** Thin wrapper for i386 cross-build.
- **Important symbols/config:** `arch=i386`.
- **Dependencies:** `cross_build.sh`.
- **Integration role:** Enables 32-bit x86 cross-build image creation from shared flow.
- **Risks/study notes:** No local validation; relies entirely on shared cross-build behavior.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_build-base.sh`
- **Purpose:** Build base x86_64 Debian build image used by many downstream build images.
- **Important symbols/config:** requires `LLVM_VERSION`; adds gfx-ci repo and conditional LLVM repo; installs broad dev/tool deps; installs Meson and Rust; builds llvm-spirv/libclc.
- **Dependencies:** apt packages (clang/llvm, build essentials, libs), helper scripts (`build-llvm-spirv.sh`, `build-libclc.sh`, `install-meson.sh`, `build-rust.sh`, `container_post_build.sh`), `ci-fairy`.
- **Integration role:** Base layer for x86_64 build, cross-build, Android build images.
- **Risks/study notes:** Empty `EPHEMERAL` means little cleanup benefit; reproducibility sensitive to external repos and commit-pinned template package.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_build.sh`
- **Purpose:** Build main x86_64 Mesa build image on top of base, adding specific build-time components.
- **Important symbols/config:** installs `DEPS` + ephemeral autotools/ssl stack; pins `util-macros-1.19.0` from Xorg tarballs; builds mold, shader-db, directx-headers, bindgen.
- **Dependencies:** helper scripts above plus curl/tar/autotools toolchain.
- **Integration role:** Primary x86_64 build image used for Mesa compilation jobs.
- **Risks/study notes:** External tarball download lacks explicit checksum; xorg macro version pin is deliberate but manual to maintain.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_test-android.sh`
- **Purpose:** Wrapper enabling combined build+test Android container for x86_64.
- **Important symbols/config:** `ANDROID_ARCH=x86_64`, `BUILD_CONTAINER=true`, `TEST_CONTAINER=true`, `DEBIAN_ARCH=amd64`.
- **Dependencies:** `test-android.sh`.
- **Integration role:** Full-featured Android test image path for x86 shared runners.
- **Risks/study notes:** Heaviest variant; image size/time likely largest among Android flavors.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_test-base.sh`
- **Purpose:** Thin amd64 wrapper for test base.
- **Important symbols/config:** `DEBIAN_ARCH=amd64`.
- **Dependencies:** `test-base.sh`.
- **Integration role:** Standard x86_64 test-base selector.
- **Risks/study notes:** No local logic.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_test-gl.sh`
- **Purpose:** Thin amd64 wrapper for GL test image.
- **Important symbols/config:** `DEBIAN_ARCH="amd64"`.
- **Dependencies:** `test-gl.sh`.
- **Integration role:** Standard x86_64 GL selector.
- **Risks/study notes:** No local logic.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_test-video.sh`
- **Purpose:** Build video-focused x86_64 test image extras (GStreamer/VAAPI tools + fluster).
- **Important symbols/config:** installs `gstreamer1.0-vaapi` separately due to systemd dep conflict note; small ephemeral build set; runs `build-va-tools.sh` and `build-fluster.sh`.
- **Dependencies:** GStreamer runtime packages, VA libs, helper scripts, standard pre/post build hooks.
- **Integration role:** Dedicated image for video decode/encode validation jobs.
- **Risks/study notes:** Multimedia package ecosystem changes can cause frequent breakage; size trimming delegated to `strip-rootfs.sh`.

### FILE: `sources/graphics/mesa/.gitlab-ci/container/debian/x86_64_test-vk.sh`
- **Purpose:** Thin amd64 wrapper for Vulkan test image.
- **Important symbols/config:** `DEBIAN_ARCH="amd64"`.
- **Dependencies:** `test-vk.sh`.
- **Integration role:** Standard x86_64 Vulkan selector.
- **Risks/study notes:** No local logic.

