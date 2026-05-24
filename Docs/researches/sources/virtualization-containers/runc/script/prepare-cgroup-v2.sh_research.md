# Research: sources/virtualization-containers/runc/script/prepare-cgroup-v2.sh

Source group: `group-037052-0f7956f7a16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/script/build-libpathrs.sh`
- **Purpose:** Downloads, verifies, builds, and installs `libpathrs` (native + optional cross targets), then preserves source tarball/signature for license/compliance and release artifacts.
- **Important symbols/config:**
  - `GOARCH_TO_RUST_TARGET`, `RUST_TARGET_TO_CC`: architecture mapping layers (Go arch -> Rust target -> cross GCC).
  - `LIBPATHRS_SHA256`: pinned release checksums (currently `0.2.4`).
  - `generate_cargo_config()`: emits per-target Cargo linker/rustflags config.
  - `build_libpathrs(ver, dest, go_arches...)`: main pipeline.
- **Dependencies:** `lib.sh:get_platform`, `wget`, `sha256sum`, `tar`, `mktemp`, `make`, `cargo`/`cargo auditable`, `rustc`, `awk`, `/proc/self/maps`.
- **Integration role:** Used by release/CI setup scripts to provide deterministic shared/static library builds and source redistribution.
- **Risks:**
  - Trust model depends on hardcoded SHA list maintenance.
  - Cross-target toolchain naming assumes distro triple conventions; RedHat note explicitly avoids cross there.
  - `cargo clean` after each build increases runtime.
- **Study notes:** `libdir` auto-detection via loaded `libc.so` path is a portability workaround for distro-specific library locations under system prefixes.

### `sources/virtualization-containers/runc/script/build-seccomp.sh`
- **Purpose:** Downloads, verifies, builds, and installs `libseccomp` for native and additional architectures; keeps source tarball/signature.
- **Important symbols/config:**
  - `SECCOMP_SHA256`: pinned checksums for `2.5.5/2.5.6/2.6.0`.
  - `build_libseccomp(ver, dest, arches...)`.
  - Uses `set_cross_vars` from `lib.sh` per arch before `./configure --host`.
- **Dependencies:** `lib.sh`, autotools build (`configure`, `make`), `wget`, `sha256sum`, standard tar/mktemp tools.
- **Integration role:** Feeds release build with known libseccomp ABI/version and cross-compiled pkg-config trees.
- **Risks:**
  - Requires checksum table updates for new versions.
  - Cross builds rely on host cross-compilers existing and matching `HOST` naming.
- **Study notes:** Resets `CFLAGS` each loop to avoid cross-build contamination.

### `sources/virtualization-containers/runc/script/check-config.sh`
- **Purpose:** Host/kernel preflight checker for container runtime requirements (required + optional kernel config/features).
- **Important symbols/config:**
  - Config discovery: `possibleConfigs`, `search_config`, optional CLI arg.
  - Kernel version helpers: `kernel_lt`, `kernel_ge`.
  - Config probes: `is_set`, `is_set_in_kernel`, `is_set_as_module`.
  - Output helpers: `wrap_good/bad/warning` with ANSI coloring.
  - Feature lists (`flags` arrays), conditional checks keyed to kernel version and cgroup mode.
- **Dependencies:** `uname`, `zgrep/zcat`, `stat`, `awk`, `/proc/mounts`, `/etc/os-release`, AppArmor tooling presence checks.
- **Integration role:** Diagnostic utility for developers/operators to validate runtime host readiness before running runc/container workloads.
- **Risks:**
  - Heuristic detection may miss unusual distro layouts.
  - Uses shell regex-like pattern `CONFIG_$1=[y|m]` (character class semantics are slightly loose).
  - Some checks are kernel-version gated by hardcoded thresholds; can drift as kernel behavior evolves.
- **Study notes:** Strong backward-compatibility intent: many checks are conditionally included for older kernels with commit references explaining cutoff points.

