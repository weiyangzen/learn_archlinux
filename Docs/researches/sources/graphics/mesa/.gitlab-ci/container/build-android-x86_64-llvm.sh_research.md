# Research: sources/graphics/mesa/.gitlab-ci/container/build-android-x86_64-llvm.sh

Source group: `group-020557-ed130ced5736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/.gitlab-ci/container/baremetal_build.sh`
- **Purpose:** Fetches a prebuilt LAVA rootfs tarball from S3, extracts it into `/rootfs-$arch`, and (for `arm64`) fetches kernel `Image` artifacts.
- **Important symbols/config:** `S3_BASE_PATH`, `LAVA_DISTRIBUTION_TAG`, `ARTIFACTS_PATH`, `KERNEL_IMAGE_BASE`, `arch`.
- **Dependencies:** `find_s3_project_artifact`, `curl-with-retry`, `tar --zstd`; prior scripts must set `arch`.
- **Integration role:** Prepares bare-metal test filesystem and kernel payloads for later CI/LAVA jobs.
- **Risks/study notes:** Assumes S3 artifact exists and `arch` is valid; minimal validation around URL/content integrity.

### `sources/graphics/mesa/.gitlab-ci/container/build-android-cts.sh`
- **Purpose:** Obtains Android CTS, trims to selected modules, repacks as `.tar.zst`, and caches to S3.
- **Important symbols/config:** `ANDROID_CTS_MODULES`, `ANDROID_CTS_VERSION`, `ANDROID_ARCH`→`ANDROID_CTS_ARCH`, `ANDROID_CTS_TAG`, `ARTIFACT_PATH`.
- **Dependencies:** Google CTS download, `unzip`, `ci-fairy s3cp`, `find_s3_project_artifact`, `tar --zstd`.
- **Integration role:** Produces reproducible, smaller CTS payload consumed by Android CTS CI jobs.
- **Risks/study notes:** Module filter uses grep/xargs delete; fragile if module names change. Arm64 JDK replacement is special-case behavior to track.

### `sources/graphics/mesa/.gitlab-ci/container/build-android-x86_64-llvm.sh`
- **Purpose:** Builds and caches an Android-targeted x86_64 LLVM install from `llvm-project`.
- **Important symbols/config:** Required envs (`ANDROID_*`, `S3_*`), `ANDROID_LLVM_ARTIFACT_NAME`, CMake flags for Android toolchain/targets.
- **Dependencies:** NDK zip download, git clone of llvm-project, `cmake+ninja`, S3 cache helpers.
- **Integration role:** Avoids rebuilding LLVM libraries for Android when artifact already exists.
- **Risks/study notes:** `git checkout ... || true` can mask checkout issues; many hardcoded flags imply toolchain compatibility sensitivity.

### `sources/graphics/mesa/.gitlab-ci/container/build-angle.sh`
- **Purpose:** Builds ANGLE shared libs for Linux/Android with tightly pinned revisions and reduced dependency checkout.
- **Important symbols/config:** `ANGLE_REV`, `DEPOT_REV`, `ANGLE_TARGET`, `ANGLE_ARCH`, generated `out/Release/args.gn`, sed-based config edits.
- **Dependencies:** `depot_tools`/`gclient`, Chromium GN/Ninja flow, clang/llvm env wiring.
- **Integration role:** Supplies `/angle/lib*.so*` for GL/VK-related test images.
- **Risks/study notes:** Heavy patching (`sed` on upstream build files) is brittle across upstream changes; arch-specific BTI/PAC workaround is easy to regress.

### `sources/graphics/mesa/.gitlab-ci/container/build-apitrace.sh`
- **Purpose:** Builds `apitrace` and `eglretrace` from a pinned commit, strips artifacts, prunes source tree.
- **Important symbols/config:** `APITRACE_VERSION`, `ENABLE_GUI=False`, `ENABLE_WAFFLE=on`, optional `EXTRA_CMAKE_ARGS`.
- **Dependencies:** GitHub repo + submodules, CMake/Ninja, `strip`.
- **Integration role:** Provides trace/retrace tooling in test container baseline.
- **Risks/study notes:** Keeps only binaries in-place; any later tooling expecting source/submodules will fail.

