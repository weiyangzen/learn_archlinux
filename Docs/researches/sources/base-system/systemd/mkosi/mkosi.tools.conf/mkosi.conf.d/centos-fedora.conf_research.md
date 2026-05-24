# Research: sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/centos-fedora.conf

Source group: `group-008550-805c21fd76c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/arch.conf`

- **Purpose**: Arch-specific mkosi tools overlay that adds build/lint/test tooling when `Distribution=arch`.
- **Important symbols/configuration**:
  - `[Match] Distribution=arch` selects this fragment only for Arch images.
  - `[Content] PrepareScripts=%D/mkosi/mkosi.images/build/mkosi.conf.d/arch/mkosi.prepare` adds a distro prep hook.
  - `Packages=` includes base OS plus developer tools (`clang-tools-extra`, `mypy`, `ruff`, `shellcheck`, `lcov`, `gh`, `liburing`, `musl`, `pkgconf`).
- **Dependencies**: Relies on Arch package names and a repo-local prepare script at the `%D/.../arch/mkosi.prepare` path.
- **Integration role**: Provides Arch parity for systemd tooling/CI tasks (static analysis, linting, coverage, musl-related build support).
- **Risks**:
  - Hard dependency on prepare script path existing.
  - Package rename/removal in Arch repos can break image construction.
  - `base` pulls broad transitive deps, which may reduce reproducibility.
- **Study notes**: Compare this package set with Fedora/openSUSE variants to track cross-distro tool equivalence.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/centos-fedora.conf`

- **Purpose**: Shared tools fragment for CentOS/Fedora-family builds.
- **Important symbols/configuration**:
  - `[Match] Distribution=|fedora` and `Distribution=|centos` apply to both families (exact matcher semantics depend on mkosi’s `|` handling).
  - `PrepareScripts=%D/.../centos-fedora/mkosi.prepare` indicates shared prep logic.
  - Packages focus on sanitizer/build infra: `rpm-build`, `libasan`, `libubsan`, `compiler-rt`, plus `clang-tools-extra`, `python3-mypy`, `liburing-devel`.
- **Dependencies**: Requires RPM-based package naming and the shared prepare script path.
- **Integration role**: Centralizes common RHEL/Fedora tooling for mkosi images, likely reducing duplication across distro-specific fragments.
- **Risks**:
  - Pattern matching behavior for `Distribution=|...` must remain stable.
  - Sanitizer package availability/version differences across CentOS vs Fedora may diverge.
- **Study notes**: Check interaction with `fedora.conf` (both may apply depending on mkosi layering rules).

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/debian-ubuntu.conf`

- **Purpose**: Shared Debian/Ubuntu tooling profile.
- **Important symbols/configuration**:
  - `[Match]` contains `Distribution=|debian` and `Distribution=|ubuntu`.
  - Uses `PrepareScripts=%D/.../debian-ubuntu/mkosi.prepare`.
  - `Packages=` includes quality/dev tools (`clang-tidy`, `coccinelle`, `lcov`, `liburing-dev`, `mypy`, `shellcheck`).
- **Dependencies**: Debian-style package names and a Debian/Ubuntu-specific prepare script.
- **Integration role**: Supplies lint/static-analysis and liburing build deps for Debian-family mkosi tool images.
- **Risks**:
  - Shared profile may mask distro-specific package quirks between Debian and Ubuntu.
  - If `mypy` package naming changes (vs `python3-mypy` in other distros), builds may fail.
- **Study notes**: Useful baseline for “minimal common tools” compared with the larger postmarketOS set.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/fedora.conf`

- **Purpose**: Fedora-only additive package fragment.
- **Important symbols/configuration**:
  - `[Match] Distribution=fedora` is exact and distro-specific.
  - No `PrepareScripts` here; appears to layer extra packages only.
  - Adds Fedora package names: `gh`, `musl-libc`, `musl-clang`, `musl-gcc`, `libgcrypt-devel`, `libgpg-error-devel`, `ruff`, `coccinelle`, `shellcheck`, `lcov`.
- **Dependencies**: Fedora repos providing musl toolchain and crypto dev libs.
- **Integration role**: Likely complements `centos-fedora.conf` with Fedora-only extras (notably musl wrappers and additional lint tools).
- **Risks**:
  - Potential duplication/conflict with shared CentOS/Fedora fragment if both apply.
  - Musl wrapper packages are Fedora-specific and prone to distro-version drift.
- **Study notes**: Verify final merged package list resolution order in mkosi for Fedora targets.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/opensuse.conf`

- **Purpose**: openSUSE-specific tools/deps configuration.
- **Important symbols/configuration**:
  - `[Match] Distribution=opensuse`.
  - `PrepareScripts=%D/.../opensuse/mkosi.prepare`.
  - Packages include RPM tooling and analyzers (`rpm-build`, `clang-tools`, `coccinelle`, `lcov`, `gh`, `mypy`, `python3-ruff`, `ShellCheck`, `liburing-devel`, `libtss2-tcti-device0`).
- **Dependencies**: openSUSE package naming conventions and prepare script path.
- **Integration role**: Enables openSUSE mkosi images to run similar CI/build analysis workloads as other distros.
- **Risks**:
  - Case difference `ShellCheck` vs `shellcheck` may be intentional for openSUSE naming, but is an easy portability footgun.
  - TPM/liburing package names are distro-specific and version-sensitive.
- **Study notes**: Cross-check with Fedora/CentOS rpm-based configs for parity gaps.

## `sources/base-system/systemd/mkosi/mkosi.tools.conf/mkosi.conf.d/postmarketos.conf`

- **Purpose**: Canonical postmarketOS (musl-native) dependency set for systemd musl CI builds.
- **Important symbols/configuration**:
  - `[Match] Distribution=postmarketos`.
  - Comment explicitly states this list is authoritative for `.github/workflows/unit-tests.yml` `build-musl` job.
  - No `PrepareScripts`; unlike other distros, deps are enumerated directly in `Packages=`.
  - Very broad package set covering build toolchain, kernel/userspace integration libs, security/crypto, TPM2 stack, Python tooling, linting, and test/runtime utilities.
- **Dependencies**:
  - Alpine/postmarketOS-style package naming (`*-dev`, `py3-*`, `build-base`).
  - Tight coupling to the referenced GitHub Actions musl job.
- **Integration role**: Acts as the most complete musl build environment definition; likely used to ensure CI reproducibility for musl-targeted systemd builds.
- **Risks**:
  - Large explicit dependency surface increases maintenance burden and breakage risk from package repository churn.
  - Divergence risk between this list and workflow expectations despite comment claiming canonical status.
  - Mixed runtime/dev packages can increase image size and reduce minimality.
- **Study notes**:
  - Treat this file as a dependency contract for musl CI.
  - High-value follow-up is diffing this list against the workflow and any downstream packaging metadata to detect drift early.

