# Research: sources/virtualization-containers/libvirt/ci/containers/fedora-rawhide-cross-mingw64.Dockerfile

Source group: `group-029531-f3ec6d4bee6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/ci/containers/almalinux-10.Dockerfile`
- **Purpose/role:** Native AlmaLinux 10 CI build image for libvirt.
- **Key config/symbols:** Enables `crb` + `devel`; installs build toolchain and many `-devel` libs; pip-installs `black`/`flake8`; exports `CCACHE_WRAPPERSDIR`, `MAKE`, `NINJA`, `PYTHON`; captures `/packages.txt`.
- **Dependencies:** DNF repos (`epel-release`, `almalinux-release-devel`), GCC/Clang, Meson/Ninja, virtualization/network/storage libs.
- **Risks/study notes:** `pip3` on system Python after removing `EXTERNALLY-MANAGED`; floating package versions; auto-generated from `lcitool` so edits should flow through manifest.

## `sources/virtualization-containers/libvirt/ci/containers/almalinux-9.Dockerfile`
- **Purpose/role:** Native AlmaLinux 9 CI baseline.
- **Key config/symbols:** Same pattern as Alma 10; includes `libiscsi-devel`; uses distro `python3-flake8` plus pip `black`.
- **Dependencies:** CRB + devel repos, EPEL, full C toolchain + libvirt feature deps.
- **Risks/study notes:** Mixed Python packaging sources (RPM+pip); repo enablement order can affect availability.

## `sources/virtualization-containers/libvirt/ci/containers/alpine-323.Dockerfile`
- **Purpose/role:** Alpine 3.23 musl-based CI coverage image.
- **Key config/symbols:** `apk update/upgrade/add`; includes `samurai` (ninja alternative), `musl-dev`, `xen-dev`, `ceph-dev`; ccache wrappers and env vars.
- **Dependencies:** Alpine `-dev` packages, Meson toolchain, Python QA tooling from apk.
- **Risks/study notes:** musl libc may expose portability/build issues vs glibc; no package pinning.

## `sources/virtualization-containers/libvirt/ci/containers/alpine-edge.Dockerfile`
- **Purpose/role:** Rolling Alpine edge CI image for early breakage detection.
- **Key config/symbols:** Same package set as 3.23, base `alpine:edge`.
- **Dependencies:** Edge repositories and latest Alpine package set.
- **Risks/study notes:** Highest churn/instability; useful canary for upstream regressions.

## `sources/virtualization-containers/libvirt/ci/containers/centos-stream-10.Dockerfile`
- **Purpose/role:** Native CentOS Stream 10 CI target.
- **Key config/symbols:** `dnf distro-sync`; enables `crb`; installs EPEL; pip-installs `black`/`flake8`; ccache wrapper setup.
- **Dependencies:** Stream repos + EPEL, full libvirt compile deps.
- **Risks/study notes:** Stream rolling updates may shift ABI/toolchain mid-cycle.

## `sources/virtualization-containers/libvirt/ci/containers/centos-stream-9.Dockerfile`
- **Purpose/role:** Native CentOS Stream 9 CI target.
- **Key config/symbols:** Adds both `epel-release` and `epel-next-release`; includes `libiscsi-devel`; distro `python3-flake8` + pip `black`.
- **Dependencies:** CentOS Stream + EPEL/EPEL-next package ecosystem.
- **Risks/study notes:** EPEL-next dependency can introduce forward-looking package transitions.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-aarch64.Dockerfile`
- **Purpose/role:** Debian 12 cross-build image targeting `aarch64-linux-gnu`.
- **Key config/symbols:** Two-stage apt install; `dpkg --add-architecture arm64`; installs cross compiler + `:arm64` dev libs; writes Meson cross file; `ABI` and `MESON_OPTS`.
- **Dependencies:** `eatmydata`, GNU cross toolchain, multiarch dev packages.
- **Risks/study notes:** Cross package completeness is critical; meson cross file naming must match CI invocation.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-armv6l.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for `arm-linux-gnueabi` (armel-class target).
- **Key config/symbols:** Adds `armel` architecture; uses `gcc-arm-linux-gnueabi`; Meson cross file sets `cpu_family='arm'`.
- **Dependencies:** Debian multiarch armel libs.
- **Risks/study notes:** Older ARM ABI can lack some ecosystem packages/features.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-armv7l.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for hard-float ARM (`arm-linux-gnueabihf`).
- **Key config/symbols:** Adds `armhf`; installs `gcc-arm-linux-gnueabihf`; Meson cross file uses `cpu='armhf'`.
- **Dependencies:** armhf multiarch dev set.
- **Risks/study notes:** Hard/soft-float ABI confusion is a common failure mode.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-i686.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for 32-bit x86.
- **Key config/symbols:** Adds `i386`; uses `gcc-i686-linux-gnu`; Meson host machine `cpu_family='x86'`, `cpu='i686'`.
- **Dependencies:** i386 multiarch libs and cross binutils.
- **Risks/study notes:** 32-bit dependency gaps and pointer-size issues can surface.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-mips64el.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for `mips64el-linux-gnuabi64`.
- **Key config/symbols:** Adds `mips64el`; cross gcc + `:mips64el` libs; Meson `cpu_family='mips64'`.
- **Dependencies:** MIPS64EL multiarch packages.
- **Risks/study notes:** Less common architecture, higher chance of package lag.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-mipsel.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for 32-bit little-endian MIPS.
- **Key config/symbols:** Adds `mipsel`; toolchain `gcc-mipsel-linux-gnu`; Meson `cpu_family='mips'`.
- **Dependencies:** mipsel multiarch dev packages.
- **Risks/study notes:** Often first to expose endian/word-size assumptions.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-ppc64le.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for PowerPC64LE.
- **Key config/symbols:** Adds `ppc64el`; toolchain `gcc-powerpc64le-linux-gnu`; Meson `cpu_family='ppc64'`.
- **Dependencies:** ppc64el multiarch package set.
- **Risks/study notes:** Non-x86 target can expose alignment and atomic assumptions.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12-cross-s390x.Dockerfile`
- **Purpose/role:** Debian 12 cross-build for IBM Z (`s390x`).
- **Key config/symbols:** Adds `s390x`; Meson cross file marks `endian='big'`.
- **Dependencies:** s390x cross compiler/libs.
- **Risks/study notes:** Big-endian coverage is valuable; endian bugs likely here first.