### `sources/graphics/mesa/.gitlab-ci/container/build-bindgen.sh`
- **Purpose:** Installs pinned `bindgen-cli` and `cbindgen` via cargo.
- **Important symbols/config:** `BINDGEN_VER=0.71.1`, `CBINDGEN_VER=0.26.0`, `RUSTFLAGS='-L native=/usr/local/lib'`.
- **Dependencies:** Rust/cargo toolchain, network crates.io access.
- **Integration role:** Ensures deterministic Rust/C FFI generation tools in build images.
- **Risks/study notes:** Cargo install from registry can still vary if lock handling or transitive ecosystem issues occur.

### `sources/graphics/mesa/.gitlab-ci/container/build-crosvm.sh`
- **Purpose:** Builds crosvm and installs it with system virglrenderer/minigbm integration.
- **Important symbols/config:** `CROSVM_VERSION`, `VIRGLRENDERER_VERSION`, cargo features (`default-no-sandbox gpu x virgl_renderer`), removes `rust-toolchain`.
- **Dependencies:** Chromium crosvm repo, virglrenderer repo, meson, cargo.
- **Integration role:** Adds virtualized GPU test runtime component into CI images.
- **Risks/study notes:** Submodule + external virgl pin mismatch risk; removing upstream `rust-toolchain` shifts compiler control to image toolchain.

### `sources/graphics/mesa/.gitlab-ci/container/build-deqp-runner.sh`
- **Purpose:** Builds `deqp-runner` from tag/rev/URL overrides, optional backports/patches, optional Android target path.
- **Important symbols/config:** `DEQP_RUNNER_VERSION`, `DEQP_RUNNER_GIT_*`, `RUST_TARGET`, `EXTRA_CARGO_ARGS`.
- **Dependencies:** GitLab repo access, cargo/rustup, optional `cargo-ndk`.
- **Integration role:** Installs runner binary used by Mesa test orchestration.
- **Risks/study notes:** Backport arrays are empty now but mechanism increases maintenance surface; `CC` unsetting for armv7 is subtle cross-compile fix.

### `sources/graphics/mesa/.gitlab-ci/container/build-deqp.sh`
- **Purpose:** Fetches/builds VK-GL-CTS variants (`VK`, `GL`, `GLES`, `tools`, `VK-main`) with optional backports and aggressive post-build pruning.
- **Important symbols/config:** `DEQP_MAIN_COMMIT`, release version tags, per-API backport arrays, `DEQP_TARGET`, `deqp_build_targets`.
- **Dependencies:** VK-GL-CTS repo, GitHub API check for main-branch ancestry, Python fetch scripts, CMake/Ninja, `zstd`.
- **Integration role:** Core source of dEQP executables and mustpass lists used in CI conformance/regression testing.
- **Risks/study notes:** Very complex branching; patch stacks per API are high churn. Pruning/deletion commands can accidentally remove needed assets if paths change upstream.

### `sources/graphics/mesa/.gitlab-ci/container/build-directx-headers.sh`
- **Purpose:** Builds/installs pinned `DirectX-Headers` with Meson.
- **Important symbols/config:** branch/tag `v1.619.1`, `-Dbuild-test=false`.
- **Dependencies:** GitHub clone, meson install.
- **Integration role:** Provides DirectX header support for relevant Mesa build paths.
- **Risks/study notes:** No checksum/signature validation beyond git transport; relies on upstream tag immutability.

### `sources/graphics/mesa/.gitlab-ci/container/build-fluster.sh`
- **Purpose:** Installs pinned Fluster and caches/downloads codec vectors bundle from S3.
- **Important symbols/config:** `FLUSTER_REVISION`, vector suites list, `ARTIFACT_PATH`, `FLUSTER_TAG`.
- **Dependencies:** GitHub clone, `fluster.py download`, `ci-fairy s3cp`, S3 lookup helpers.
- **Integration role:** Supplies video test vectors for CI video validation jobs.
- **Risks/study notes:** Vector list is curated manually; changing revision without refreshing vectors can cause missing-results failures.

### `sources/graphics/mesa/.gitlab-ci/container/build-fossilize.sh`
- **Purpose:** Builds and installs Fossilize from pinned commit.
- **Important symbols/config:** commit `b43ee42...`, `cmake -DCMAKE_BUILD_TYPE=Release`.
- **Dependencies:** GitHub clone + submodules, CMake/Ninja.
- **Integration role:** Adds Vulkan pipeline state tooling for test/debug workflows.
- **Risks/study notes:** Minimal build options; may include unnecessary components if upstream defaults change.

