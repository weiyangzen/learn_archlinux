# Research: sources/base-system/systemd/mkosi/mkosi.postinst.chroot

Source group: `group-008463-70978bcae1df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/mkosi/mkosi.clangd`
- **Purpose**: Wrapper to run `clangd` against mkosi build artifacts, including container/Flatpak-host boundary handling.
- **Important symbols/config**: `SPAWN=(flatpak-spawn --host)` when available; `mkosi box -- clangd`; `--compile-commands-dir=build`; `--path-mappings="$(pwd)/mkosi/mkosi.tools/usr/include=/usr/include"`.
- **Dependencies**: `bash`, optional `flatpak-spawn`, `mkosi`, `clangd`.
- **Integration role**: Developer tooling entrypoint so language server resolves headers/compile DB from mkosi-managed environment.
- **Risks**: Hardcoded path mapping and `build` compile DB assumption can break if directory layout changes.
- **Study notes**: Check how/where `compile_commands.json` is generated in this repo; verify include path parity between host and mkosi tools tree.

### `sources/base-system/systemd/mkosi/mkosi.clean`
- **Purpose**: Cleanup hook removing generated package artifacts from output directory.
- **Important symbols/config**: Uses `OUTPUTDIR`; deletes `*.rpm`, `*.deb`, `*.pkg.tar`, and `systemd.raw`.
- **Dependencies**: `bash`, `rm`, environment variable `OUTPUTDIR`.
- **Integration role**: Prevents stale artifacts from polluting subsequent mkosi runs.
- **Risks**: Broad glob deletion in `OUTPUTDIR`; correctness depends on `OUTPUTDIR` being set safely.
- **Study notes**: Confirm mkosi lifecycle hook ordering so cleanup does not race with artifact collection.

### `sources/base-system/systemd/mkosi/mkosi.conf`
- **Purpose**: Primary mkosi build/runtime definition for systemd test image/artifact generation.
- **Important symbols/config**:
  - `[Config]`: `MinimumVersion` pinned to commit; dependency chain (`minimal-base`, `minimal-0`, `minimal-1`); extensive `PassEnvironment`.
  - `[Output]/[Build]`: output/build/cache directories, incremental build, `WithTests=no`.
  - `[Validation]`: `SignExpectedPcr=yes`, `SecureBoot=yes`, auto-enroll enabled.
  - `[Content]`: injected extra trees and minimal images; explicit kernel cmdline; package set.
  - `[Runtime]`: autologin/noauth credentials for multiple consoles, `TPM/VSock/KVM=yes`.
  - `[Include]`: includes sanitizer/coverage/pkg env snippets.
- **Dependencies**: mkosi, systemd tooling (`repart`, ukify/signing paths), package manager ecosystem, referenced included config files and generated minimal artifacts.
- **Integration role**: Central contract connecting build inputs, security settings, runtime behavior, and test fixtures.
- **Risks**: Large kernel cmdline near size limits (comment already warns); permissive autologin/noauth is test-only sensitive; strong coupling to external artifact names/paths.
- **Study notes**: Map variable placeholders (`%O`, `%D`, `%a`) to mkosi expansion behavior; review included files for distro-specific overrides.

### `sources/base-system/systemd/mkosi/mkosi.finalize`
- **Purpose**: Finalization hook to stamp update markers, optionally build signed boot addon, and install cert/key into image.
- **Important symbols/config**: `touch -r` on `.updated` files; `EFI_ARCHITECTURE` guard; `ukify build --stub ... --secureboot-certificate ... --secureboot-private-key ...`; copies `mkosi.crt` and `mkosi.key` to `/usr/share/`.
- **Dependencies**: `bash`, `ukify`, build env vars (`BUILDROOT`, `SRCDIR`, `EFI_ARCHITECTURE`), existing stub path.
- **Integration role**: Bridges build output to secure-boot/test-signing expectations used by later boot or verification tests.
- **Risks**: Private key copied into image (acceptable for test context, high-risk if reused outside); addon cmdline is placeholder (`addonfoobar`).
- **Study notes**: Track consumers of `/usr/share/mkosi.key` and addon EFI file in test suite.

### `sources/base-system/systemd/mkosi/mkosi.functions`
- **Purpose**: Defines `make_sysext_unsigned()` helper to produce unsigned sysext DDI image from `/usr`.
- **Important symbols/config**:
  - Guard on `SYSEXT`.
  - Writes repart definition `sysext-unsigned.repart.d/10-root.conf` (`Type=root`, `Format=erofs`, `CopyFiles=/usr/`, `Minimize=best`).
  - Generates `extension-release.systemd` from `/usr/lib/os-release` (`ID`, `VERSION_ID`, `SYSEXT_LEVEL`, `ARCHITECTURE`).
  - Chooses fs type via `mkfs.erofs` presence fallback to `squashfs`.
  - Runs `systemd-repart` via `$BUILDDIR/systemd-repart` with `SYSTEMD_REPART_OVERRIDE_FSTYPE_ROOT`.
