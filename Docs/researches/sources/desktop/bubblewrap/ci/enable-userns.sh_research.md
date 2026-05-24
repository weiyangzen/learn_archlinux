# Research: sources/desktop/bubblewrap/ci/enable-userns.sh

Source group: `group-009638-376ba9456343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/bubblewrap/ci/builddeps.sh`

- **Purpose**
  - CI bootstrap script to install build/test documentation dependencies for Bubblewrap across Debian-derived and Yum-based distros.
  - Supports optional `--clang` flag for Clang toolchain installation.

- **Important symbols/configuration**
  - `set -eux` + `set -o pipefail`: fail-fast, command tracing, pipeline error propagation.
  - `usage()`: minimal help text and exit code handling.
  - `getopt --long help,clang`: long-option parsing.
  - Distro detection:
    - `dpkg-vendor --derives-from Debian` → `apt-get` dependency set.
    - `command -v yum` → `yum` dependency set.
  - Tail `${NULL+}` in package lists: shell idiom often used to keep list formatting safe for future edits.

- **Dependencies**
  - Runtime tools: `bash`, `getopt`, package manager (`apt-get` or `yum`), `dpkg-vendor` for Debian path.
  - Installs build/doc toolchain: compilers, `meson`, `pkg-config`, libcap/libselinux dev packages, docbook/xslt stack, etc.

- **Integration role**
  - Pre-build CI step ensuring required system packages are present before configuring/building Bubblewrap.
  - Cross-distro compatibility layer for CI runners.

- **Risks / issues**
  - **Likely bug:** option parsing sets `clang=yes`, but install checks `opt_clang`; `--clang` currently has no effect.
  - Requires root privileges and network/package mirror availability.
  - Uses `yum` path only (no explicit `dnf` fallback), which may reduce portability on newer Fedora/RHEL environments.
  - `command -v yum` emits path to stdout in CI logs (harmless but noisy).

- **Study notes**
  - Verify whether `--clang` is intentionally broken or regression; expected fix is to set/check the same variable.
  - Compare installed package sets between apt/yum for feature parity (sanitizers, docs, tooling).

---

## `sources/desktop/bubblewrap/ci/enable-userns.sh`

- **Purpose**
  - CI helper to enable unprivileged user namespaces on systems where AppArmor restricts them by default.

- **Important symbols/configuration**
  - Writes `/etc/sysctl.d/99-userns.conf` with:
    - `kernel.apparmor_restrict_unprivileged_userns = 0`
  - Applies via `sysctl --system`.
  - `set -e`: exit on first failure.

- **Dependencies**
  - `bash`, root write access to `/etc/sysctl.d`, and `sysctl`.
  - Kernel/AppArmor sysctl support for that key.

- **Integration role**
  - Environment-prep step for tests/execution paths requiring unprivileged user namespace creation (core to sandboxing behavior in Bubblewrap scenarios).

- **Risks / issues**
  - Security hardening is intentionally relaxed; suitable for CI but risky on shared/production hosts.
  - Overwrites same config file each run (idempotent for content, but not merge-friendly with local admin policy).
  - `sysctl --system` reloads many sysctl files, which can have broader side effects than applying a single key.

- **Study notes**
  - Confirm runner isolation model before use.
  - If minimizing blast radius is important, consider scoped application (`sysctl -w ...`) plus cleanup after CI.