### `sources/graphics/mesa/.gitlab-ci/container/build-gfxreconstruct.sh`
- **Purpose:** Builds selected gfxreconstruct tools (`replay`, `info`) into `/gfxreconstruct/build`.
- **Important symbols/config:** `GFXRECONSTRUCT_VERSION`, `-DGFXRECON_ENABLE_OPENXR=OFF`, targeted install/strip build targets.
- **Dependencies:** GitHub repo + submodules, CMake/Ninja.
- **Integration role:** Provides Vulkan trace replay/info utilities for CI debugging/perf workflows.
- **Risks/study notes:** Uses both `submodule update --init` and plain `submodule update`; behavior depends on upstream submodule state.

### `sources/graphics/mesa/.gitlab-ci/container/build-gpu-trace-perf.sh`
- **Purpose:** Builds `gpu-trace-perf` with optional backports, Rust target cross-build support, and optional Android path.
- **Important symbols/config:** `GPU_TRACE_PERF_VERSION`, `GPU_TRACE_PERF_GIT_*`, `RUST_TARGET`.
- **Dependencies:** GitLab repo, cargo/rustup, optional cargo-ndk.
- **Integration role:** Installs GPU trace performance analysis binary for CI/perf tasks.
- **Risks/study notes:** Mirrors deqp-runner pattern; duplication suggests possible shared script refactor opportunity.

### `sources/graphics/mesa/.gitlab-ci/container/build-kdl.sh`
- **Purpose:** Builds and installs `ci-kdl` Python package in isolated venv at `/ci-kdl`.
- **Important symbols/config:** `KDL_REVISION`, checkout dir `/tmp/ci-kdl.git`.
- **Dependencies:** GitLab clone, `python3 -m venv`, `pip install -r requirements.txt`, `pip install .`.
- **Integration role:** Adds KDL tooling environment used by CI scripts/components.
- **Risks/study notes:** Installs into venv only; consumers must reference `/ci-kdl` explicitly.

### `sources/graphics/mesa/.gitlab-ci/container/build-libclc.sh`
- **Purpose:** Builds/installs libclc SPIR-V targets from pinned llvm-project tag.
- **Important symbols/config:** `LLVM_CONFIG`, `LLVM_TAG=llvmorg-15.0.7`, `LIBCLC_TARGETS_TO_BUILD`, symlink workaround in `/usr/lib/clc`.
- **Dependencies:** llvm-project clone, CMake/Ninja, `llvm-spirv` binary.
- **Integration role:** Supplies OpenCL-related CLC bitcode artifacts for Mesa pipelines.
- **Risks/study notes:** Hardcoded LLVM tag may drift from container LLVM version; packaging symlink workaround is fragile.

### `sources/graphics/mesa/.gitlab-ci/container/build-libdrm.sh`
- **Purpose:** Builds libdrm from release tarball for Android/Fedora images.
- **Important symbols/config:** `LIBDRM_VERSION=2.4.133`, disables `vc4/freedreno/etnaviv`.
- **Dependencies:** tarball download from dri.freedesktop.org, meson install.
- **Integration role:** Provides consistent libdrm where distro package path is not used.
- **Risks/study notes:** Selectively disabling drivers may affect downstream feature availability unexpectedly.

### `sources/graphics/mesa/.gitlab-ci/container/build-llvm-spirv.sh`
- **Purpose:** Builds/installs SPIRV-LLVM-Translator version derived from `LLVM_VERSION`.
- **Important symbols/config:** `VER` mapping (`>=18` uses `.1.0`, else `.0.0`), manual `ninja llvm-spirv` + copy to `/usr/bin`.
- **Dependencies:** GitHub release tarball, CMake/Ninja.
- **Integration role:** Provides `llvm-spirv` translator used by other build scripts (e.g., libclc).
- **Risks/study notes:** Version mapping logic is implicit compatibility contract; needs revalidation for future LLVM major versions.

### `sources/graphics/mesa/.gitlab-ci/container/build-mold.sh`
- **Purpose:** Builds/install mold linker and re-points `ld` symlinks to `ld.mold`.
- **Important symbols/config:** `MOLD_VERSION=2.40.1`, `MOLD_LTO=ON`, symlink replacement for `/usr/bin/*-ld` and `ld`.
- **Dependencies:** GitHub clone, CMake build/install.
- **Integration role:** Globally switches linker to mold in container to speed linking.
- **Risks/study notes:** Global linker override can break toolchains expecting GNU ld/lld behavior.

