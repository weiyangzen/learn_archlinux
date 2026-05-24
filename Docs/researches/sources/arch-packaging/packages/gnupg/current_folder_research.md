# Folder Research: sources/arch-packaging/packages/gnupg

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 51
- Recursive files: 57
- Direct child folders: 2

## Direct Child Folders

- `sources/arch-packaging/packages/gnupg/LICENSES`
- `sources/arch-packaging/packages/gnupg/keys`

## Direct File Signals

### `sources/arch-packaging/packages/gnupg/.SRCINFO`

- Status: `OK`
- Machine-readable package metadata generated from `PKGBUILD` for Arch tooling (`makepkg`, repo automation, dependency resolution).
- - `pkgbase=gnupg`, `pkgver=2.4.9`, `pkgrel=1`.

### `sources/arch-packaging/packages/gnupg/.git`

- Status: `OK`
- Gitlink pointer declaring this package directory as a git submodule working tree.
- - `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/gnupg`

### `sources/arch-packaging/packages/gnupg/.nvchecker.toml`

- Status: `OK`
- Version-tracking configuration for automated update detection from upstream gnupg git tags.
- - Uses `source = "git"` against `https://dev.gnupg.org/source/gnupg.git`.

### `sources/arch-packaging/packages/gnupg/0001-gpg-accept-subkeys-with-a-good-revocation-but-no-sel.patch`

- Status: `OK`
- Fix import logic so a valid subkey revocation can be accepted even when subkey binding self-signature is absent.
- - Touches `g10/import.c:chk_self_sigs`.

### `sources/arch-packaging/packages/gnupg/0002-gpg-allow-import-of-previously-known-keys-even-witho.patch`

- Status: `OK`
- Allow importing UID-less certificates when they match an already-known primary key; skip only truly new UID-less keys.
- - Major edits in `g10/import.c:import_one_real`.

### `sources/arch-packaging/packages/gnupg/0003-tests-add-test-cases-for-import-without-uid.patch`

- Status: `OK`
- Add regression tests and fixtures for importing incomplete certificates without user IDs.
- - Adds `tests/openpgp/import-incomplete.scm` to `XTESTS`.

### `sources/arch-packaging/packages/gnupg/0004-gpg-drop-import-clean-from-default-keyserver-import-.patch`

- Status: `OK`
- Stop keyserver imports from implicitly performing `import-clean`, preserving additive key retrieval semantics.
- - Removes `IMPORT_CLEAN` from `opt.keyserver_options.import_options` defaults in `g10/gpg.c`.

### `sources/arch-packaging/packages/gnupg/0005-avoid-systemd-deprecation-warning.patch`

- Status: `OK`
- Suppress upstream warning message that marks `--supervised` as deprecated for `gpg-agent` and `dirmngr`.
- - Removes `log_info("WARNING: \"--supervised\" is a deprecated option")` blocks in:

### `sources/arch-packaging/packages/gnupg/0006-Add-systemd-support-for-keyboxd.patch`

- Status: `OK`
- Add native supervised mode support to `keyboxd` so it can run under socket-activated systemd, analogous to other gnupg daemons.
- - New CLI option `--supervised` (`oSupervised`) in `kbx/keyboxd.c`.

### `sources/arch-packaging/packages/gnupg/0007-Ship-sample-systemd-unit-files.patch`

- Status: `OK`
- Restore and ship sample user-level systemd service/socket units for `dirmngr` and `gpg-agent` plus socket variants.
- - Adds `doc/examples/systemd-user/*` files and includes them in `doc/Makefile.am` install examples list.

### `sources/arch-packaging/packages/gnupg/0008-gpg-default-El-Gamal-to-3072-bit-keys.patch`

- Status: `OK`
- Increase fallback ElGamal key size default from 2048 to 3072 bits when invalid size requested.
- - One-line change in `g10/keygen.c:gen_elg` (`nbits = 3072`).