- **Dependencies**: systemd-repart binary in build dir, `mkfs.erofs` optional, os-release, env vars (`SYSEXT`, `BUILDDIR`, `ARCHITECTURE`, etc.).
- **Integration role**: Builds portable extension artifacts aligned with systemd sysext metadata conventions.
- **Risks**: Assumes writable `/usr/lib/systemd/repart/...` in execution context; fallback fs changes runtime characteristics/compression.
- **Study notes**: Verify how/where this function is sourced and invoked; compare unsigned image flow vs signed sysext path.

### `sources/base-system/systemd/mkosi/mkosi.postinst.chroot`
- **Purpose**: Post-install chroot hook handling artifact export, distro normalization, test fixture prep, and optional PKCS#11 token setup.
- **Important symbols/config**:
  - Copies built packages/raw images from `BUILDDIR` to `OUTPUTDIR`.
  - `authselect` profile selection (`local` vs `minimal`) with optional `with-systemd-homed`.
  - Resolv.conf/nsswitch/keyboard cleanup and masking of problematic services.
  - Verity signature processing: `strings | jq` to extract `.rootHash` and `.signature` -> `.roothash` and `.roothash.p7s`.
  - Builds `keydev.raw` via `systemd-repart` with credentials/definitions paths.
  - PKCS#11 gates (`can_test_pkcs11`) and setup (`setup_pkcs11_token`) with SoftHSM, keypair/cert generation/import, and cryptsetup service drop-in env.
- **Dependencies**: broad toolchain (`authselect`, `jq`, `base64`, `systemctl`, `systemd-repart`, `softhsm2-util`, `pkcs11-tool`, `certtool`, `pkg-config`, etc.), expected mkosi file layout.
- **Integration role**: Critical convergence point preparing image state for many systemd tests (auth, journald, verity, userdb, cryptsetup/PKCS#11).
- **Risks**: High coupling to distro packaging/features; implicit assumptions about file presence and command outputs; security-sensitive handling of PIN/env and token material (test-only but still sensitive).
- **Study notes**: This script likely explains many cross-distro test accommodations; trace each mutation to corresponding systemd test case names in comments (`TEST-73-LOCALE`, etc.).

### `sources/base-system/systemd/mkosi/mkosi.sync`
- **Purpose**: Synchronizes packaging subtree checkout (`pkg/$PKG_SUBDIR`) to target upstream commit/branch unless disabled.
- **Important symbols/config**:
  - Early exits on `NO_SYNC`/`NO_BUILD` or missing `PKG_SUBDIR`.
  - Dirty-worktree safety checks and detached/custom-branch protection.
  - Remote/branch repair logic; optional sparse clone when `GIT_SUBDIR` set.
  - Ensures target commit exists locally; final detached checkout of `GIT_COMMIT`.
- **Dependencies**: `bash`, `git`, env vars (`PKG_SUBDIR`, `GIT_COMMIT`, `GIT_URL`, `GIT_BRANCH`, optional `GIT_SUBDIR`).
- **Integration role**: Keeps distro packaging sources aligned with chosen systemd commit in reproducible mkosi builds.
- **Risks**: Network/remote assumptions; branch/remote heuristics may skip updates in edge repo states; detached HEAD workflow can confuse manual edits.
- **Study notes**: Review corresponding mkosi prepare/env scripts that set these git variables; confirm behavior for downstreams intentionally lacking packaging repo.

### `sources/base-system/systemd/mkosi/template.cfg`
- **Purpose**: Minimal certtool template used to generate short-lived self-signed certs for PKCS#11 test keys.
- **Important symbols/config**: `dn = "cn = systemd"`, `expiration_days = 30`, key usage flags (`signing_key`, `encryption_key`, `tls_www_client`, `email_protection_key`).
- **Dependencies**: Consumed by `certtool --template mkosi/template.cfg` in postinstall script.
- **Integration role**: Defines certificate properties for imported token certificates used in cryptsetup/systemd PKCS#11 test scenarios.
- **Risks**: Broad usage flags may be more permissive than necessary; short expiry could affect long-lived cached test artifacts.
- **Study notes**: Validate whether only presence/parsability matters for tests, or specific EKU/KU bits are asserted.