### `sources/graphics/mesa/.gitlab-ci/container/build-perfetto.sh`
- **Purpose:** Builds `tracebox` from perfetto revision read from `subprojects/perfetto.wrap`, applying local patch.
- **Important symbols/config:** `PERFETTO_REVISION`, `patch_files`, `PERFETTO_ARCH`, `PERFETTO_TARGET`, GN args/toolchain overrides.
- **Dependencies:** GitHub clone, perfetto dependency installer scripts, GN/Ninja.
- **Integration role:** Produces perfetto trace utility for Linux/Android test tooling.
- **Risks/study notes:** `install-build-deps` mutates environment heavily; local patch indicates known upstream/toolchain mismatch.

### `sources/graphics/mesa/.gitlab-ci/container/build-piglit.sh`
- **Purpose:** Builds piglit from pinned revision with local patch, then prunes heavily.
- **Important symbols/config:** `REV`, `PIGLIT_OPTS`, `PIGLIT_BUILD_TARGETS`, special minimal prune path for `piglit_replayer`.
- **Dependencies:** GitLab piglit repo, patch file, CMake/Ninja.
- **Integration role:** Provides OpenGL/Vulkan test suite components used in CI jobs.
- **Risks/study notes:** Aggressive cleanup uses regex-based `find`; path changes could remove needed runtime files.

### `sources/graphics/mesa/.gitlab-ci/container/build-rust.sh`
- **Purpose:** Installs rustup-managed latest toolchain and optionally MSRV toolchain for build jobs.
- **Important symbols/config:** `MINIMUM_SUPPORTED_RUST_VERSION` from `clippy.toml`, `LATEST_RUST_VERSION=1.90.0`, cargo config with cross linkers.
- **Dependencies:** rustup installer, Python `tomllib`, system cross compilers.
- **Integration role:** Standard Rust toolchain provisioning for Mesa and Rust-based CI tools.
- **Risks/study notes:** Network installer script execution is trusted; dual-toolchain setup may increase image size despite strip passes.

### `sources/graphics/mesa/.gitlab-ci/container/build-shader-db.sh`
- **Purpose:** Clones and builds shader-db in `/usr/local/shader-db`.
- **Important symbols/config:** depth-1 clone, `make`, removal of `.git`.
- **Dependencies:** GitLab shader-db repo, make toolchain.
- **Integration role:** Provides shader-db benchmark corpus/tooling for compiler analysis.
- **Risks/study notes:** No revision pin (uses repo default branch tip), so reproducibility risk is high.

### `sources/graphics/mesa/.gitlab-ci/container/build-skqp.sh`
- **Purpose:** Builds SkQP binaries/assets from Android skqp branch with local patches and GN args template.
- **Important symbols/config:** `SKQP_BRANCH=android-cts-12.1_r5`, `SKQP_ARCH` mapping, `build-skqp_base.gn`, binaries list (`skqp`, `list_gpu_unit_tests`, `list_gms`).
- **Dependencies:** android.googlesource skqp repo, `git-sync-deps`, GN/Ninja, patch files.
- **Integration role:** Produces Skia quality program artifacts used by GL test workflows.
- **Risks/study notes:** Creates clang symlinks in `/usr/bin`; can collide with existing toolchain expectations.

### `sources/graphics/mesa/.gitlab-ci/container/build-skqp_base.gn`
- **Purpose:** Baseline GN config for SkQP builds (toolchain, warnings, feature toggles).
- **Important symbols/config:** `cc/cxx=clang`, `cc_wrapper=ccache`, many warning suppressions, `skia_use_vulkan=true`, `target_os="linux"`, `is_debug=false`.
- **Dependencies:** Consumed by `build-skqp.sh` and extended with per-arch `target_cpu`.
- **Integration role:** Encodes stable build policy for noisy SkQP codebase in CI.
- **Risks/study notes:** Large warning suppression set can hide real regressions; duplicated flag (`-Wno-reserved-identifier`) suggests cleanup need.