### `sources/arch-packaging/packages/gnupg/0009-gpg-Always-support-and-default-to-using-SHA-512.patch`

- Status: `OK`
- Make SHA-512 mandatory/always-supported and switch default digest selection toward SHA-512 (except older compatibility modes).
- - `configure.ac`: removes ability to disable SHA-512.

### `sources/arch-packaging/packages/gnupg/0010-gpg-Prefer-SHA-512-and-SHA-384-in-personal-digest-pr.patch`

- Status: `OK`
- Reorder advertised personal digest preferences to prefer SHA-512 then SHA-384 over SHA-256.
- - `g10/keygen.c:keygen_set_std_prefs` modifies personal hash preference emission order (`H10`, `H9`, `H8`).

### `sources/arch-packaging/packages/gnupg/0011-Avoid-simple-memory-dumps-via-ptrace.patch`

- Status: `OK`
- Reduce easy memory-dump attacks by disabling process dumpability/ptrace attach on Linux for sensitive daemons.
- - Adds `prctl(PR_SET_DUMPABLE, 0)` guarded by `HAVE_PRCTL && PR_SET_DUMPABLE` in:

### `sources/arch-packaging/packages/gnupg/0012-Disallow-compressed-signatures-and-certificates.patch`

- Status: `OK`
- Harden packet parser and signature processing by rejecting compressed/partial/indeterminate packets in detached-signature and keyring contexts.
- - Adds `sigs_only` flag to `parse_packet_ctx_s` (`g10/packet.h`).

### `sources/arch-packaging/packages/gnupg/0013-ssh-agent-emulation-under-systemd-inject-SSH_AUTH_SO.patch`

- Status: `OK`
- Extend sample `gpg-agent-ssh.socket` unit to set/unset `SSH_AUTH_SOCK` in systemd user environment based on ssh-agent support status.
- - Adds `ExecStartPost` to set environment variable via `systemctl --user set-environment` if `enable-ssh-support` is active.

### `sources/arch-packaging/packages/gnupg/0014-gpg-Sync-compliance-mode-cleanup-with-master.patch`

- Status: `OK`
- Refactor compliance-mode option handling so each mode cleanly resets/reapplies policy knobs, matching upstream master behavior.
- - Large rewrite of `g10/gpg.c:set_compliance_option`:

### `sources/arch-packaging/packages/gnupg/0015-gpg-emit-RSA-pubkey-algorithm-when-in-compatibility-.patch`

- Status: `OK`
- Ensure legacy compatibility modes generate interoperable key algorithms (defaults to RSA3072) and expose compliance labels for reporting/errors.
- - Adds `gnupg_compliance_label()` in `common/compliance.{c,h}`.

### `sources/arch-packaging/packages/gnupg/0016-gpg-Reintroduce-openpgp-as-distinct-from-rfc4880.patch`

- Status: `OK`
- Separate `--openpgp` compliance mode from `--rfc4880`, introducing distinct modern OpenPGP vs legacy RFC4880 behavior labels/state.
- - Adds enum `CO_OPENPGP` in `common/compliance.h` and associated caches/string mappings.

### `sources/arch-packaging/packages/gnupg/0017-gpg-Emit-LibrePGP-material-only-in-compliance-gnupg.patch`

- Status: `OK`
- Restrict LibrePGP-specific output (OCB/AEAD features, v5 signaling, v5/448 key creation) to `--compliance=gnupg` mode.
- - `g10/encrypt.c:use_aead` returns no OCB unless `CO_GNUPG` (or force path).

### `sources/arch-packaging/packages/gnupg/0018-gpg-gpgconf-list-report-actual-compliance-mode.patch`

- Status: `OK`
- Make `--gpgconf-list` report real active compliance mode instead of hardcoded `gnupg`.
- - `g10/gpg.c:gpgconf_list` now prints `gnupg_compliance_label(opt.compliance)`.