## `sources/virtualization-containers/libvirt/ci/containers/debian-12.Dockerfile`
- **Purpose/role:** Debian 12 native libvirt CI environment.
- **Key config/symbols:** `eatmydata` optimized apt flow; large native dev dependency set; locale generation; package manifest dump; ccache wrappers.
- **Dependencies:** Debian stable toolchain and full runtime/dev libs.
- **Risks/study notes:** No explicit version pins; relies on stable repo state at build time.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-aarch64.Dockerfile`
- **Purpose/role:** Debian sid cross-build canary for AArch64.
- **Key config/symbols:** Same as Debian 12 cross-aarch64 but `sid-slim`; includes `libxen-dev:arm64`.
- **Dependencies:** Sid rolling archive + multiarch arm64.
- **Risks/study notes:** More churn than bookworm; detects upcoming breakages earlier.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-armv6l.Dockerfile`
- **Purpose/role:** Sid cross-build for `arm-linux-gnueabi`.
- **Key config/symbols:** armel multiarch enablement + meson cross file.
- **Dependencies:** Sid armel cross packages.
- **Risks/study notes:** Sid package transitions can temporarily break multiarch resolution.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-armv7l.Dockerfile`
- **Purpose/role:** Sid cross-build for `arm-linux-gnueabihf`.
- **Key config/symbols:** armhf architecture and corresponding GCC/pkg-config binaries in cross file.
- **Dependencies:** Sid armhf dev packages.
- **Risks/study notes:** ABI mismatch between armel/armhf remains a key pitfall.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-i686.Dockerfile`
- **Purpose/role:** Sid cross-build for i686.
- **Key config/symbols:** i386 multiarch + i686 toolchain; Meson file under `/usr/local/share/meson/cross`.
- **Dependencies:** Sid i386 package availability.
- **Risks/study notes:** i386 packages in sid can be less consistently available during transitions.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-mips64el.Dockerfile`
- **Purpose/role:** Sid cross-build for mips64el ABI64.
- **Key config/symbols:** mips64el architecture setup, compiler wrappers, ABI env export.
- **Dependencies:** Sid mips64el toolchain/libs.
- **Risks/study notes:** Architecture ecosystem maturity is lower; transient breakage expected.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-ppc64le.Dockerfile`
- **Purpose/role:** Sid cross-build for ppc64le.
- **Key config/symbols:** ppc64el multiarch + powerpc64le Meson cross profile.
- **Dependencies:** Sid ppc64el libraries.
- **Risks/study notes:** Rolling updates can alter dependency closure quickly.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid-cross-s390x.Dockerfile`
- **Purpose/role:** Sid cross-build for s390x big-endian.
- **Key config/symbols:** `endian='big'` in cross file; cross wrappers for s390x compiler.
- **Dependencies:** Sid s390x multiarch packages.
- **Risks/study notes:** Critical for endian correctness; can be noisy due to sid volatility.

## `sources/virtualization-containers/libvirt/ci/containers/debian-sid.Dockerfile`
- **Purpose/role:** Native rolling Debian CI image.
- **Key config/symbols:** Mirrors Debian 12 native package shape on sid; includes clang+gcc, broad dev libs.
- **Dependencies:** Debian unstable archive.
- **Risks/study notes:** Early warning lane; expected occasional breakage unrelated to project changes.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-43.Dockerfile`
- **Purpose/role:** Fedora 43 native CI image.
- **Key config/symbols:** Installs `nosync` wrapper to speed package ops; rich devel set including `glusterfs-api-devel`, `xen-devel`; package snapshot and ccache wrappers.
- **Dependencies:** Fedora RPM stack and DNF repos.
- **Risks/study notes:** `nosync` improves speed but can mask fsync-related behavior differences.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-44-cross-mingw32.Dockerfile`
- **Purpose/role:** Fedora 44 cross-build for Windows 32-bit (`i686-w64-mingw32`).
- **Key config/symbols:** Base host tool install first; second stage installs mingw32 libs/toolchain; sets `ABI` and Meson cross file path `/usr/share/mingw/toolchain-mingw32.meson`.
- **Dependencies:** Fedora mingw32 packages (`curl`, `glib2`, `gnutls`, `libxml2`, etc.).
- **Risks/study notes:** Windows-target dependency surface is narrower; watch for missing optional features.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-44-cross-mingw64.Dockerfile`
- **Purpose/role:** Fedora 44 cross-build for Windows 64-bit (`x86_64-w64-mingw32`).
- **Key config/symbols:** Same structure as mingw32 variant with mingw64 package names; ccache wrappers for x86_64 mingw compiler.
- **Dependencies:** Fedora mingw64 toolchain and runtime dev libs.
- **Risks/study notes:** Divergence between 32/64 mingw package sets can create asymmetric CI outcomes.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-44.Dockerfile`
- **Purpose/role:** Fedora 44 native libvirt CI image.
- **Key config/symbols:** `nosync` wrapper + full native devel matrix including storage/network/hypervisor libs; Python QA tools from RPM.
- **Dependencies:** Fedora 44 packages, DNF.
- **Risks/study notes:** Rolling minor updates inside release can still change build behavior.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-rawhide-cross-mingw32.Dockerfile`
- **Purpose/role:** Rawhide canary for Windows 32-bit cross builds.
- **Key config/symbols:** Pre-step `dnf update --nogpgcheck fedora-gpg-keys`; `distro-sync`; mingw32 stage and Meson toolchain file.
- **Dependencies:** Rawhide + mingw32 repositories.
- **Risks/study notes:** Highest instability lane; GPG workaround indicates expected key churn.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-rawhide-cross-mingw64.Dockerfile`
- **Purpose/role:** Rawhide canary for Windows 64-bit cross builds.
- **Key config/symbols:** Same as rawhide mingw32 with mingw64 package set and ABI.
- **Dependencies:** Rawhide mingw64 toolchain.
- **Risks/study notes:** Frequent dependency/API drift likely; useful for proactive fixes.

## `sources/virtualization-containers/libvirt/ci/containers/fedora-rawhide.Dockerfile`
- **Purpose/role:** Native rawhide CI canary.
- **Key config/symbols:** GPG-key update workaround + `distro-sync`; complete native dependency set; ccache wrappers.
- **Dependencies:** Rawhide rpm repos and rapidly changing toolchains.
- **Risks/study notes:** High false-positive risk from distro churn; still valuable for forward compatibility.

## `sources/virtualization-containers/libvirt/ci/containers/opensuse-leap-15.Dockerfile`
- **Purpose/role:** openSUSE Leap 15.6 native CI image.
- **Key config/symbols:** Adds Backports SLE update repo; installs broad devel stack; pip-installs `black` after RPM install.
- **Dependencies:** `zypper`, Leap repos + added backports repo.
- **Risks/study notes:** Extra repo introduces dependency-resolution complexity; mixed RPM/pip Python tooling.

## `sources/virtualization-containers/libvirt/ci/containers/opensuse-tumbleweed.Dockerfile`
- **Purpose/role:** Tumbleweed rolling native CI lane.
- **Key config/symbols:** `zypper dist-upgrade`; package set similar to Leap but uses distro `python3-black` and systemtap split packages.
- **Dependencies:** Rolling Tumbleweed repositories.
- **Risks/study notes:** Rolling release volatility; good early signal for upcoming toolchain changes.

## `sources/virtualization-containers/libvirt/ci/containers/ubuntu-2404.Dockerfile`
- **Purpose/role:** Ubuntu 24.04 native CI image.
- **Key config/symbols:** `eatmydata` apt workflow; large native libvirt deps including `libopenwsman-dev`; locale generation; ccache wrappers.
- **Dependencies:** Ubuntu noble apt packages.
- **Risks/study notes:** Stable-base lane; still unpinned package versions across rebuilds.

## `sources/virtualization-containers/libvirt/ci/containers/ubuntu-2604.Dockerfile`
- **Purpose/role:** Ubuntu 26.04 forward-looking native CI lane.
- **Key config/symbols:** Same dependency profile as 24.04 on newer base tag.
- **Dependencies:** Ubuntu 26.04 package archive.
- **Risks/study notes:** Future-release image likely to surface dependency/API transitions early.

---

### Cross-file study notes
- All files are **auto-generated** from `lcitool manifest ci/manifest.yml`; manual edits are likely overwritten.
- Shared integration contract across images:
  - provide compiler/tooling + libvirt feature deps,
  - expose `CCACHE_WRAPPERSDIR`, `MAKE`, `NINJA`, `PYTHON`,
  - remove Python `EXTERNALLY-MANAGED` guard to allow pip installs,
  - emit `/packages.txt` for reproducibility/audit.
- Matrix intent: native distro coverage + cross-compilation coverage (Linux arches and MinGW), combining stability lanes (LTS/stable) with canary lanes (sid/rawhide/edge/tumbleweed).