### `sources/graphics/mesa/.gitlab-ci/container/build-va-tools.sh`
- **Purpose:** Builds/install `libva-utils` with tests enabled into `/va`.
- **Important symbols/config:** tag `2.22.0`, meson `-D tests=true -Dprefix=/va`.
- **Dependencies:** GitHub clone, meson install.
- **Integration role:** Supplies VA-API test utilities for video CI.
- **Risks/study notes:** Installing to nonstandard prefix requires downstream PATH/lookup awareness.

### `sources/graphics/mesa/.gitlab-ci/container/build-vkd3d-proton.sh`
- **Purpose:** Builds selected vkd3d-proton libs/tests, strips and installs small subset, uploads cached overlay artifact to S3.
- **Important symbols/config:** `VKD3D_PROTON_COMMIT`, destination `/vkd3d-proton-tests`, artifact path keyed by `VKD3D_PROTON_TAG` + `CI_JOB_NAME`.
- **Dependencies:** GitHub clone + submodules, meson/ninja, `ci-fairy s3cp`.
- **Integration role:** Provides D3D12/Vulkan translation test payload for Vulkan CI and LAVA overlays.
- **Risks/study notes:** Partial-file install is size-optimized but can miss future runtime deps if target set changes.

### `sources/graphics/mesa/.gitlab-ci/container/build-vulkan-validation.sh`
- **Purpose:** Builds/install Vulkan validation layers from pinned commit with dependency bootstrap.
- **Important symbols/config:** `VALIDATION_TAG`, modifies `scripts/known_good.json` to skip SPIRV tools executables, `BUILD_TESTS=OFF`.
- **Dependencies:** Khronos repo, `update_deps.py`, CMake/Ninja.
- **Integration role:** Adds validation layers for Vulkan test/debug jobs.
- **Risks/study notes:** In-place edit of known_good config is brittle against upstream format changes.

### `sources/graphics/mesa/.gitlab-ci/container/build-wayland.sh`
- **Purpose:** Builds wayland and wayland-protocols from pinned tags; does native scanner build then cross lib build.
- **Important symbols/config:** `LIBWAYLAND_VERSION=1.24.0`, `WAYLAND_PROTOCOLS_VERSION=1.41`, dual Meson setups (`_build`, `_cross`).
- **Dependencies:** Wayland GitLab repos, meson.
- **Integration role:** Provides core display stack libraries/protocols for cross and native CI images.
- **Risks/study notes:** Uses rolling repo clone then checkout tag; reproducible if tag fixed, but no shallow tag fetch optimization.

### `sources/graphics/mesa/.gitlab-ci/container/build-weston.sh`
- **Purpose:** Builds stripped-down headless-focused Weston with many features disabled.
- **Important symbols/config:** `WESTON_VERSION=14.0.1`, local patch `weston-no-xwm.patch`, extensive Meson toggles.
- **Dependencies:** Weston repo, meson install.
- **Integration role:** Provides compositor environment for headless/CI rendering tests.
- **Risks/study notes:** Very customized feature matrix; upstream option renames could silently alter behavior.

### `sources/graphics/mesa/.gitlab-ci/container/build-wine.sh`
- **Purpose:** Initializes Wine prefix, installs Windows apitrace and DXVK (or Hangover ARM64 path), then caches overlay tarball to S3.
- **Important symbols/config:** `WINEPREFIX=/wineprefix`, crash dialog registry override, `APITRACE_VERSION=14.0`, DXVK `2.7.1`, artifact keyed by `DEBIAN_TEST_VK_TAG` + `WINE_TAG`.
- **Dependencies:** `wine`, `7zr`, curl/tar, registry commands, `ci-fairy s3cp`, S3 helper.
- **Integration role:** Produces reusable Windows-compat test environment for Vulkan/Wine jobs and LAVA overlays.
- **Risks/study notes:** External binary sources from multiple projects; DLL override correctness is critical for test behavior.

### `sources/graphics/mesa/.gitlab-ci/container/build-xwayland.sh`
- **Purpose:** Builds/install `xorgproto` and `xwayland` from pinned versions.
- **Important symbols/config:** `XORGPROTO_VERSION=xorgproto-2024.1`, `XWAYLAND_VERSION=xwayland-24.1.8`.
- **Dependencies:** xorg GitLab repos, meson install.
- **Integration role:** Supplies XWayland components needed by test environments.
- **Risks/study notes:** Default Meson options used; could pull optional features unintentionally as defaults change.