### `sources/virtualization-containers/runc/script/keyring_addkey.sh`
- **Purpose:** Appends a maintainer/release key block to `runc.keyring` with metadata linking key to GitHub handle.
- **Important symbols/config:**
  - Inputs: `<github-handle> <keyid>`.
  - Appends `gpg --list-keys` output plus armored minimal/clean export with `Comment: github=<handle>`.
- **Dependencies:** `gpg`, writable repo root keyring file.
- **Integration role:** Key management helper for release trust store updates.
- **Risks:**
  - Appends blindly (no duplicate detection, no validation against MAINTAINERS here).
  - Relies on local GPG key availability and correctness of provided key ID.
- **Study notes:** Validation is intentionally delegated to `keyring_validate.sh`.

### `sources/virtualization-containers/runc/script/keyring_validate.sh`
- **Purpose:** Validates `runc.keyring` integrity against project maintainers and GitHub-published keys.
- **Important symbols/config:**
  - Builds temporary isolated GPG homedir/keyrings (`tmp_gpgdir`).
  - `gpg_user(username, ...)`: per-maintainer keyring operations.
  - Extracts maintainers from `MAINTAINERS`, imports `https://github.com/<user>.gpg`.
  - Verifies every armored key block has `github=` comment.
  - Verifies each block fingerprint/subkey matches imported keys for declared maintainer.
- **Dependencies:** `curl`, `gpg`, `sed`, `awk`, `grep`, `mktemp`, `MAINTAINERS`, `runc.keyring`.
- **Integration role:** Release-security gate to ensure trusted keyring only contains keys owned by maintainers.
- **Risks:**
  - Network dependence on GitHub key endpoint.
  - Parsing assumptions on MAINTAINERS line format and comment pattern (`\w+` usernames).
  - If a maintainer has no GitHub GPG keys, script warns; downstream key checks for that user may fail depending on keyring content.
- **Study notes:** Checks subkeys too (via `--with-colons` `fpr` records), which is stricter than primary-key-only validation.

### `sources/virtualization-containers/runc/script/lib.sh`
- **Purpose:** Shared helper library for platform/triple detection and cross-compilation env setup.
- **Important symbols/config:**
  - `get_platform()`: maps `/etc/os-release` identity to triple platform segment (`suse-linux`, `redhat-linux`, fallback `linux-gnu`).
  - `set_cross_vars(arch)`: exports `HOST`, `GOARCH`, optional `GOARM`, `CC`, `STRIP`, and adjusts `CFLAGS` (`386` special `-m32` + cpu type).
- **Dependencies:** `/etc/os-release`, shell environment (`CFLAGS`), external cross toolchains named from `HOST`.
- **Integration role:** Core utility consumed by seccomp/pathrs/release scripts to normalize cross-build behavior.
- **Risks:**
  - Distro mapping is heuristic and may miss niche IDs.
  - Unsupported arch exits hard.
  - Assumes gcc/strip tool naming conventions.
- **Study notes:** `386` handling differs on SUSE (`i586`) vs others (`i686`) to match package/toolchain realities.

### `sources/virtualization-containers/runc/script/prepare-cgroup-v2.sh`
- **Purpose:** Container entrypoint helper to enable cgroup v2 delegation so nested runc tests can run.
- **Important symbols/config:**
  - Guards on `/sys/fs/cgroup/cgroup.controllers` existence.
  - Moves current process to `/sys/fs/cgroup/init`, then writes `+controller` list to `cgroup.subtree_control`.
- **Dependencies:** Writable cgroup filesystem, `sed`, container privileges compatible with cgroup manipulation.
- **Integration role:** Used by test Dockerfile runtime environment prep.
- **Risks:**
  - Requires specific privileges/cgroup mount options; can fail in restricted containers.
  - Modifies host-visible cgroup tree inside container namespace context.
- **Study notes:** Minimal and intentional; no fallback for cgroup v1.

### `sources/virtualization-containers/runc/script/release_build.sh`
- **Purpose:** End-to-end release artifact builder: binaries (native + optional cross), source tarball, checksums.
- **Important symbols/config:**
  - Defaults: `LIBSECCOMP_VERSION=2.6.0`, `LIBPATHRS_VERSION=0.2.4`.
  - `build_project(dest, native_arch, arches...)` builds dependencies and static runc binaries.
  - Reproducibility flags: linker `-w -s -buildid=`, build `-a`.
  - CLI options: `-a -c -H -r -v`.
