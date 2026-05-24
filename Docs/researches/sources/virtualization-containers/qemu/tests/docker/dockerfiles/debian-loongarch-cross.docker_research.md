# Research: sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-loongarch-cross.docker

Source group: `group-036822-966f9aff1161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/alpine.docker`
- **Purpose:** Full Alpine 3.23 CI build image for QEMU (`lcitool`-generated).
- **Key config/symbols:** `CCACHE_WRAPPERSDIR`, `MAKE`, `NINJA`, `PYTHON`, `ENABLE_RUST=1`; installs `clang19-libclang` workaround; optional `USER`/`UID` creation.
- **Dependencies:** Very broad `apk add` set (toolchains, GUI/audio, storage/network libs, Rust, Python docs/test tooling).
- **Integration role:** General Linux build/test container with ccache wrapper symlinks and package manifest snapshot (`/packages.txt`).
- **Risks/study notes:** Auto-generated file should be changed via `lcitool`; large dependency surface increases rebuild time and mirror fragility.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/centos9.docker`
- **Purpose:** CentOS Stream 9 equivalent full CI image for QEMU.
- **Key config/symbols:** Enables `crb`, installs `epel` + `epel-next`; sets same standard env vars + `ENABLE_RUST=1`.
- **Dependencies:** Wide `dnf` devel stack incl. static libs, Rust, bindgen, tracing, graphics, storage backends.
- **Integration role:** RHEL-family baseline for portability testing against Debian/Alpine/Fedora images.
- **Risks/study notes:** Extra repo enablement is a failure point; package naming/version skew vs other distros can expose spec mismatches.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-all-test-cross.docker`
- **Purpose:** Debian 13 minimal cross-testing image (`qemu-minimal`) focused on many Linux-user targets.
- **Key config/symbols:** `QEMU_CONFIGURE_OPTS=--disable-docs`; long `DEF_TARGET_LIST`; conditional extra compilers on amd64 host.
- **Dependencies:** Base build tools plus many cross GCC/libc pairs installed via `AVAILABLE_COMPILERS`.
- **Integration role:** Broad cross-user-emulation coverage with smaller feature scope than full `qemu` images.
- **Risks/study notes:** Compiler availability differs by host arch; target list and package list can drift from what Debian archive currently ships.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-amd64-cross.docker`
- **Purpose:** Debian cross image targeting `x86_64-linux-gnu`.
- **Key config/symbols:** Adds `amd64` foreign arch; writes Meson cross file; sets `ABI`, `MESON_OPTS`, `RUST_TARGET`, `QEMU_CONFIGURE_OPTS`, `DEF_TARGET_LIST`.
- **Dependencies:** Host toolchain + large `:amd64` dependency set + `gcc-x86-64-linux-gnu`.
- **Integration role:** Cross-builds x86_64/i386 targets in controlled multiarch env.
- **Risks/study notes:** Heavy multiarch install is fragile/slow; Meson cross file correctness is critical for deterministic builds.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-arm64-cross.docker`
- **Purpose:** Debian cross image for `aarch64-linux-gnu`.
- **Key config/symbols:** Adds `arm64` arch; emits `/usr/local/share/meson/cross/aarch64-linux-gnu`; exports `RUST_TARGET=aarch64-unknown-linux-gnu`.
- **Dependencies:** `gcc-aarch64-linux-gnu` plus wide `:arm64` dev library matrix.
- **Integration role:** CI lane for AArch64 softmmu + linux-user cross builds.
- **Risks/study notes:** Multiarch package availability/version sync can break builds; ccache wrappers assume specific compiler prefix names.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-armhf-cross.docker`
- **Purpose:** Debian cross image for 32-bit ARM hard-float (`arm-linux-gnueabihf`).
- **Key config/symbols:** Adds `armhf`; Meson cross file with `cpu_family='arm'`; `RUST_TARGET=armv7-unknown-linux-gnueabihf`.
- **Dependencies:** `gcc-arm-linux-gnueabihf` + extensive `:armhf` dev dependencies.
- **Integration role:** ARMv7 cross coverage for `arm-softmmu` and `arm-linux-user`.
- **Risks/study notes:** ARMhf repos tend to lag for some packages; soft-float/hard-float ABI assumptions must stay aligned with target config.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-bootstrap.docker`
- **Purpose:** Stage-2 container for completing a debootstrap-created rootfs.
- **Key config/symbols:** `FROM scratch`, `ADD . /`, runs `/debootstrap/debootstrap --second-stage`.
- **Dependencies:** Relies on build context being pre-populated (from `debian-bootstrap.pre`) including debootstrap tree and qemu/binfmt setup.
- **Integration role:** Enables foreign-arch Debian rootfs creation inside Docker.
- **Risks/study notes:** Highly context-dependent; broad `ADD . /` can accidentally include unintended files.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-bootstrap.pre`
- **Purpose:** Shell wrapper to run first-stage debootstrap in build context.
- **Key config/symbols:** Requires `DEB_ARCH`, `DEB_TYPE`; optional `DEB_VARIANT`, `DEB_URL`, `DEB_KEYRING`, `DEBOOTSTRAP_DIR`; returns `exit 3` for skip conditions.
- **Dependencies:** `fakeroot`, `debootstrap` (or SCM clone), `git`, `binfmt_misc` registration for matching `qemu-*`.
- **Integration role:** Prepares filesystem consumed by `debian-bootstrap.docker`.
- **Risks/study notes:** Uses `http://httpredir.debian.org` default (legacy); runtime behavior depends on host kernel binfmt state.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-hexagon-cross.docker`
- **Purpose:** Hexagon cross-toolchain image plus enough deps to build QEMU in CI.
- **Key config/symbols:** External toolchain from CodeLinaro (`TOOLCHAIN_RELEASE=12.Dec.2023`), PATH injection.
- **Dependencies:** `apt build-dep qemu` + basic build tooling + downloaded LLVM/clang Hexagon bundle.
- **Integration role:** Specialized target lane for Hexagon test/build support.
- **Risks/study notes:** External binary tarball URL/version pin is a supply/availability risk.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-i686-cross.docker`
- **Purpose:** Debian cross image for `i686-linux-gnu`.
- **Key config/symbols:** Adds `i386` arch; Meson cross file with `cpu_family='x86'`, `cpu='i686'`; target list limited to i386.
- **Dependencies:** `gcc-i686-linux-gnu` and broad `:i386` dev libs.
- **Integration role:** 32-bit x86 cross CI coverage.
- **Risks/study notes:** Multiarch i386 dependency resolution can be brittle on newer Debian snapshots.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-loongarch-cross.docker`
- **Purpose:** LoongArch64 cross image using prebuilt Loongson toolchain.
- **Key config/symbols:** Downloads `CLFS-loongarch64...tar.xz`; sets `PATH`, `LD_LIBRARY_PATH`; `QEMU_CONFIGURE_OPTS="--disable-docs --disable-tools"`.
- **Dependencies:** `apt build-dep qemu` plus toolchain prerequisites.
- **Integration role:** Enables LoongArch user + softmmu builds without distro-native cross packages.
- **Risks/study notes:** Prebuilt toolchain provenance/availability and runtime library path coupling are primary fragility points.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-ppc64el-cross.docker`
- **Purpose:** Debian cross image for `powerpc64le-linux-gnu`.
- **Key config/symbols:** Adds `ppc64el`; writes Meson cross file; exports ABI/Rust/cross-prefix envs.
- **Dependencies:** `gcc-powerpc64le-linux-gnu` + extensive `:ppc64el` libs.
- **Integration role:** Cross lane for `ppc64-softmmu` and `ppc64-linux-user`.
- **Risks/study notes:** Large architecture-specific package set may fail if mirror metadata is inconsistent.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-riscv64-cross.docker`
- **Purpose:** Debian cross image for `riscv64-linux-gnu`.
- **Key config/symbols:** Adds `riscv64`; Meson cross file; `RUST_TARGET=riscv64gc-unknown-linux-gnu`.
- **Dependencies:** `gcc-riscv64-linux-gnu` + broad `:riscv64` dev stack.
- **Integration role:** RISC-V softmmu/user-mode cross build testing.
- **Risks/study notes:** Some peripheral libs on riscv64 may be intermittently unavailable, affecting reproducibility.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-s390x-cross.docker`
- **Purpose:** Debian cross image for `s390x-linux-gnu`.
- **Key config/symbols:** Meson file sets `endian='big'`; `DEF_TARGET_LIST=s390x-softmmu,s390x-linux-user`.
- **Dependencies:** `gcc-s390x-linux-gnu` + many `:s390x` devel packages.
- **Integration role:** Big-endian architecture validation lane.
- **Risks/study notes:** Endianness-sensitive failures are expected and valuable; package gaps for s390x can cause CI noise.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-toolchain.docker`
- **Purpose:** Two-stage image to build and then package a custom cross-toolchain from `build-toolchain.sh`.
- **Key config/symbols:** Stage 0 installs gcc/glibc build deps; stage 1 is slim runtime copying `/usr/local`.
- **Dependencies:** `apt build-dep --arch-only gcc glibc`, plus `libmpc-dev/libmpfr-dev` and fetch/build tooling.
- **Integration role:** Produces reusable toolchain artifacts while keeping final image small.
- **Risks/study notes:** Build depends on external script content and network source availability; comment notes known build-dep insufficiency.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-tricore-cross.docker`
- **Purpose:** Minimal TriCore-targeted cross image.
- **Key config/symbols:** Downloads `tricore-toolchain-9.4.0`; `DEF_TARGET_LIST=tricore-softmmu`; disables user/tools/fdt.
- **Dependencies:** Lean build deps + external prebuilt toolchain tarball.
- **Integration role:** Niche CI target for TriCore system emulation tests.
- **Risks/study notes:** External release URL is single-point failure; constrained configure flags intentionally limit build scope.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian-xtensa-cross.docker`
- **Purpose:** Xtensa cross image using multiple prebuilt toolchains for different cores.
- **Key config/symbols:** `CPU_LIST="dc232b dc233c de233_fpu dsp3400"`, `TOOLCHAIN_RELEASE=2020.07`; PATH aggregates all toolchain bins.
- **Dependencies:** Minimal host packages + downloaded toolchain tarballs per CPU.
- **Integration role:** Supports Xtensa target matrix in CI without local toolchain builds.
- **Risks/study notes:** Uses `http` download URL and older pinned release; integrity/reliability concerns should be monitored.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/debian.docker`
- **Purpose:** Full Debian 13 primary QEMU CI image.
- **Key config/symbols:** Large dependency set, Meson pinned (`1.8.1`), `QEMU_CONFIGURE_OPTS=--enable-netmap`, `ENABLE_RUST=1`.
- **Dependencies:** Broad Debian dev libs plus extra `cscope/global/linux-headers`; clones `netmap` and builds userspace components.
- **Integration role:** Canonical Debian lane with optional netmap support coverage.
- **Risks/study notes:** Network clone + fixed `netmap v11.3` adds external variability; kernel-header path logic can break if package naming changes.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/emsdk-wasm64-cross.docker`
- **Purpose:** Multi-stage Emscripten wasm64 build-deps image (zlib/libffi/pixman/glib) for QEMU WebAssembly work.
- **Key config/symbols:** `EMSDK_VERSION_QEMU`, `CFLAGS/LDFLAGS` with `-sMEMORY64=1` and `-DWASM_BIGINT`; generated `/cross.meson`.
- **Dependencies:** `emsdk` base, Meson/Ninja/autotools, and source builds of core C libs copied into `/builddeps/target`.
- **Integration role:** Produces deterministic wasm64-compatible static dependency sysroot for downstream QEMU wasm builds.
- **Risks/study notes:** Hand-applied config hacks (`sed` removing feature defines, DNS stub `res_query`) indicate known portability gaps; high maintenance burden.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/fedora-rust-nightly.docker`
- **Purpose:** Fedora 43 full QEMU image with Rust nightly toolchain.
- **Key config/symbols:** Uses `nosync`; installs stable distro deps then bootstraps `rustup` nightly; sets `RUSTC/RUSTDOC/CARGO` to nightly paths.
- **Dependencies:** Fedora full devel stack + rustup installer checksum-pinned + cargo-installed `bindgen-cli`.
- **Integration role:** CI lane for validating QEMU against nightly Rust toolchain behavior.
- **Risks/study notes:** Nightly is intentionally unstable; pinning rustup binary hash helps integrity, but nightly channel drift can still break builds.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/fedora-win64-cross.docker`
- **Purpose:** Fedora 43 cross image for Windows (`mingw64`) and QEMU Windows installer builds.
- **Key config/symbols:** Installs mingw packages and NSIS; `ABI=x86_64-w64-mingw32`; Meson cross file from distro path.
- **Dependencies:** Host build stack + `mingw64-*` libs + `rust-std-static-x86_64-pc-windows-gnu`.
- **Integration role:** Dedicated cross-compilation lane for Win64 artifacts.
- **Risks/study notes:** Reliant on Fedora mingw packaging consistency; cross-link issues often appear when host/mingw pkg versions drift.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/fedora.docker`
- **Purpose:** Full Fedora 43 primary QEMU CI image.
- **Key config/symbols:** `nosync` wrapper, broad devel package set, pinned Meson via `pip`, standard env + `ENABLE_RUST=1`.
- **Dependencies:** Comprehensive Fedora equivalents of core QEMU deps (graphics, storage, networking, tracing, Rust).
- **Integration role:** Main RPM-family baseline for compilation/test parity.
- **Risks/study notes:** Large package surface and frequent Fedora churn can cause transient dependency or ABI regressions.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/opensuse-leap.docker`
- **Purpose:** openSUSE Leap 16 full QEMU CI image.
- **Key config/symbols:** `zypper update/install`, ccache wrappers, standard env vars + `ENABLE_RUST=1`.
- **Dependencies:** Broad SUSE devel stack including static variants, Rust/bindgen, multimedia/network/storage libs.
- **Integration role:** Adds SUSE-family coverage for package-manager and library-version differences.
- **Risks/study notes:** Leap package naming diverges from Debian/Fedora; auto-generated mapping should be maintained via `lcitool` rather than manual edits.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/python.docker`
- **Purpose:** Python-library test environment image (not full QEMU system-deps image).
- **Key config/symbols:** `PACKAGES` env (sorted list) includes multiple Python minor versions plus tox/virtualenv.
- **Dependencies:** Minimal compile + Python packaging/test toolchain on Fedora latest.
- **Integration role:** Likely targets QEMU Python components/tests across interpreter versions.
- **Risks/study notes:** `fedora:latest` is moving target; reproducing failures over time is harder without a pinned tag/digest.

### `sources/virtualization-containers/qemu/tests/docker/dockerfiles/ubuntu2204.docker`
- **Purpose:** Ubuntu 22.04 full QEMU CI image.
- **Key config/symbols:** Similar to Debian full image; pins `rustc-1.83` via `RUSTC/RUSTDOC`, installs cargo then `bindgen-cli`.
- **Dependencies:** Large apt dependency set for QEMU features; Meson pinned to `1.8.1`.
- **Integration role:** LTS Ubuntu compatibility lane with explicit Rust toolchain version control.
- **Risks/study notes:** Mix of distro-packaged Rust and cargo-installed tooling can introduce path/version mismatches if package updates change binary naming.