### `sources/graphics/mesa/.gitlab-ci/container/container_job_trampoline.sh`
- **Purpose:** Wrapper that restores JWT file from `S3_JWT_FILE_SCRIPT`, runs the named container job script, and cleans secret file.
- **Important symbols/config:** required `S3_JWT_FILE_SCRIPT`, positional arg `CONTAINER_CI_JOB_NAME`, `trap 'rm -f ${S3_JWT_FILE}'`.
- **Dependencies:** Environment prepared by CI before_script; `.gitlab-ci/container/<job>.sh`.
- **Integration role:** Central entrypoint for container-stage jobs in GitLab CI.
- **Risks/study notes:** Uses `eval` on env-provided script string; security depends on trusted CI variable provenance.

### `sources/graphics/mesa/.gitlab-ci/container/container_post_build.sh`
- **Purpose:** Post-build cleanup (`apt autoremove`, remove `/root/.cache`) and ccache stats reporting.
- **Important symbols/config:** Debian check via `/etc/debian_version`.
- **Dependencies:** apt availability, optional ccache.
- **Integration role:** Shrinks container and emits cache diagnostics after build scripts.
- **Risks/study notes:** Assumes apt is still functional at this stage (ordering with strip scripts matters).

### `sources/graphics/mesa/.gitlab-ci/container/container_pre_build.sh`
- **Purpose:** Common pre-build setup for ccache, ninja wrapper, MAKEFLAGS, rust PATH, and optional CI tag early checks.
- **Important symbols/config:** `CCACHE_*`, `/usr/local/bin/ninja` wrapper using `FDO_CI_CONCURRENT`, `CI_BUILD_COMPONENTS` dedupe and `update_tag.py --check`.
- **Dependencies:** ccache/ninja/rustup env, `uncollapsed_section_switch`, `section_end`, `bin/ci/update_tag.py`.
- **Integration role:** Standardizes build behavior and enforces tag consistency before component builds.
- **Risks/study notes:** Overwrites global `CC`/`CXX`; can conflict with scripts expecting non-ccache compilers unless explicitly reset.

### `sources/graphics/mesa/.gitlab-ci/container/create-android-cross-file.sh`
- **Purpose:** Generates Meson cross file for Android NDK targets.
- **Important symbols/config:** args `ndk arch cpu_family cpu sdk_version [arch2]`, disables exceptions/unwind tables, `bindgen_clang_arguments`, `pkg_config_libdir`.
- **Dependencies:** NDK directory layout, Meson cross compilation.
- **Integration role:** Provides deterministic Android cross configuration for Mesa builds.
- **Risks/study notes:** Hardcoded tool paths assume `linux-x86_64` host prebuilts; nonstandard NDK layout would break.

### `sources/graphics/mesa/.gitlab-ci/container/create-android-ndk-pc.sh`
- **Purpose:** Writes pkg-config `.pc` files into NDK sysroot for several Android target triples.
- **Important symbols/config:** args `ndk pc cflags libs version sdk_version`; loops target arches; generated fields include `libdir`, `Cflags`, `Libs`.
- **Dependencies:** Writable NDK sysroot, pkgconf consumers.
- **Integration role:** Makes NDK-provided libs discoverable to Meson via pkg-config.
- **Risks/study notes:** `Name: zlib`/`Description` are hardcoded even though script is generic by args; semantic mismatch risk.

### `sources/graphics/mesa/.gitlab-ci/container/create-cross-file.sh`
- **Purpose:** Generates Debian cross Meson file and optional CMake toolchain file for specific arches.
- **Important symbols/config:** `meson env2mfile`, sed rewrite to ccache paths, `needs_exe_wrapper=False`, Rust target mapping by `arch`, toolchain file `/toolchain-$arch.cmake`.
- **Dependencies:** Meson, dpkg cross environment, ccache, sed.
- **Integration role:** Central cross-build metadata generator used by `cross_build.sh`.
- **Risks/study notes:** Rust mapping has no hard failure for unknown arch (`echo` only); sed patterns are format-sensitive.

