# Folder Research: sources/arch-packaging/packages/pambase

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 13
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/packages/pambase/LICENSES`

## Direct File Signals

### `sources/arch-packaging/packages/pambase/.SRCINFO`

- Status: `OK`
- - Purpose: Machine-generated package metadata for `pambase`, consumed by Arch tooling and the AUR/package index pipeline.
- - Important symbols/config: `pkgver=20250719`, `pkgrel=1`, `arch=any`, package backups under `/etc/pam.d/*`, six source config files, and both `sha512sums` + `b2sums` integrity arrays.

### `sources/arch-packaging/packages/pambase/.git`

- Status: `OK`
- - Purpose: Git metadata pointer file linking this directory to the actual repository metadata location.
- - Important symbols/config: `gitdir: ../../../../.git/modules/sources/arch-packaging/packages/pambase`.

### `sources/arch-packaging/packages/pambase/.nvchecker.toml`

- Status: `OK`
- - Purpose: Version-check configuration for release monitoring automation.
- - Important symbols/config: `[pambase]` with `source = "manual"`.

### `sources/arch-packaging/packages/pambase/LICENSE`

- Status: `OK`
- - Purpose: Repository-side license grant text for this packaging content.
- - Important symbols/config: Permissive no-warranty grant matching `0BSD` semantics (copy/modify/distribute allowed without fee).

### `sources/arch-packaging/packages/pambase/PKGBUILD`

- Status: `OK`
- - Purpose: Build recipe for Arch package `pambase` that installs baseline PAM policy files.
- - Important symbols/config: `pkgver=20250719`, `pkgrel=1`, `arch=(any)`, backup list for six `/etc/pam.d/*` files, source list matching local files, full `sha512sums` and `b2sums`, and `package()` installing files to...

### `sources/arch-packaging/packages/pambase/REUSE.toml`

- Status: `OK`
- - Purpose: REUSE compliance metadata assigning SPDX headers/licenses across packaging files.
- - Important symbols/config: `version = 1`; one `[[annotations]]` block covering patterns including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, PAM config files, and other packaging artifact globs; assigns `SPDX-FileCop...

### `sources/arch-packaging/packages/pambase/other`

- Status: `OK`
- - Purpose: Fallback PAM policy for services lacking explicit service-specific PAM configuration.
- - Important symbols/config: For `auth`, `account`, `password`, `session`: `required pam_deny.so` plus `required pam_warn.so`.

### `sources/arch-packaging/packages/pambase/system-auth`

- Status: `OK`
- - Purpose: Core shared PAM authentication/account/password/session policy included by other login/service stacks.
- - Important symbols/config: `pam_faillock` preauth/authfail/authsucc sequence; optional `pam_systemd_home` checks (prefixed with `-` for fail-open when module unavailable); `pam_unix` for auth/account/password/session...

### `sources/arch-packaging/packages/pambase/system-local-login`

- Status: `OK`
- - Purpose: Local login PAM entrypoint delegating all stages to `system-login`.
- - Important symbols/config: Four `include system-login` lines for `auth`, `account`, `password`, `session`.

### `sources/arch-packaging/packages/pambase/system-login`

- Status: `OK`
- - Purpose: Main interactive login PAM stack, combining prechecks, shared auth policy, and session setup modules.
- - Important symbols/config: `pam_shells` and `pam_nologin` auth gates; `pam_access` account ACL enforcement; `include system-auth` in auth/account/password/session; session modules `pam_loginuid`, `pam_keyinit force r...

### `sources/arch-packaging/packages/pambase/system-remote-login`

- Status: `OK`
- - Purpose: Remote login PAM entrypoint delegating all control groups to `system-login`.
- - Important symbols/config: `auth/account/password/session` each set to `include system-login`.

### `sources/arch-packaging/packages/pambase/system-services`

- Status: `OK`
- - Purpose: PAM policy baseline for non-login service contexts.
- - Important symbols/config: `auth sufficient pam_permit.so`; `account include system-auth`; session chain includes `pam_loginuid` (optional), `pam_limits` (required), `pam_unix` (required), `pam_permit` (optional), an...


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
