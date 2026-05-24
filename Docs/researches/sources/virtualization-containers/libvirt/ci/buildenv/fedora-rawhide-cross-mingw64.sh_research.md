# Research: sources/virtualization-containers/libvirt/ci/buildenv/fedora-rawhide-cross-mingw64.sh

Source group: `group-029529-89455d5b401c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `almalinux-10.sh`
- **Purpose:** Provision AlmaLinux 10 CI build container for native libvirt builds.
- **Important symbols/config:** `install_buildenv`; enables `crb` + `devel` repos; installs toolchain/libs; pip-installs `black` and `flake8`; exports `CCACHE_WRAPPERSDIR`, `LANG`, `MAKE`, `NINJA`, `PYTHON`.
- **Dependencies:** Broad native stack (`gcc/clang/meson/ninja`), virtualization/storage/network libs (`libvirt`-relevant devel packages), Python test/lint tooling.
- **Integration role:** One generated target from `lcitool manifest`; consumed by CI jobs to standardize build/test environment.
- **Risks:** Repo availability drift (`devel`, EPEL), pip-installed tools can diverge from distro versions, deleting `EXTERNALLY-MANAGED` bypasses distro Python policy.
- **Study notes:** Compare with AlmaLinux 9/CentOS Stream 10 to track ABI/package delta (notably `libiscsi-devel` absence here).

### `almalinux-9.sh`
- **Purpose:** AlmaLinux 9 native build environment.
- **Important symbols/config:** Same structure as Alma 10; includes `epel` + `devel`; pip-installs only `black`; `python3-flake8` from distro.
- **Dependencies:** Similar to Alma 10 but includes `libiscsi-devel`.
- **Integration role:** Stable EL9 baseline for CI compatibility coverage.
- **Risks:** Mixed tool provenance (`pip black` + distro flake8) can cause lint version skew.
- **Study notes:** Good reference for EL9-era dependency set used by downstream enterprise users.

### `alpine-323.sh`
- **Purpose:** Alpine 3.23 native CI build image.
- **Important symbols/config:** Uses `apk`; no pip post-install; uses `samurai` as Ninja implementation; ccache wrappers exported.
- **Dependencies:** musl-based equivalents (`*-dev`) plus `ceph-dev`, `netcf-dev`, `xen-dev`.
- **Integration role:** Non-glibc portability lane (musl/toolchain differences).
- **Risks:** musl behavioral differences, package naming divergence, fewer distro-integrated debug/dev extras.
- **Study notes:** Useful for catching implicit glibc assumptions in libvirt code/tests.

### `alpine-edge.sh`
- **Purpose:** Rolling Alpine edge native environment.
- **Important symbols/config:** Same package pattern as `alpine-323.sh`, but tracks edge repository state.
- **Dependencies:** Same dependency families, newest Alpine snapshots.
- **Integration role:** Early warning lane for upcoming Alpine breakages.
- **Risks:** High churn; transient package/repo breakage likely.
- **Study notes:** Pair failures against `alpine-323` to separate regressions from edge instability.

### `centos-stream-10.sh`
- **Purpose:** CentOS Stream 10 native CI environment.
- **Important symbols/config:** `dnf distro-sync`; enables `crb`; EPEL; pip installs `black`+`flake8`.
- **Dependencies:** EL10-like stack close to Alma 10.
- **Integration role:** Forward-looking RHEL-family compatibility lane.
- **Risks:** Stream churn; EPEL coupling may introduce timing issues.
- **Study notes:** Compare against Alma 10 to identify Stream-vs-rebuild deltas.

### `centos-stream-9.sh`
- **Purpose:** CentOS Stream 9 native environment.
- **Important symbols/config:** `distro-sync`; enables `crb`; installs both `epel-release` and `epel-next-release`; pip installs `black`.
- **Dependencies:** EL9-style, includes `libiscsi-devel` and distro `python3-flake8`.
- **Integration role:** Enterprise-like baseline with Stream updates.
- **Risks:** `epel-next` can pull ahead of base and change build behavior.
- **Study notes:** Track CI flakiness vs Alma 9 for repo-source effects.

### `debian-12-cross-aarch64.sh`
- **Purpose:** Debian 12 cross-build env targeting `aarch64-linux-gnu`.
- **Important symbols/config:** Adds `arm64` architecture; installs cross GCC + `:arm64` dev libs; writes Meson cross file; exports `ABI` and `MESON_OPTS`.
- **Dependencies:** Host-side build tools + target-arch sysroot-style devel packages.
- **Integration role:** Validates cross-compilation path for ARM64 without native runners.
- **Risks:** Multiarch dependency resolution complexity; Meson cross-file correctness is critical.
- **Study notes:** Canonical pattern for Debian cross files in this directory.

### `debian-12-cross-armv6l.sh`
- **Purpose:** Debian 12 cross-build target `arm-linux-gnueabi` (armel class).
- **Important symbols/config:** Adds `armel`; cross compiler `gcc-arm-linux-gnueabi`; Meson cross file sets `cpu_family='arm'`, `cpu='arm'`.
- **Dependencies:** Same baseline as cross-aarch64 with `:armel` libs.
- **Integration role:** Covers older/soft-float ARM-like compatibility surface.
- **Risks:** Older ARM ABI/toolchain corner cases; fewer package variants may be available.
- **Study notes:** Compare with armv7l for ABI-driven configure/test differences.

### `debian-12-cross-armv7l.sh`
- **Purpose:** Debian 12 cross-build target `arm-linux-gnueabihf` (armhf).
- **Important symbols/config:** Adds `armhf`; uses `gcc-arm-linux-gnueabihf`; Meson `cpu='armhf'`.
- **Dependencies:** `:armhf` dev packages for full feature matrix.
- **Integration role:** Main 32-bit ARM hard-float coverage.
- **Risks:** Hard-float ABI mismatch if external artifacts assume armel.
- **Study notes:** Often most representative ARM32 lane for real-world distros.

### `debian-12-cross-i686.sh`
- **Purpose:** Debian 12 cross-build target `i686-linux-gnu`.
- **Important symbols/config:** Adds `i386`; uses `gcc-i686-linux-gnu`; Meson `cpu_family='x86'`, `cpu='i686'`.
- **Dependencies:** `:i386` dev libs.
- **Integration role:** 32-bit x86 compatibility check.
- **Risks:** 32-bit-only assumptions (pointer size, atomics) may surface; some libs may lag.
- **Study notes:** Valuable for detecting latent `size_t`/casting bugs.

### `debian-12-cross-mips64el.sh`
- **Purpose:** Debian 12 cross-build target `mips64el-linux-gnuabi64`.
- **Important symbols/config:** Adds `mips64el`; sets Meson `cpu_family='mips64'`, little-endian.
- **Dependencies:** `:mips64el` libs + matching cross GCC.
- **Integration role:** Big-architecture diversity lane for portability.
- **Risks:** Lower ecosystem usage; package availability/regressions likely.
- **Study notes:** Helps catch endian/word-size assumptions, despite little-endian target.

### `debian-12-cross-mipsel.sh`
- **Purpose:** Debian 12 cross-build target `mipsel-linux-gnu`.
- **Important symbols/config:** Adds `mipsel`; Meson `cpu_family='mips'`.
- **Dependencies:** `:mipsel` libs and cross compiler.
- **Integration role:** 32-bit MIPS portability lane.
- **Risks:** Rare architecture support may be brittle.
- **Study notes:** Use with mips64el results to isolate 32-bit vs ISA-family issues.

### `debian-12-cross-ppc64le.sh`
- **Purpose:** Debian 12 cross-build target `powerpc64le-linux-gnu`.
- **Important symbols/config:** Adds `ppc64el`; Meson `cpu_family='ppc64'`, little-endian.
- **Dependencies:** `:ppc64el` libraries + cross GCC.
- **Integration role:** POWER little-endian portability coverage.
- **Risks:** Less frequently exercised by contributors; toolchain quirks may linger.
- **Study notes:** Good lane for strict alignment/runtime behavior checks.

### `debian-12-cross-s390x.sh`
- **Purpose:** Debian 12 cross-build target `s390x-linux-gnu`.
- **Important symbols/config:** Adds `s390x`; Meson marks `endian='big'`.
- **Dependencies:** `:s390x` dev packages and cross compiler.
- **Integration role:** Big-endian and non-x86 architecture validation.
- **Risks:** Big-endian bugs, low test ecosystem parity, package lag.
- **Study notes:** One of the few explicit big-endian CI environments here.

### `debian-12.sh`
- **Purpose:** Debian 12 native CI build environment.
- **Important symbols/config:** Installs full native deps + `clang/gcc`; locale generation; ccache wrappers.
- **Dependencies:** Comprehensive Debian dev stack (`libvirt` feature libs + Python tooling).
- **Integration role:** Primary Debian stable baseline.
- **Risks:** No explicit `pip` tool pinning (relies on distro packages), potential version drift across mirrors/security updates.
- **Study notes:** Base template mirrored by `debian-sid.sh` with distro version differences.

### `debian-sid-cross-aarch64.sh`
- **Purpose:** Debian sid cross-build for ARM64.
- **Important symbols/config:** Same cross pattern as Debian 12; target `arm64`; Meson cross file + `ABI/MESON_OPTS`.
- **Dependencies:** Sid host packages + `:arm64` target libs.
- **Integration role:** Future Debian toolchain compatibility lane.
- **Risks:** Sid churn may break reproducibility; toolchain updates can introduce new warnings/failures.
- **Study notes:** Compare with Debian 12 cross to detect upcoming breakages.

### `debian-sid-cross-armv6l.sh`
- **Purpose:** Debian sid cross-build for `arm-linux-gnueabi`.
- **Important symbols/config:** Adds `armel`; Meson `cpu='arm'`.
- **Dependencies:** Sid + `:armel` cross packages.
- **Integration role:** Tracks aging ARM ABI viability under newest Debian tooling.
- **Risks:** armel package attrition or temporary archive inconsistency.
- **Study notes:** Useful signal for long-tail architecture support decisions.

### `debian-sid-cross-armv7l.sh`
- **Purpose:** Debian sid cross-build for `arm-linux-gnueabihf`.
- **Important symbols/config:** Adds `armhf`; Meson `cpu='armhf'`.
- **Dependencies:** Sid multiarch `:armhf` libs.
- **Integration role:** Forward-compat ARM32 hard-float lane.
- **Risks:** Rapid sid transitions can transiently break dependency graph.
- **Study notes:** Triage with Debian12-armv7l to distinguish regression vs sid churn.

### `debian-sid-cross-i686.sh`
- **Purpose:** Debian sid cross-build for i686.
- **Important symbols/config:** Adds `i386`; Meson x86/i686 cross profile.
- **Dependencies:** Sid `:i386` dev libs.
- **Integration role:** Future-facing 32-bit x86 compatibility guardrail.
- **Risks:** 32-bit package quality may degrade over time in unstable.
- **Study notes:** Watch for new compiler warnings promoted by sid toolchain.

### `debian-sid-cross-mips64el.sh`
- **Purpose:** Debian sid cross-build for mips64el.
- **Important symbols/config:** Adds `mips64el`; Meson `cpu_family='mips64'`.
- **Dependencies:** Sid + `:mips64el` libs.
- **Integration role:** Non-mainstream architecture forward-compat.
- **Risks:** Highest chance of archive transient failures among less-used arches.
- **Study notes:** Useful early signal before stable backports.

### `debian-sid-cross-ppc64le.sh`
- **Purpose:** Debian sid cross-build for ppc64le.
- **Important symbols/config:** Adds `ppc64el`; Meson `cpu='powerpc64le'`.
- **Dependencies:** Sid `:ppc64el` stack.
- **Integration role:** Tracks POWER support against latest Debian packaging.
- **Risks:** Toolchain/package transitions in sid can be abrupt.
- **Study notes:** Compare with Debian12-ppc64le for stable-vs-unstable behavior.

### `debian-sid-cross-s390x.sh`
- **Purpose:** Debian sid cross-build for s390x.
- **Important symbols/config:** Adds `s390x`; Meson big-endian config.
- **Dependencies:** Sid `:s390x` libs.
- **Integration role:** Big-endian future-compat lane.
- **Risks:** Endian-specific test failures + sid instability can compound triage complexity.
- **Study notes:** Important for confirming endian safety under newest compilers.

### `debian-sid.sh`
- **Purpose:** Native Debian unstable CI environment.
- **Important symbols/config:** Same package families as Debian 12 native; no cross settings.
- **Dependencies:** Full libvirt-native build/test deps from sid.
- **Integration role:** Early-warning distro lane before packages hit stable.
- **Risks:** Unstable archive churn; occasional short-lived dependency breakage.
- **Study notes:** Pair with Debian 12 to identify forward-compat issues quickly.

### `fedora-43.sh`
- **Purpose:** Fedora 43 native build environment.
- **Important symbols/config:** `dnf update`; uses Fedora package names (`glusterfs-api-devel`, `python3-black`, etc.); no pip fallback.
- **Dependencies:** Broad native libvirt feature set including Xen/Wireshark/SystemTap.
- **Integration role:** Fedora stable-series baseline.
- **Risks:** Faster package cadence than EL; potential behavior shifts from newer compilers.
- **Study notes:** Distinct from EL scripts by relying more on distro-provided Python lint tools.

### `fedora-44-cross-mingw32.sh`
- **Purpose:** Fedora 44 cross-build targeting 32-bit Windows (`i686-w64-mingw32`).
- **Important symbols/config:** Two-phase install: host tooling then MinGW packages; exports `ABI` + Meson cross file path under `/usr/share/mingw/...`.
- **Dependencies:** Minimal host deps + MinGW curl/glib/gnutls/libxml2/readline toolchain stack.
- **Integration role:** Windows portability lane (cross-compile only).
- **Risks:** Cross-file external path coupling; limited runtime validation (compile/link focus).
- **Study notes:** Compare with mingw64 script for pointer-width/API differences.

### `fedora-44-cross-mingw64.sh`
- **Purpose:** Fedora 44 cross-build targeting 64-bit Windows (`x86_64-w64-mingw32`).
- **Important symbols/config:** Same structure as mingw32; `MESON_OPTS` points to mingw64 cross file.
- **Dependencies:** MinGW64 package set mirrors mingw32 equivalents.
- **Integration role:** Primary Windows 64-bit build compatibility check.
- **Risks:** Windows-specific dependency constraints, potential mismatch with upstream Meson cross definitions.
- **Study notes:** Usually more representative than mingw32 for modern Windows users.

### `fedora-44.sh`
- **Purpose:** Fedora 44 native CI environment.
- **Important symbols/config:** Similar to Fedora 43; full feature package set with Fedora naming.
- **Dependencies:** Complete native build/test/lint/toolchain stack.
- **Integration role:** Current Fedora stable lane.
- **Risks:** Frequent updates can alter warning surfaces and test expectations.
- **Study notes:** Side-by-side with Fedora 43 identifies short-term Fedora transition impact.

### `fedora-rawhide-cross-mingw32.sh`
- **Purpose:** Rawhide cross-build for 32-bit Windows.
- **Important symbols/config:** Updates `fedora-gpg-keys` with `--nogpgcheck`, then `distro-sync`; installs mingw32 toolchain.
- **Dependencies:** Rawhide host + MinGW32 packages.
- **Integration role:** Earliest Fedora/MinGW breakage detection for Windows cross builds.
- **Risks:** High volatility; `--nogpgcheck` on key package update is a supply-chain trust tradeoff.
- **Study notes:** Expect transient failures; useful mainly as trend indicator.

### `fedora-rawhide-cross-mingw64.sh`
- **Purpose:** Rawhide cross-build for 64-bit Windows.
- **Important symbols/config:** Same rawhide flow as mingw32; `ABI=x86_64-w64-mingw32`.
- **Dependencies:** Rawhide + MinGW64 stack.
- **Integration role:** Future-compat Windows 64-bit lane.
- **Risks:** Rawhide sync breakage and package rename churn.
- **Study notes:** Prioritize for proactive fixes because mingw64 is likely higher-value target.

### `fedora-rawhide.sh`
- **Purpose:** Rawhide native libvirt build environment.
- **Important symbols/config:** `dnf update ... fedora-gpg-keys` + `distro-sync`; full Fedora native dep set.
- **Dependencies:** Latest Fedora toolchain/lib stack.
- **Integration role:** Earliest signal for upcoming Fedora/toolchain changes.
- **Risks:** High instability, packaging transitions, potential false positives in CI.
- **Study notes:** Use to pre-adapt code before next Fedora release branches.

### `opensuse-leap-15.sh`
- **Purpose:** openSUSE Leap 15.6-based native environment.
- **Important symbols/config:** `zypper update`; adds Backports:SLE-15-SP6 update repo explicitly; pip installs `black`.
- **Dependencies:** SUSE package naming equivalents; includes `python3-pip/setuptools/wheel` for pip workflow.
- **Integration role:** Enterprise-SUSE compatibility lane.
- **Risks:** Extra backports repo is an external moving part; mixed pip+distro Python tools.
- **Study notes:** Repo-add step is a unique operational dependency compared to other scripts.

### `opensuse-tumbleweed.sh`
- **Purpose:** openSUSE rolling native environment.
- **Important symbols/config:** `zypper dist-upgrade`; fully distro-provided Python tooling (`python3-black` etc.), no pip install.
- **Dependencies:** Tumbleweed package set; includes `systemtap-dtrace/systemtap-headers`.
- **Integration role:** Rolling SUSE early-warning lane.
- **Risks:** Rolling updates may break quickly; package splits/renames more common.
- **Study notes:** Compare with Leap 15 to isolate rolling-vs-enterprise behavior.

### `ubuntu-2404.sh`
- **Purpose:** Ubuntu 24.04 native environment.
- **Important symbols/config:** Debian-style apt flow; locale generation; ccache wrappers; includes `libopenwsman-dev` naming.
- **Dependencies:** Full Ubuntu LTS build/test stack with GCC/Clang and libvirt-relevant libs.
- **Integration role:** Current Ubuntu LTS baseline.
- **Risks:** LTS SRUs still shift package versions over time; relies on distro `black/flake8` packages.
- **Study notes:** Close to Debian native scripts but with Ubuntu-specific package naming differences.

### `ubuntu-2604.sh`
- **Purpose:** Ubuntu 26.04 native environment (forward LTS/testing lane).
- **Important symbols/config:** Same structure/package classes as 24.04 script.
- **Dependencies:** Ubuntu future-release equivalents for full feature matrix.
- **Integration role:** Forward-compat check for next Ubuntu cycle.
- **Risks:** Pre/early release package churn and possible dependency renames.
- **Study notes:** Diff against 24.04 script over time to track upcoming migration work.

### Cross-file synthesis notes
- **Common generated pattern:** All files are autogenerated from `lcitool` manifest; manual edits are fragile and likely overwritten.
- **Shared integration contract:** Each script provides `install_buildenv()` plus exported tool env vars consumed by CI harness.
- **Core reproducibility signals:** `/packages.txt` snapshots installed package set; ccache wrapper symlinks standardize compiler caching in jobs.
- **Primary systemic risk:** These scripts intentionally prioritize “latest distro state” over strict pinning; good for compatibility detection, weaker for bit-for-bit reproducibility.