### `sources/graphics/mesa/.gitlab-ci/container/cross_build.sh`
- **Purpose:** Performs cross-arch package setup and targeted dependency builds (not full Mesa), including directx-headers and LLVM cross package workaround.
- **Important symbols/config:** `arch`, dependency arrays, `PKG_REPO_REV` custom repo, special llvm handling for non-`armhf`.
- **Dependencies:** apt multiarch, ci-deb-repo, sourced scripts (`setup-test-env.sh`, cross/pre/post build helpers).
- **Integration role:** Base cross-image provisioning path for architecture-specific CI build containers.
- **Risks/study notes:** Force-installing LLVM cross debs with `dpkg --force-depends` can leave broken package metadata by design.

### `sources/graphics/mesa/.gitlab-ci/container/fdo_cntr_export.sh`
- **Purpose:** Exports built container to rootfs tarball, strips overlay-provided components, uploads tarball to S3.
- **Important symbols/config:** `CONTAINER/IMAGE_URL`, `ROOTFSTAR=lava-rootfs.tar.zst`, `buildah_export` helper, upload path keyed by `CI_JOB_NAME` and `FDO_DISTRIBUTION_TAG`.
- **Dependencies:** `buildah`, `zstd`, S3 JWT auth via curl PUT.
- **Integration role:** Produces LAVA rootfs artifacts used by baremetal workflows.
- **Risks/study notes:** Rootless path uses `buildah unshare`; removal list uses wildcard-like paths in quoted strings (check actual expansion behavior under mounted root).

### `sources/graphics/mesa/.gitlab-ci/container/gitlab-ci-inc.yml`
- **Purpose:** Defines reusable GitLab CI templates/variables for container image tags, job setup, and component tag-check wiring.
- **Important symbols/config:** `.incorporate-*` helpers, `.container` defaults (`FDO_DISTRIBUTION_EXEC`, `CI_BUILD_COMPONENTS*`), component-specific mixins, `.export-container`.
- **Dependencies:** Included by container pipeline YAML; assumes `default.before_script` and S3 JWT handling conventions.
- **Integration role:** Core orchestration layer connecting per-component scripts to CI jobs/tags.
- **Risks/study notes:** Tag composition is dense; wrong variable combinations can produce cache misses or wrong image reuse.

### `sources/graphics/mesa/.gitlab-ci/container/gitlab-ci.yml`
- **Purpose:** Top-level include file for container CI pipeline definitions.
- **Important symbols/config:** includes `gitlab-ci-inc.yml` and `.gitlab-ci/container/*/gitlab-ci.yml`.
- **Dependencies:** GitLab include resolution and child YAML files.
- **Integration role:** Entry aggregation point for all container-stage jobs.
- **Risks/study notes:** Behavior is almost entirely delegated; debugging requires following include chain.

### `sources/graphics/mesa/.gitlab-ci/container/install-meson.sh`
- **Purpose:** Removes Python externally-managed guard and installs pinned Meson `1.7.0` with pip.
- **Important symbols/config:** `pip3 install 'meson==1.7.0'`.
- **Dependencies:** Python/pip; write access to system Python dirs.
- **Integration role:** Ensures Meson minimum required for Rust binding generation.
- **Risks/study notes:** Deleting `EXTERNALLY-MANAGED` bypasses distro package protections; possible package-management conflicts later.

### `sources/graphics/mesa/.gitlab-ci/container/setup-rootfs.sh`
- **Purpose:** Final rootfs preparation for LAVA-like runtime: root password deletion, shell init, timezone file setup.
- **Important symbols/config:** writes `/init` launching `sh` with `PS1=lava-shell:`, sets `/etc/localtime` to UTC.
- **Dependencies:** Runs inside exported container context (`fdo_cntr_export.sh`).
- **Integration role:** Makes exported rootfs boot/use behavior consistent for baremetal test harnesses.
- **Risks/study notes:** Security posture is intentionally permissive (root no password) for CI environments only.

### `sources/graphics/mesa/.gitlab-ci/container/strip-rootfs.sh`
- **Purpose:** Aggressively shrinks rootfs by removing packages, dpkg/apt state, docs/locales/tools, and installing an `apt-get` stub.
- **Important symbols/config:** multiple `UNNEEDED_PACKAGES` lists, force-purge with `--force-remove-essential`, broad directory/file removal patterns.
- **Dependencies:** Debian package tools initially available; final state intentionally non-package-manageable.
- **Integration role:** Reduces runtime image size for faster LAVA transfer/startup.
- **Risks/study notes:** High-risk script: essential package/file removal can break runtime unexpectedly; wildcard deletions and typo (`/etc/inid.d`) merit review.

