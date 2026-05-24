# Research: sources/security/gnupg/g10/gpg-w32info.rc

Source group: `group-026456-5705bda88d0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/getkey.c`

### Purpose
Core high-level key lookup and keyblock normalization module for GnuPG’s OpenPGP engine. It sits above `keydb` search primitives and adds:
- search context management (`getkey_ctx_s`)
- key filtering/selection by usage, validity, expiry, revocation, and secret-key availability
- auto-key-locate/import fallback (WKD/LDAP/keyserver/etc.)
- self-signature merge logic that materializes effective key/UID/subkey metadata
- key/user-id caching helpers and display-string helpers

### Important symbols and configuration
- Context and flags:
  - `struct getkey_ctx_s`: lookup criteria + DB handle + search descriptors.
  - `LOOKUP_NOT_SELECTED`, `LOOKUP_ALL_SUBKEYS_EXPIRED`: diagnostic/status flags.
- Cache:
  - `cache_public_key`, `getkey_disable_caches`, `get_pubkey_fast`.
  - `MAX_PK_CACHE_ENTRIES`, `MAX_UID_CACHE_ENTRIES`.
- Key retrieval APIs:
  - `get_pubkey_bykid`, `get_pubkey_byfpr`, `get_pubkey_byname`, `get_best_pubkey_byname`, `get_seckey`, `get_seckey_default`, `get_seckey_default_or_card`, `getkey_next`, `getkey_end`.
- Core pipeline:
  - `lookup` (keydb search loop) -> `merge_selfsigs` -> `finish_lookup`.
- Selfsig/metadata merge:
  - `merge_selfsigs_main`, `merge_selfsigs_subkey`, `fixup_uidnode`, `parse_key_usage`.
- Auto-key-locate:
  - `parse_auto_key_locate`, `release_akl`, `akl_empty_or_only_local`.
  - AKL modes include local, LDAP, WKD, DANE, keyserver, NTDS, explicit URI.
- Key origin parsing:
  - `parse_key_origin`, `key_origin_string`.
- Option-sensitive behavior:
  - `opt.ignore_expiration`, `opt.ignore_valid_from`
  - `opt.flags.require_pqc_encryption`, `opt.flags.disable_pqc_encryption`
  - `opt.auto_key_locate`, `opt.def_secret_key`, verbosity/debug options.

### Dependencies
- Internal modules: `keydb`, packet parsing (`packet.h`), trustdb, agent IPC (`call-agent.h`), keyserver integration (`keyserver-internal.h`), caches (`objcache.h`), status/i18n, mailbox utilities.
- Cryptographic policy helpers: algo usage checks (`openpgp_pk_algo_usage`, `openpgp_pk_test_algo`), signature verification (`check_key_signature*`), trust computation (`get_validity`, `get_ownertrust`).

### Integration role
- Central resolver used by signing/encryption/verification paths to convert user inputs (keyid/fpr/mailbox/name/default-key) into a selected usable key/subkey plus optional keyblock/context iterator.
- Bridges local keyring lookup with external retrieval methods and normalizes imported/fetched key material before consumers use it.
- Emits status (`KEY_CONSIDERED`) and logging diagnostics used by higher-level command flows.

### Risks and edge cases
- Complexity is high; behavior depends on many flags/modes (`want_exact`, `want_secret`, usage masks, verification mode, AKL mode).
- Cache and iterator interactions are delicate; code explicitly disables caching in some loops to avoid repeated-hit/infinite-loop behavior.
- Windows-specific handle caching in `getkey_end` is noted as regression-prone (sharing/locking concerns).
- Security-critical ranking/retrieval paths rely on correct fingerprint pinning after external fetch; regressions here could enable wrong-key selection.
- Legacy comments/FIXMEs indicate semantic duplication (`getkey_byname` vs `get_pubkey_byname`) and known technical debt.

### Study notes
- Best way to read: start with `lookup` and `finish_lookup`, then trace call chains from `get_pubkey_byname` and `get_best_pubkey_byname`.
- Separate concerns mentally:
  1. raw keydb search,
  2. selfsig merge (state derivation),
  3. suitability filtering/selection,
  4. optional secret-key and external-fetch handling.
- Pay attention to usage-bit semantics (`PUBKEY_USAGE_*`) and verify-mode exceptions; many outcomes depend on these masks.

---

## `sources/security/gnupg/g10/gpg-w32info.rc`

### Purpose
Windows resource script for `gpg.exe` metadata and packaging resources.

### Important symbols and configuration
- Includes:
  - `afxres.h`
  - `../common/w32info-rc.h` (macro source for version/company/product strings)
- Resources defined:
  - Application icon: `../common/gnupg.ico`
  - `VERSIONINFO` block with file/product versions and string table (`FileDescription`, `InternalName`, `OriginalFilename`, etc.)
  - Embedded manifest: `"gpg.w32-manifest"`
- Debug/release switch:
  - `_DEBUG` controls `FILEFLAGS` (`VS_FF_DEBUG`).

### Dependencies
- Build-time Windows resource toolchain.
- Shared version macros from `w32info-rc.h`.
- Manifest and icon files in sibling/common paths.

### Integration role
- Supplies executable metadata shown in Windows file properties and ties in application manifest and icon during PE build.
- Keeps branding/version fields consistent with common GnuPG Windows metadata macros.

### Risks and edge cases
- Unicode punctuation in `FileDescription` (`\x2019`) requires correct RC/compiler encoding handling.
- Wrong macro values or stale shared header entries propagate incorrect binary metadata.
- Missing manifest/icon paths break resource linking in Windows builds.

### Study notes
- Small but release-critical file: verify it alongside `w32info-rc.h` and installer/versioning pipeline when auditing Windows packaging changes.