### `sources/arch-packaging/packages/gnupg/0019-gpg-Default-to-compliance-openpgp.patch`

- Status: `OK`
- Change default compliance mode from `gnupg` to `openpgp` to avoid emitting LibrePGP material unless explicitly requested.
- - `g10/gpg.c:main` now calls `set_compliance_option(oOpenPGP)`.

### `sources/arch-packaging/packages/gnupg/0020-gpg-Fix-newlines-in-Cleartext-Signature-Framework-CS.patch`

- Status: `OK`
- Correct Cleartext Signature Framework newline handling so signed material and verified output align with RFC expectations.
- - `g10/armor.c`: trims final pre-signature newline/trailing whitespace from synthetic literal packet.

### `sources/arch-packaging/packages/gnupg/0021-Add-keyboxd-systemd-support.patch`

- Status: `OK`
- Add sample systemd user unit/socket files for `keyboxd` into documentation/examples build set.
- - `doc/Makefile.am` now ships:

### `sources/arch-packaging/packages/gnupg/0022-Support-large-RSA-keygen-in-non-batch-mode.patch`

- Status: `OK`
- Permit large RSA (up to 8192) key generation outside `--batch` when `--enable-large-rsa` is set.
- - `g10/keygen.c:get_keysize_range` sets max RSA size to 8192 when `opt.flags.large_rsa == 1`.

### `sources/arch-packaging/packages/gnupg/0023-gpg-Verify-Text-mode-Signatures-over-binary-Literal-.patch`

- Status: `OK`
- Fix verification of text-mode signatures over binary literal data by normalizing line endings to CRLF during digesting when signature class is text.
- - `g10/filter.h`: adds `textmode` and `seen_cr` to `md_filter_context_t`.

### `sources/arch-packaging/packages/gnupg/0024-gpg-Do-not-use-a-default-when-asking-for-another-out.patch`

- Status: `OK`
- Avoid suggesting embedded (unsigned) filename as default output prompt value unless explicitly enabled via compatibility flag.
- - Adds `COMPAT_SUGGEST_EMBEDDED_NAME` in `g10/options.h`.

### `sources/arch-packaging/packages/gnupg/LICENSE`

- Status: `OK`
- Repository-level license for Arch packaging glue in this directory (0BSD-style permission grant).
- - Copyright holder: Arch Linux Contributors.

### `sources/arch-packaging/packages/gnupg/PKGBUILD`

- Status: `OK`
- Primary Arch build recipe for gnupg: source acquisition, patch application, configure/build/test/package/install layout.
- - VCS source: signed git tag `gnupg-2.4.9`.

### `sources/arch-packaging/packages/gnupg/REUSE.toml`

- Status: `OK`
- SPDX/REUSE attribution map declaring copyright and license metadata per file classes.
- - Packaging/admin files (`PKGBUILD`, `.SRCINFO`, units, sockets, install hooks, etc.) mapped to `0BSD` + `Arch Linux contributors`.

### `sources/arch-packaging/packages/gnupg/dirmngr.service`

- Status: `OK`
- Systemd user service unit for supervised `dirmngr` startup.
- - `ExecStart=/usr/bin/dirmngr --supervised`

### `sources/arch-packaging/packages/gnupg/dirmngr.socket`

- Status: `OK`
- Default user socket activation point for `dirmngr`.
- - `ListenStream=%t/gnupg/S.dirmngr`

### `sources/arch-packaging/packages/gnupg/dirmngr@.service`

- Status: `OK`
- Templated service for supervised `dirmngr` bound to custom homedir instance.
- - Uses `%f` homedir parameter:

### `sources/arch-packaging/packages/gnupg/dirmngr@.socket`

- Status: `OK`
- Templated socket for `dirmngr` per explicit homedir path.
- - Preconditions: `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`.

### `sources/arch-packaging/packages/gnupg/gnupg-2.4-avoid_beta_warning.patch`