- **Dependencies:** `go`, `make`, `git`, `xz`, hashing tool (`sha256sum` default), `build-seccomp.sh`, `build-libpathrs.sh`, cross toolchains.
- **Integration role:** Primary release-packaging script used by maintainers/CI release workflows.
- **Risks:**
  - Deletes release dir via `rm -rf`.
  - If cross deps/toolchains missing, build fails mid-pipeline.
  - Sanity-check only verifies libseccomp version on native binary, not cross binaries.
- **Study notes:** Supports prebuilt `/opt/runc-dylibs` optimization for Docker-based release environments.

### `sources/virtualization-containers/runc/script/release_sign.sh`
- **Purpose:** Signs release artifacts and verifies signatures/checksums/trusted key provenance.
- **Important symbols/config:**
  - CLI options: `-S` key id, `-H` hash cmd, `-r`, `-v`.
  - `gpg_cansign` preflight; skips signing if no usable key.
  - Imports trusted project keyring, fetches seccomp/libpathrs signer keys from `keys.openpgp.org`.
  - Verifies signer key is in project keyring via clearsign roundtrip.
  - Interactive pause for manual trusted-key review.
- **Dependencies:** `gpg`, network keyserver access, writable release dir (may `sudo chown`), generated artifacts from `release_build.sh`.
- **Integration role:** Release trust-chain enforcement and publication-ready signature generation.
- **Risks:**
  - Interactive `read` blocks automation unless handled.
  - External keyserver/network dependency.
  - `sudo chown` assumes sudo availability and permissions.
- **Study notes:** Performs both detached-signature verification and signed checksum verification, plus upstream dependency tarball signature checks.

### `sources/virtualization-containers/runc/script/setup_host.sh`
- **Purpose:** CI host bootstrap for Fedora/EL: packages, CRIU/BATS handling, libpathrs install, rootless/cgroup test prep.
- **Important symbols/config:**
  - Tunables: `LIBPATHRS_VERSION`, `BATS_VERSION`.
  - DNF config branches by `PLATFORM_ID` (`el8/el9/el10/fedora`) with repo enablement differences.
  - Installs core RPM set including toolchain/build/test/runtime deps.
  - EL8 special handling: newer CRIU COPR, manual BATS install from GitHub.
  - Calls `build-libpathrs.sh /usr`, `setup_rootless.sh`, and sets systemd user delegation + unsafe test env var.
- **Dependencies:** `dnf`, network repos, `git`, systemd, root privileges, companion scripts.
- **Integration role:** Canonical environment prep for CI test matrix.
- **Risks:**
  - Distro/repo assumptions may break on mirror/repo changes.
  - Edits system files (`/etc/profile.d`, `/etc/sudoers.d`, systemd drop-ins).
  - Enables `RUNC_ALLOW_UNSAFE_TESTS=yes` globally for root shell context.
- **Study notes:** Includes retry loop for DNF mirror instability and excludes kernel updates to reduce CI variance.

### `sources/virtualization-containers/runc/script/setup_rootless.sh`
- **Purpose:** Creates a dedicated `rootless` user and SSH key setup for rootless test flows.
- **Important symbols/config:**
  - Adds UID `2000` user with home `/home/rootless`.
  - Generates ECDSA key at `$HOME/.ssh/rootless.key`.
  - Installs private/public keys into rootless account (`id_ecdsa`, `authorized_keys`) and fixes ownership.
- **Dependencies:** `sudo`, `useradd`, `ssh-keygen`, filesystem permissions.
- **Integration role:** Supporting test infra for scripts/tests that require `ssh rootless@localhost`.
- **Risks:**
  - Re-running can collide with existing user/key state.
  - Copies same private key into rootless account; acceptable for test env but weak for production security posture.
- **Study notes:** Explicitly scoped to test automation convenience, not hardened host-user provisioning.

