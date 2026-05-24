# Research: sources/base-system/openssh-portable/.github/install_libcrypto.sh

Source group: `group-004274-b3396dbf7485`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/.github/ci-status.md`

**Purpose**
- Status dashboard snippet for CI/quality signals across `master` and release branches (`10.3`, `10.2`, `10.1`).

**Important symbols/configuration**
- Branch-specific badge links via query params like `?query=branch:V_10_3`.
- Tracks GitHub Actions workflows: `c-cpp.yml`, `vm.yml`, self-hosted workflows, `cifuzz.yml`.
- External quality feeds: OSS-Fuzz open issues badge and Coverity badge.

**Dependencies**
- GitHub Actions workflow files in this repo and in `openssh-portable-selfhosted`.
- External services: OSS-Fuzz and Coverity endpoints.

**Integration role**
- Human-facing CI health surface, likely referenced from repo docs/README for quick branch health checks.

**Risks**
- Badge drift if branch names/workflow names change.
- External badge endpoints can fail or lag independently of repo health.

**Study notes**
- Release branches use `V_10_x` branch naming convention in workflow queries.
- Self-hosted and upstream self-hosted are split, implying separate infra trust domains.

---

## `sources/base-system/openssh-portable/.github/configs`

**Purpose**
- Central CI test-matrix config resolver: maps a `config` name + host traits to build/test env vars.

**Important symbols/configuration**
- Core outputs: `CONFIGFLAGS`, `LIBCRYPTOFLAGS`, `SSHD_CONFOPTS`, `TEST_TARGET`, `LTESTS`, `SKIP_LTESTS`, `SUDO`.
- Defaults: `TEST_TARGET="tests compat-tests"`, `TEST_SSH_FAIL_FATAL=yes`, unsafe perms enabled for tests.
- Large `case "$config"` defines compiler modes, sanitizers, crypto backends, interop targets, valgrind slices, PAM/Krb/libedit, etc.
- Host-based overrides via `TARGET_HOST` and `./config.guess` tune flags and skipped tests for AIX/Minix/OpenWRT/Darwin/Cygwin/Solaris/etc.
- OpenSSL auto-detection fallback sets `--with-ssl-dir` when acceptable versions are found; otherwise forces `--without-openssl` and often `t-exec`.
- Allows `LTESTS` override from caller (`OVERRIDE_LTESTS`).

**Dependencies**
- Toolchain binaries (`gcc`, `clang-*`, `musl-gcc`), `openssl`, `plink`, platform tools.
- `config.guess` script output.
- Downstream scripts (`configure.sh`, `run_test.sh`, `setup_ci.sh`) that source/export these vars.

**Integration role**
- Single source of truth for CI behavior; orchestrates portability/interop/security coverage while controlling runtime cost via targeted skips/splits.

**Risks**
- High complexity and implicit coupling to test names; stale `SKIP_LTESTS` entries can hide regressions.
- Stringly-typed config naming means typo-prone matrix entries.
- OpenSSL version pattern checks are heuristic; may misclassify future version strings.

**Study notes**
- Sanitizer configs intentionally relax/changing security features (`chroot=chdir`, no hardening) to make instrumentation viable.
- Valgrind paths split test sets (`valgrind-1..4`) to stay within CI time limits.
- `SUDO` is dynamically blanked on unsupported platforms (Windows/Cygwin), impacting setup scripts.

---

## `sources/base-system/openssh-portable/.github/configure.sh`

**Purpose**
- Wrapper to source `.github/configs` and run `./configure` with computed env/flags.

**Important symbols/configuration**
- Prints shell-style command preview with `CC/CFLAGS/CPPFLAGS/LDFLAGS` when set.
- Executes `./configure ${CONFIGFLAGS}`.

**Dependencies**
- `.github/configs` for variable generation.
- Project `./configure` script.

**Integration role**
- Deterministic bridge between matrix config names and autoconf invocation in CI jobs.

**Risks**
- Uses `printf "$ "` with variable-less literal; harmless but non-idiomatic.
- No quoting around `${CONFIGFLAGS}` expansion by design; assumes well-formed flags string.

**Study notes**
- Good place to inspect effective configure line in CI logs before build failures.

---

## `sources/base-system/openssh-portable/.github/install_dropbear.sh`

**Purpose**
- Build/install a specified Dropbear revision under `/usr/local` for interop testing.

**Important symbols/configuration**
- Uses cached `/tmp/dropbear-clean` clone, then copies to `/tmp/dropbear` for clean checkout/build.
- Runs `autoreconf`, `./configure`, `make`, `sudo make install`.
- Captures build output to `/tmp/db-build.log`; prints log on failure.

**Dependencies**
- Network access to `https://github.com/mkj/dropbear.git`.
- Autotools toolchain and sudo privileges.

**Integration role**
- Supports `dropbear-*` configs/tests in `run_test.sh`/`setup_ci.sh` interop pipelines.

**Risks**
- Global git config mutation (`advice.detachedHead false`) inside script context.
- Reusing `/tmp` state can mask reproducibility issues if cache is stale/corrupt.

**Study notes**
- Final version check uses `/usr/local/bin/dbclient -V`, confirming installed artifact, not build tree output.

---

## `sources/base-system/openssh-portable/.github/install_libcrypto.sh`

**Purpose**
- Build/install chosen OpenSSL/libcrypto tree into a destination prefix, with optional ABI-compat target selection and dry-run mode.