- Status: `OK`
- Stop autoreconf-built trees from self-identifying as development/beta builds when not in git metadata context.
- - Patches `autogen.sh`:

### `sources/arch-packaging/packages/gnupg/gnupg.install`

- Status: `OK`
- Pacman install/upgrade hook script for one-time daemon bootstrap and migration cleanup.
- - `post_install()`: runs `dirmngr` once to create `/root/.gnupg` (historic bug workaround).

### `sources/arch-packaging/packages/gnupg/gpg-agent-browser.socket`

- Status: `OK`
- Socket exposing browser-access gpg-agent channel in default user instance.
- - `ListenStream=%t/gnupg/S.gpg-agent.browser`

### `sources/arch-packaging/packages/gnupg/gpg-agent-browser@.socket`

- Status: `OK`
- Templated browser-access socket for homedir-specific gpg-agent instances.
- - Path checks on `%f`.

### `sources/arch-packaging/packages/gnupg/gpg-agent-extra.socket`

- Status: `OK`
- Default restricted-function gpg-agent socket endpoint.
- - `ListenStream=%t/gnupg/S.gpg-agent.extra`

### `sources/arch-packaging/packages/gnupg/gpg-agent-extra@.socket`

- Status: `OK`
- Templated restricted gpg-agent socket for per-homedir instances.
- - Validates `%f` path exists and writable.

### `sources/arch-packaging/packages/gnupg/gpg-agent-ssh.socket`

- Status: `OK`
- Default SSH-agent emulation socket endpoint for gpg-agent.
- - `ListenStream=%t/gnupg/S.gpg-agent.ssh`

### `sources/arch-packaging/packages/gnupg/gpg-agent-ssh@.socket`

- Status: `OK`
- Templated SSH emulation socket for homedir-specific gpg-agent instances.
- - `%f` existence/writeability guards.

### `sources/arch-packaging/packages/gnupg/gpg-agent.service`

- Status: `OK`
- Core systemd user service unit for supervised `gpg-agent`.
- - `ExecStart=/usr/bin/gpg-agent --supervised`

### `sources/arch-packaging/packages/gnupg/gpg-agent.socket`

- Status: `OK`
- Primary gpg-agent socket activation endpoint.
- - `ListenStream=%t/gnupg/S.gpg-agent`

### `sources/arch-packaging/packages/gnupg/gpg-agent@.service`

- Status: `OK`
- Templated supervised gpg-agent service for custom homedir instance.
- - `ExecStart=/usr/bin/gpg-agent --homedir %f --supervised`

### `sources/arch-packaging/packages/gnupg/gpg-agent@.socket`

- Status: `OK`
- Templated base socket for homedir-specific gpg-agent instances.
- - `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`

### `sources/arch-packaging/packages/gnupg/keyboxd.8`

- Status: `OK`
- Manual page for `keyboxd`, the GnuPG public-key management daemon (SQLite-backed key database service).
- - Operation modes: `--server`, `--daemon`, `--supervised`.

### `sources/arch-packaging/packages/gnupg/keyboxd.service`

- Status: `OK`
- Systemd user service unit for supervised keyboxd public-key database daemon.
- - `ExecStart=/usr/lib/gnupg/keyboxd --supervised`

### `sources/arch-packaging/packages/gnupg/keyboxd.socket`

- Status: `OK`
- Default keyboxd socket activation unit.
- - `ListenStream=%t/gnupg/S.keyboxd`

### `sources/arch-packaging/packages/gnupg/keyboxd@.service`

- Status: `OK`
- Templated supervised keyboxd service bound to explicit gnupg homedir.
- - `ExecStart=/usr/lib/gnupg/keyboxd --homedir %f --supervised`

### `sources/arch-packaging/packages/gnupg/keyboxd@.socket`

- Status: `OK`
- Templated keyboxd socket for per-homedir instance activation.
- - Guards: `ConditionPathExists=%f`, `ConditionPathIsReadWrite=%f`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
