# Research: sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.fc31.distcheck

Source group: `group-003599-599d685dd4d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.cygwin`
- **Purpose:** Builds a Windows Server 2019 image for the `cygwin-gcc` CI lane.
- **Important symbols/config:** Base `cirrusci/windowsservercore:2019`; installs Cygwin plus build toolchain and compression/crypto/XML dev libs via `cygwinsetup.exe -P ...`.
- **Dependencies:** Chocolatey, Cygwin packages (`make`, `autoconf`, `cmake`, `gcc-core`, `libzstd-devel`, `libssl-devel`, etc.).
- **Integration role:** Prebaked environment for Cirrus tasks that run libarchive’s Unix-like build flow on Windows through Cygwin.
- **Risks:** No package version pinning; `windowsservercore:2019` and package mirrors can drift; large image and slower CI startup.
- **Study notes:** Package list mirrors requirements seen in `ci.cmd` `prepare` for `BE=cygwin-gcc`, indicating this Dockerfile is the containerized equivalent.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.fc31`
- **Purpose:** Fedora 31 CI image for Linux build/test coverage.
- **Important symbols/config:** `FROM fedora:31`; single `dnf -y install` with compiler toolchain and optional crypto/compression backends (`openssl`, `nettle`, `mbedtls`).
- **Dependencies:** Fedora repos for F31 packages; richacl/acl dev headers; sanitizer runtime (`libasan`).
- **Integration role:** Provides a broad-feature Linux environment to validate libarchive with multiple optional libraries enabled.
- **Risks:** Fedora 31 is EOL; repo availability/security updates are weak; reproducibility may degrade over time.
- **Study notes:** Presence of both `nettle-devel` and `mbedtls-devel` implies CI verifies alternative crypto integrations.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.fc31.distcheck`
- **Purpose:** Fedora 31 image tuned for distribution validation (`distcheck`-style packaging/tests).
- **Important symbols/config:** Similar to `Dockerfile.fc31` but adds doc/archive tooling (`groff`, `ghostscript`, `xz`, `zip`) and omits some crypto libs.
- **Dependencies:** Standard Fedora build toolchain plus manpage/render/archive utilities.
- **Integration role:** Supports release-quality checks that require generated docs or source/binary archive validation.
- **Risks:** Same F31 EOL concerns; doc toolchain can be brittle if package names change.
- **Study notes:** Diff vs `fc31` suggests a specialized CI lane focused on packaging/documentation rather than full crypto backend matrix.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.mingw`
- **Purpose:** Windows MinGW CI image for native GCC-on-Windows builds.
- **Important symbols/config:** Installs `cmake` + `mingw`; fetches/builds/installs `zlib-1.2.11` using `MinGW Makefiles`.
- **Dependencies:** Chocolatey packages, external download from `https://www.zlib.net`, `mingw32-make`.
- **Integration role:** Supplies required zlib dependency for libarchive’s MinGW configuration where system zlib may be absent/incompatible.
- **Risks:** Hardcoded old zlib version (1.2.11), external URL/network dependency, no checksum verification.
- **Study notes:** Explicit zlib bootstrap aligns with `ci.cmd deplibs` behavior for `BE=mingw-gcc`.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.msvc`
- **Purpose:** Windows MSVC CI image for Visual Studio 2017 builds.
- **Important symbols/config:** Installs CMake + VS2017 Community + VCTools workload; builds and installs `zlib-1.2.11` with generator `"Visual Studio 15 2017"`.
- **Dependencies:** Chocolatey Visual Studio packages, zlib source tarball.
- **Integration role:** Enables native MSVC compilation path for libarchive and validates Windows/MSVC compatibility.
- **Risks:** VS2017 and zlib 1.2.11 are legacy; install is heavy/slow; no integrity check on downloaded tarball.
- **Study notes:** Uses multi-config CMake build targets (`ALL_BUILD`, `INSTALL`), matching `ci.cmd` MSVC flow.

### `sources/base-system/libarchive/build/ci/cirrus_ci/Dockerfile.windows`
- **Purpose:** “Full” Windows image combining MinGW, MSVC, and Cygwin toolchains.
- **Important symbols/config:** Sequentially installs MinGW/CMake/VS2017, bootstraps zlib (MSVC generator), then installs Cygwin packages.
- **Dependencies:** All dependencies from mingw/msvc/cygwin images; very broad toolchain footprint.
- **Integration role:** Likely convenience or umbrella image for multi-backend Windows CI/testing without rebuilding per backend.
- **Risks:** Very large image, long build times, mixed toolchains increase PATH/tool resolution ambiguity.
- **Study notes:** Consolidates logic duplicated across other Dockerfiles; useful for local repro but less minimal than per-backend images.

### `sources/base-system/libarchive/build/ci/cirrus_ci/ci.cmd`
- **Purpose:** Windows CI orchestrator script for backend-specific prepare/build/test/install stages.
- **Important symbols/config:** `BE` must be `cygwin-gcc|mingw-gcc|msvc`; `ZLIB_VERSION=1.2.11`; actions selected by `%1` (`prepare|deplibs|configure|build|test|install`).
- **Dependencies:** Chocolatey, CMake, MinGW, VS2017, Cygwin, curl/tar; invokes `build/ci/build.sh` for Cygwin path.
- **Integration role:** Central control-plane used by CI jobs to normalize steps across three Windows toolchains.
- **Risks:** Legacy toolchain/version pinning; repeated PATH mutation; tests partially skipped (`cygwin` and `msvc` branches), reducing coverage; DLL copy path assumptions may break.
- **Study notes:** Cygwin branch delegates to Unix CI script, while MinGW/MSVC run native CMake flows; `deplibs` builds zlib locally and runs zlib tests before libarchive steps.

### `sources/base-system/libarchive/build/ci/cirrus_ci/ci.sh`
- **Purpose:** Cross-OS shell CI helper for `prepare` and limited `test` actions (Unix-like environments).
- **Important symbols/config:** Dispatches by `uname` (`FreeBSD`, `Darwin`, `Linux`); Linux further detects Debian vs Fedora; `BS` controls FreeBSD test binary path.
- **Dependencies:** OS-native package managers (`pkg`, `brew`, `apt-get`, `dnf`) and build prerequisites; FreeBSD-specific `mdconfig/newfs/tunefs/mount` ACL test setup.
- **Integration role:** Bootstraps dependencies on non-Windows CI hosts and runs an extra NFSv4 ACL test on FreeBSD.
- **Risks:** Uses mutable “latest” package repos; privileged filesystem operations on FreeBSD; only one explicit test path (`test_acl_platform_nfs4`) here.
- **Study notes:** Script is intentionally narrow: setup plus targeted platform-specific test augmentation, not full build orchestration.

