# Research: sources/security/gnupg/g10/zlib-riscos.h

Source group: `group-026467-b04127d220d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g10/tofu.c`
- **Purpose:** Implements GnuPG’s TOFU trust model with persistent state in `tofu.db` (SQLite), including binding policies, conflict handling, signature/encryption history, and user prompting.
- **Important symbols/config:** `struct tofu_dbs_s`; `TOFU_POLICY_*`; `BASIC_TRUST_THRESHOLD`/`FULL_TRUST_THRESHOLD`; transaction helpers (`begin_transaction`, `end_transaction`, `rollback_transaction`); policy engine (`get_policy`, `get_trust`); conflict workflow (`build_conflict_set`, `ask_about_binding`); stats/reporting (`show_statistics`, `write_stats_status`).
- **Dependencies:** SQLite + `gpgsql_*` wrappers; key/trust APIs (`trustdb.h`, `tdb_keyid_is_utk`, `tdb_utks`); keydb/keyblock traversal; tty/status/i18n subsystems.
- **Integration role:** Central runtime for TOFU decisions used by verification/encryption paths; feeds status lines (`STATUS_TOFU_*`) and updates trust decisions consumed by broader trust evaluation.
- **Risks:** Complex transaction nesting/batch lock yielding; conflict logic relies on keyblock availability and cross-signature detection; DB corruption handling is mostly fail-open/log-based; user interaction path must not run inside normal transaction.
- **Study notes:** Follow flow `get_trust -> get_policy -> build_conflict_set -> ask_about_binding`; study schema evolution in `initdb`; inspect how `effective_policy` cache invalidates on key/UTK change.

### `sources/security/gnupg/g10/tofu.h`
- **Purpose:** Public interface and policy enum for TOFU subsystem.
- **Important symbols/config:** `enum tofu_policy` including `_tofu_GET_POLICY_ERROR`; API entry points `tofu_register_signature`, `tofu_register_encryption`, `tofu_get_validity`, `tofu_set_policy`, `tofu_get_policy`, batch controls, DB close hook, key-change notifier.
- **Dependencies:** `ctrl_t`, packet/key types, `gpg_error_t`, trust constants from trustdb domain.
- **Integration role:** Contract used by trustdb/trust logic and command operations.
- **Risks:** Error sentinel in enum (`_tofu_GET_POLICY_ERROR`) can be mishandled if callers treat enum as only persistent policy values.
- **Study notes:** Compare comments here with actual behavior in `tofu.c` (especially when prompting is deferred vs immediate).

### `sources/security/gnupg/g10/trust.c`
- **Purpose:** High-level trust facade: maps trust values to strings/letters, ownertrust helpers, and unified validity lookup.
- **Important symbols/config:** `trust_value_to_string`, `get_validity`, `update_ownertrust`, `get_ownertrust_with_min`, `register_trusted_key`.
- **Dependencies:** `trustdb.c` core (`tdb_*`), keydb lookup, global options (`opt.trust_model`), trust constants.
- **Integration role:** Main front door for callers needing trust/validity without handling trustdb/TOFU internals directly.
- **Risks:** Mixed trust-model behavior depends heavily on `opt.trust_model`; subkey/main-key handling in `get_validity` is subtle and easy to misuse.
- **Study notes:** Track how flags (`TRUST_FLAG_REVOKED`, etc.) are layered after core validity computation.

### `sources/security/gnupg/g10/trustdb.c`
- **Purpose:** Core trust database engine: maintains ownertrust/validity records, validates WoT paths, tracks ultimately trusted keys, and combines TOFU/PGP trust logic.
- **Important symbols/config:** global trustdb state (`trustdb_args`), UTK lists (`utk_list`), validation pipeline (`validate_keys`, `validate_key_list`, `validate_one_keyblock`), trust-record IO helpers, `tdb_get_validity_core`.
- **Dependencies:** low-level trustdb IO (`tdbio.*`), keydb/keyblocks, regex engine for trust signatures, TOFU module (`tofu.h`) when enabled.
- **Integration role:** Authoritative trust computation backend for all trust models (`classic`, `pgp`, `tofu`, `tofu+pgp`, etc.).
- **Risks:** Large mutable global state; complex multi-step recomputation; regex trust-signature semantics can be surprising; performance sensitivity (`keydb_rebuild_caches`, full scans).
- **Study notes:** Read `validate_keys` step comments as canonical algorithm; then map to calls that persist validity and schedule rechecks.

### `sources/security/gnupg/g10/trustdb.h`
- **Purpose:** Shared trust constants and trustdb/trust API declarations.
- **Important symbols/config:** trust ordering (`TRUST_UNKNOWN`..`TRUST_ULTIMATE`), flags (`TRUST_FLAG_*`), `_tofu_GET_TRUST_ERROR`, `tdb_get_validity_core` signature with `sig` + `may_ask`.
- **Dependencies:** common GnuPG core types (`ctrl_t`, packet types, `gpg_error_t`).
- **Integration role:** Defines contract boundaries across `trust.c`, `trustdb.c`, TOFU, and callers in verification/encryption paths.
- **Risks:** Trust values must remain sorted; multiple modules assume numeric ordering for comparisons.
- **Study notes:** Keep this header open when reading trust code to decode bitmask merges and precedence rules.

### `sources/security/gnupg/g10/verify.c`
- **Purpose:** Signature verification front-end for file-based and fd-based inputs; manages detached vs normal signature handling and status output.
- **Important symbols/config:** `verify_signatures`, `verify_files`, `gpg_verify`; helper checks `check_assert_signer_list`, `check_assert_pubkey_algo`.
- **Dependencies:** packet processing (`proc_signature_packets*`), IO buffers/armor/progress filters, status channel, option flags (`assert-signer`, `assert-pubkey-algo`).
- **Integration role:** Entry path that eventually triggers trust evaluation during signature processing (through packet processor and trust subsystem).
- **Risks:** Input-mode ambiguity (detached vs normal) and stdin edge cases; secure-file checks; assertion list file parsing errors can be subtle.
- **Study notes:** Focus on status emissions (`STATUS_FILE_*`, assertion statuses) if integrating external automation/parsers.

### `sources/security/gnupg/g10/zlib-riscos.h`
- **Purpose:** RISC OS compatibility shim mapping zlib APIs to SWI calls.
- **Important symbols/config:** SWI constants `ZLib_*`; macro wrappers emulating zlib functions (`compress`, `inflate`, `gz*`).
- **Dependencies:** RISC OS headers `<kernel.h>`, `<swis.h>`; runtime availability of module path `System:310.Modules.ZLib`.
- **Integration role:** Platform-specific substitution layer so zlib-like calls can work on RISC OS builds.
- **Risks:** Macro-based API can hide type/argument issues; several functions are `BUG()` stubs; naming inconsistency (`ZLib_GRWrite` vs expected `GZWrite`) looks suspicious and may indicate dead/fragile code.
- **Study notes:** Treat as legacy/portability code; verify actual RISC OS build usage before refactoring.

