# Research: sources/base-system/systemd/src/creds/io.systemd.credentials.policy

Source group: `group-008626-e22655ec2629`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/creds/creds.c`

**Purpose**
- Implements `systemd-creds` CLI and Varlink service for credential listing, viewing, encrypting, decrypting, host-key setup, and TPM2 capability compatibility command.
- Bridges local file-based credential handling with privileged operations via Polkit and Varlink.

**Important symbols / configuration**
- Global args control behavior: `arg_with_key`, TPM2 options, scope/user (`arg_uid`), `arg_timestamp`, `arg_not_after`, `arg_transcode`, JSON output, newline behavior, etc.
- Key enums/tables:
- `TranscodeMode` (`base64`, `unbase64`, `hex`, `unhex`).
- `CredKeyType` maps user-facing key mode strings to internal `sd_id128_t` credential key IDs.
- `CredentialScope` (`system`/`user`) for Varlink calls.
- Core flows:
- `verb_list`, `verb_cat`, `verb_encrypt`, `verb_decrypt`, `verb_setup`.
- `vl_method_encrypt` / `vl_method_decrypt` expose Varlink API (`io.systemd.Credentials.*`).
- Security gate:
- `timestamp_is_fresh()` (30s window) relaxes policy only for “own user scope + fresh timestamp”; otherwise Polkit is required.

**Dependencies**
- Internal systemd helpers: credential crypto/util (`creds-util.h`, `tpm2-*`), JSON/Varlink, option parsing, table/pager output, user resolution, file I/O.
- External/runtime: `libmount` (tmpfs `noswap` check), OpenSSL-related credential crypto support (via build deps), TPM2 stack, Polkit.
- Environment contracts: credentials directories via system-managed path or env vars.

**Integration role**
- User-facing binary `systemd-creds`.
- Service-side Varlink endpoint with interface `io.systemd.Credentials`, enabling IPC workflows and centralized authz checks.
- Uses policy action IDs `io.systemd.credentials.encrypt` / `decrypt` that must match Polkit policy file.

**Risks / edge cases**
- Security-sensitive defaults and overrides are complex (`allow-null`/`refuse-null`, scope auto-settlement, UID scoping key remap); regression risk if option semantics drift.
- Timestamp freshness logic is subtle; changing `TIMESTAMP_FRESH_MAX` affects auth boundary.
- `add_credentials_to_table()` security labeling depends on fs/mount introspection; failures degrade to assumptions (logs debug, then assumes weaker security).
- Potential maintenance hazard: some low-level pointer casts/errno handling are non-obvious and easy to misuse in refactors.

**Study notes**
- Trace end-to-end for two paths:
- CLI non-root encrypt/decrypt (IPC + polkit agent).
- Root local encrypt/decrypt (direct crypto path).
- Validate how `CREDENTIAL_ANY_SCOPE` is introduced in Varlink decrypt retry path after Polkit.
- Compare key-type aliases (`host+tpm2` / ordering variants) and scoped key remapping in `parse_argv()`.

---

### `sources/base-system/systemd/src/creds/io.systemd.credentials.policy`

**Purpose**
- Defines Polkit authorization actions for credential encryption/signing and decryption of **system** credentials.

**Important symbols / configuration**
- Actions:
- `io.systemd.credentials.encrypt`
- `io.systemd.credentials.decrypt`
- Defaults for any/inactive/active are all `auth_admin_keep` (admin auth required, cached).

**Dependencies**
- Polkit daemon/policy loading.
- Must stay consistent with action IDs used in `creds.c` (`varlink_verify_polkit_async` calls).

**Integration role**
- Enforces privilege boundary for sensitive Varlink/IPC operations beyond self-scope/fresh-timestamp relaxed cases.

**Risks**
- ID mismatch between code and policy breaks auth flow.
- Policy strictness changes directly alter who can perform system credential operations.

**Study notes**
- Check packaging/install path correctness so policy is discoverable at runtime.
- Review whether `auth_admin_keep` matches target threat model for multi-user systems.

---

### `sources/base-system/systemd/src/creds/meson.build`

**Purpose**
- Build and install definition for `systemd-creds` and related credential-store/policy artifacts.

**Important symbols / configuration**
- Hard gate: `if conf.get('HAVE_LIBMOUNT') != 1 subdir_done()` (component skipped without libmount).
- Registers executable:
- Name: `systemd-creds`
- Source: `creds.c`
- Extra deps: `libmount_cflags`, `libopenssl_cflags`
- Installs directories:
- `credstoredir` always.
- `/etc/credstore` and `/etc/credstore.encrypted` with mode `0700` when `install_sysconfdir` is enabled.
- Installs Polkit policy: `io.systemd.credentials.policy` to `polkitpolicydir`.

**Dependencies**
- Build-time feature flags (`HAVE_LIBMOUNT`), OpenSSL and libmount headers/config.
- Runtime integration with tmpfiles/credential store conventions (comment references sync requirement).

**Integration role**
- Controls whether creds tooling is built at all and ensures required policy + directory layout is present in install image.

**Risks**
- Feature gating can silently omit `systemd-creds` in minimal builds lacking libmount.
- Permission mode divergence vs tmpfiles config can create security or operability issues.

**Study notes**
- Verify distro build config sets `HAVE_LIBMOUNT=1` if `systemd-creds` is expected.
- Keep directory-mode expectations aligned with `tmpfiles.d/credstore.conf` as comment indicates.

