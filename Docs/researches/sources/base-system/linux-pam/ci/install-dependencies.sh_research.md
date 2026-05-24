# Research: sources/base-system/linux-pam/ci/install-dependencies.sh

Source group: `group-003689-2e101de20a0a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/ci/build.sh`

**Purpose**
- CI build-and-verify driver for `linux-pam` using Meson/Ninja.
- Enforces strict build settings and validates repository cleanliness after test/install steps.

**Important symbols / configuration**
- Base Meson opts: `-Doptimization=2 -Dwerror=true -Dpam_lastlog=enabled`.
- Conditional Meson flags from env:
  - `VENDORDIR` → `-Dvendordir=...` (only if non-empty and not containing `/`, or empty string path pattern logic).
  - `USE_LOGIND=yes` → `-Dlogind=enabled`
  - `USE_OPENSSL=yes` → `-Dopenssl=enabled`
  - `ENABLE_DEBUG=yes` → `-Dpam-debug=true`
- Toolchain/env introspection block prints:
  - kernel info (`uname`), libc path/version, compiler version, `meson`, `ninja`, kernel headers version via `linux/version.h`.

**Dependencies**
- Runtime tools expected: `sh`, `uname`, `ldd`, `sed`, `head`, C compiler (`$CC`), `meson`, `ninja`, `git`.
- Build system: Meson project with install/test targets.

**Integration role**
- Central CI step after dependency setup: configure (`meson setup`), build (`meson compile`), install into staged `DESTDIR`, run tests (`meson test`).
- Final guard: fails if `git status --porcelain` reports untracked files, catching side effects from build/test/install.

**Risks / edge cases**
- `set -e -x` (`#!/bin/sh -ex`) makes failures immediate; brittle if any probe command is unavailable.
- `$CC` must be set and invokable; otherwise environment-report and kernel-header probe fail.
- Untracked-file check may fail on generated artifacts not `.gitignore`d, causing CI noise.
- `mkdir build` assumes clean workspace (no preexisting `build` dir).

**Study notes**
- Good example of CI hardening via `-Dwerror=true` and post-run tree cleanliness checks.
- Kernel headers version extraction using preprocessor is a useful portability pattern.

---

### `sources/base-system/linux-pam/ci/install-dependencies.sh`

**Purpose**
- CI dependency bootstrapper for Debian/Ubuntu environments, with retry logic and optional toolchain/target/check-mode extras.

**Important symbols / configuration**
- `packages` baseline includes build/doc/test deps (e.g., `bison`, `flex`, `gettext`, `meson`, `pkg-config`, `libaudit-dev`, `libselinux1-dev`, `libssl-dev`, plus `$CC`).
- `sudo` autodetection: uses `sudo` if present, else runs commands directly.
- `retry_if_failed()`: retries command up to 100 times with 1s delay.
- `apt_get_install()`: one-time `apt-get update`, then minimal install flags:
  - `--no-install-suggests --no-install-recommends`.
- Conditional behavior:
  - `CC=gcc-*` → adds Ubuntu toolchain PPA.
  - `TARGET in {x32,x86}` → adds `gcc-multilib` and possibly `$CC-multilib`.
  - `USE_LOGIND=yes` → adds `libsystemd-dev`.
  - `CHECK=coverage` → installs `lcov`, `python-pip`, `python-setuptools`, then `pip install --user codecov`.
  - `CHECK=valgrind` → installs `valgrind`.

**Dependencies**
- Requires APT-based distro tools: `apt-get`, optional `add-apt-repository`, `seq`, `nproc`, `pip`.
- Network/package mirrors availability is assumed.

**Integration role**
- Prepares the environment consumed by `ci/build.sh`.
- Encodes matrix-specific CI setup (compiler variants, architecture targets, instrumentation modes).

**Risks / edge cases**
- Uses legacy `pip`/Python package names (`python-pip`, `python-setuptools`) that may break on newer distros.
- Adding `ppa:ubuntu-toolchain-r/test` changes package provenance and may introduce non-reproducibility.
- Retry loops can mask persistent failures until timeout-ish exhaustion.
- `$CC` appended directly into package list assumes matching package name exists.

**Study notes**
- Retry wrapper plus one-time update flag is a practical CI optimization pattern.
- Script is distro-specific; portability to non-APT systems would require abstraction/rewrite.