**Important symbols/configuration**
- Flags: `-a` ABI compatibility test mode, `-n` dry run.
- Positional args: `openssl-$branch/tag`, `destdir`, optional configure opts.
- ABI mode rewrites requested version to “next” branch/tag logic for compatibility checks.
- Build steps: `git checkout`, `./config no-threads shared ... --prefix`, `make -j4`, `sudo make install_sw`.

**Dependencies**
- `git`, OpenSSL source repo, compiler toolchain, sudo.
- Assumes clone at `${HOME}/openssl` (creates if missing).

**Integration role**
- Provisioning backend for `setup_ci.sh` when matrix requires specific OpenSSL variants.

**Risks**
- Version parsing logic is pattern-sensitive and partial (focused on OpenSSL 3.x/4.x naming).
- `opts="$3"` captures only one extra arg token; multi-arg options must be passed carefully by caller.
- No signature verification for fetched source (trusts GitHub repo state).

**Study notes**
- `install_sw` avoids installing docs/manpages; optimized for CI runtime.

---

## `sources/base-system/openssh-portable/.github/install_putty.sh`

**Purpose**
- Download/build/install selected PuTTY release or snapshot for SSH interop tests.

**Important symbols/configuration**
- Version-to-URL mapping:
  - `snapshot` → tartarus snapshot tarball.
  - numeric version → `the.earth.li` release tarball path.
- Build path `/tmp/puttybuild`; chooses CMake flow if `CMakeLists.txt` exists, otherwise autotools.
- Verifies install via `/usr/local/bin/plink -V`.

**Dependencies**
- `wget`, tar, build toolchain (`cmake` or `configure/make`), sudo.
- External PuTTY distribution servers.

**Integration role**
- Enables `putty-*` and `putty-versions` CI interop coverage in `run_test.sh`.

**Risks**
- Cached tarball reuse in `/tmp` can hide upstream changes or partial downloads.
- No checksum/signature verification of downloaded tarballs.

**Study notes**
- Script adapts to PuTTY build-system transitions by probing for `CMakeLists.txt`.

---

## `sources/base-system/openssh-portable/.github/run_test.sh`

**Purpose**
- Execute regression/unit/interop tests using config-derived env, including special loops for multi-version PuTTY/Dropbear testing.

**Important symbols/configuration**
- Sources `.github/configs $1`; ensures `/var/empty` exists when sudo available.
- Optional hostbased-auth setup when `TEST_SSH_HOSTBASED_AUTH` is set.
- Constructs `env` wrapper for propagated vars (`SUDO`, `TCMALLOC_STACKTRACE_METHOD`, `TEST_SSH_SSHD_ENV`).
- Special modes:
  - `putty-versions`: iterates fixed PuTTY versions + `snapshot`.
  - `dropbear-versions`: iterates tags until pre-2020 cutoff.
- Regular execution passes `SKIP_LTESTS` and optional `LTESTS`.
- PAM-aware rerun: if `UsePam` requested, reruns `t-exec` with `TEST_SSH_SSHD_CONFOPTS`.

**Dependencies**
- Make targets from OpenSSH test harness (`tests`, `compat-tests`, `t-exec`, `interop-tests`, etc.).
- Installer helper scripts for PuTTY/Dropbear.
- Optional sudo/root writes under `/usr/local/etc`.

**Integration role**
- Main CI test dispatcher after build/configure, including interop matrix expansion and environment-specific reruns.

**Risks**
- `set -ex` + long loops can produce large logs and slower feedback.
- Hostbased setup mutates `/usr/local/etc`; failures here can affect later steps in shared runners.
- Version lists are hardcoded; missing new interop versions unless manually updated.

**Study notes**
- Dropbear loop intentionally stops at versions older than 2020, limiting support window validation.

---

## `sources/base-system/openssh-portable/.github/setup_ci.sh`

**Purpose**
- Provision OS-specific dependencies/tools and optional third-party crypto/client stacks before configure/build/test.

**Important symbols/configuration**
- Inputs: `config`, `target`; sources `.github/configs`.
- Detects platform (`config.guess`) and selects packager: `apt`, `brew`, `setup` (Cygwin).
- Expands logical targets from config flags (`--with-pam`, `--with-libedit`, `kitchensink` decomposition).
- Maps targets to package and installer actions (`INSTALL_OPENSSL`, `INSTALL_LIBRESSL`, `INSTALL_BORINGSSL`, `INSTALL_AWSLC`, `INSTALL_ZLIB`, `INSTALL_DROPBEAR`, `INSTALL_PUTTY`, `INSTALL_HARDENED_MALLOC`).
- Retries package install up to 3 times.
- Ephemeral VM path sets random password for `runner` on `ubuntu-*` to enable password-auth regressions.

**Dependencies**
- OS package managers and sudo.
- Helper scripts: `install_libcrypto.sh`, `install_dropbear.sh`, `install_putty.sh`.
- External repos/tarball sources (OpenSSL, LibreSSL, BoringSSL, AWS-LC, zlib, hardened_malloc).

**Integration role**
- CI environment bootstrap layer; ensures matrix configs are materially testable before compile/test stages.

**Risks**
- Broad system mutation (sudoers edits, ACL edits, OpenSSL config edits on Cygwin) can be fragile.
- Some installs pin weakly (e.g., branch names) or not at all (latest master), reducing reproducibility.
- Potential typo/logic bug: `if [ ! -z "PACKAGES" ]; then` checks literal string, always true in brew branch.

**Study notes**
- Script encodes many platform-specific CI workarounds (Ubuntu home perms, macOS sudo rules, Cygwin ACL and OpenSSL policy tweaks), indicating historical runner incompatibilities.
- Security-key/FIDO dependencies are optional and gated, with dedicated PPA path on apt systems.

