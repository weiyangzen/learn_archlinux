# Research: sources/security/gnupg/sm/passphrase.c

Source group: `group-026485-ad5d89e9240f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/sm/keydb.c`
- **Purpose**: Central X.509 key database dispatcher for `gpgsm`, with two backends:
  - local keybox files (`keybox_*` APIs),
  - keybox daemon (`keyboxd`) via Assuan/KBX client.
- **Important symbols/config**:
  - `struct keydb_handle` (per-operation state; backend mode, found/current cursor, lock state, ephemeral state).
  - `struct keydb_local_s` (reusable per-`ctrl_t` keyboxd sessions, search buffers, active flag).
  - Global resource registry: `all_resources`, `used_resources`, `any_registered`, `active_handles`.
  - `opt.use_keyboxd`, `opt.autostart`, `opt.dry_run`, `opt.no_homedir_creation`, `opt.verbose`, `opt.quiet`.
- **Dependencies**:
  - Local DB: `../kbx/keybox.h` (`keybox_search`, `keybox_get_cert`, lock/flag/update primitives).
  - Daemon DB: Assuan + `kbx-client-util` (`start_new_keyboxd`, `kbx_client_data_*`, `assuan_transact`).
  - X.509 handling: KSBA cert objects and image parsing.
- **Integration role**:
  - Core CRUD/search interface used by listing, validation flows, import/store, flag updates.
  - Bridges legacy local keybox behavior to keyboxd command protocol (`SEARCH`, `NEXT`, `STORE`, `DELETE`, `PUTKEYFLAG`).
- **Risks/observations**:
  - Mixed backend complexity; behavior differs in edge cases (e.g., some keyboxd flag paths still marked `FIXME`).
  - Locking comment explicitly warns of potential deadlock if multiple resources are added in different orders.
  - `keyboxd` search path appears to use `desc->mode` inside loops that iterate `desc[i]`, which can mis-handle heterogeneous descriptor arrays.
  - Header/API consistency should be checked (`keydb_insert_cert` declared in header but not visible in this snippet).
- **Study notes**:
  - Trace lifecycle: `keydb_new` → search/reset/get/delete/set-flags → `keydb_release`.
  - Compare local vs keyboxd semantics for ephemeral keys and “found” state push/pop.
  - Review error mapping (`EOF`/`NOTHING_FOUND` → `NOT_FOUND`) for caller expectations.

## FILE: `sources/security/gnupg/sm/keydb.h`
- **Purpose**: Public keydb interface for `sm/` modules.
- **Important symbols/config**:
  - Opaque handle `KEYDB_HANDLE`.
  - `VALIDITY_REVOKED` bit for `KEYBOX_FLAG_VALIDITY`.
  - API for resource registration, search, cert CRUD, flag mutation, cache operations.
- **Dependencies**:
  - `ksba.h`, `../common/userids.h`, `ctrl_t`/`gpg_error_t` types from surrounding `gpgsm` headers.
- **Integration role**:
  - Contract layer between callers (`keylist.c`, import/update flows) and `keydb.c`.
- **Risks/observations**:
  - Prototype surface is broad and backend-agnostic, so subtle behavior differences are hidden from callers.
  - Validate header/implementation parity during maintenance.
- **Study notes**:
  - Use this as call map when tracking key search/update flows across `sm/`.

## FILE: `sources/security/gnupg/sm/keylist.c`
- **Purpose**: Implements certificate listing/output modes (human-readable, raw, colon format, chained certs, external lookup).
- **Important symbols/config**:
  - Large static `oidtranstbl` for OID name translation and flags (`OID_FLAG_SKIP/UTF8/HEX/KP`).
  - Output functions: `list_cert_colon`, `list_cert_std`, `list_cert_raw`, `list_cert_chain`.
  - Entry points: `gpgsm_list_keys`, `gpgsm_show_certs`.
  - Mode controls via `ctrl_t` and `opt.*` (`with_colons`, `with_chain`, validation, keygrip/screening/md5).
- **Dependencies**:
  - `keydb` for iteration and per-record flags.
  - KSBA for cert field extraction; libgcrypt for algorithm IDs/fingerprints.
  - Agent/dirmngr interactions for secret-key presence and external key lookup.
  - Compliance/screening helpers (`compliance.h`, `pkscreening.h`).
- **Integration role**:
  - Main rendering path for `gpgsm --list-keys` variants and certificate inspection UX.
  - Also stores externally fetched certs as ephemeral (`keydb_store_cert(..., ephemeral=1)`).
- **Risks/observations**:
  - Output stability is sensitive: colon fields are protocol-like and consumed by tooling.
  - Duplicate suppression is only sequential (`lastcert`), so non-adjacent duplicates can still appear.
  - Very large OID mapping table is maintenance-heavy and can lag ecosystem changes.
- **Study notes**:
  - For automation compatibility, start with colon output format and field semantics.
  - Raw mode is best for debugging parser/extension edge cases.

## FILE: `sources/security/gnupg/sm/minip12.c`
- **Purpose**: Minimal PKCS#12 parser/builder for importing/exporting private keys and cert bags.
- **Important symbols/config**:
  - OID constants for bag/content/encryption/KDF/hash algorithms.
  - Parser context `p12_parse_ctx_s` (cert callback, password, badpass flag, curve, key material).
  - Core parse functions: `parse_bag_encrypted_data`, `parse_shrouded_key_bag`, `parse_bag_data`, `p12_parse`.
  - Build functions: `p12_build`, `p12_raw_build`, plus DER construction helpers.
  - `opt_verbose` and env `GPGSM_DUMP_P12_DATA` control diagnostics/dumps.
- **Dependencies**:
  - libgcrypt (cipher, KDF, HMAC, MPI, secure memory).
  - KSBA (OID conversion), local TLV parser/builder, iconv wrappers for passphrase charset fallback.
- **Integration role**:
  - Import path: decodes PKCS#12, returns MPI key params, emits certs via callback.
  - Export path: creates encrypted PKCS#12 structures from key params/cert blobs.
- **Risks/observations**:
  - Legacy crypto still used for compatibility (RC2-40/3DES, SHA-1 MAC/KDF templates, fixed iter=2048 in builder).
  - Parser only supports subset of PKCS#12 structures; unknown bags are skipped or rejected.
  - Complex custom TLV/DER logic is error-prone; many bailout paths and manual context stack handling.
  - Password decoding fallback across many charsets improves interoperability but complicates failure analysis.
- **Study notes**:
  - Follow parser-level transitions (`tlv_parser_level`, pending/skip behavior) to understand control flow.
  - Distinguish RSA vs ECC key handling and curve/OID conversion path (`openpgp_curve_to_oid`).

## FILE: `sources/security/gnupg/sm/minip12.h`
- **Purpose**: Public API for minimal PKCS#12 parsing/building.
- **Important symbols/config**:
  - `p12_parse`, `p12_parse_free_kparms`, `p12_build`, `p12_raw_build`, `p12_set_verbosity`.
- **Dependencies**:
  - `gcrypt.h` (MPI types).
- **Integration role**:
  - Narrow interface consumed by higher-level import/export code in `sm/`.
- **Risks/observations**:
  - API exposes raw MPI arrays and manual free requirements; callers must follow ownership rules carefully.
- **Study notes**:
  - Confirm caller conventions for `r_badpass`, `r_curve`, and cert callback lifecycle.

## FILE: `sources/security/gnupg/sm/misc.c`
- **Purpose**: Crypto/encoding utility helpers used across `gpgsm`.
- **Important symbols/config**:
  - `transform_sigval` converts libgcrypt-style signatures/public-key sexps into X.509-compatible `sig-val` with combined OID semantics.
  - `gpgsm_ksba_cms_get_sig_val`, `gpgsm_get_hash_algo_from_sigval`.
  - `gpgsm_map_cipher_name_to_oid` maps friendly cipher names to OIDs.
  - `gpgsm_print_further_info` gated by `opt.verbose`.
- **Dependencies**:
  - KSBA CMS APIs, libgcrypt sexp/hash mapping, local S-expression parser utilities.
- **Integration role**:
  - Critical glue between CMS/X.509 expectations and libgcrypt internal structures.
- **Risks/observations**:
  - Algorithm mapping is explicit and finite; unsupported combos fail hard.
  - Manual S-expression traversal is strict and sensitive to unexpected forms.
- **Study notes**:
  - Verify EdDSA/ECDSA/RSA branch behavior when adding new algorithms or hash policies.

## FILE: `sources/security/gnupg/sm/passphrase.c`
- **Purpose**: Static passphrase ingestion from file descriptor for batch/loopback operation.
- **Important symbols/config**:
  - Static global `fd_passwd`.
  - `have_static_passphrase`, `get_static_passphrase`, `read_passphrase_from_fd`.
  - Gate: `opt.batch || opt.pinentry_mode == PINENTRY_MODE_LOOPBACK`.
- **Dependencies**:
  - `ttyio` for minor terminal cleanup output, `shareddefs` for pinentry mode constants.
- **Integration role**:
  - Supplies passphrase material to operations that bypass interactive pinentry.
- **Risks/observations**:
  - Global mutable passphrase state (single slot) is process-wide.
  - Byte-wise read loop and dynamic reallocation are simple but low-level; careful with call ordering.
- **Study notes**:
  - Confirm all callers enforce loopback/batch semantics before using static passphrase.

## FILE: `sources/security/gnupg/sm/passphrase.h`
- **Purpose**: Header for passphrase FD/static-passphrase helpers.
- **Important symbols/config**:
  - Prototypes for the three passphrase functions.
- **Dependencies**:
  - None beyond shared global types included by callers.
- **Integration role**:
  - Small interface boundary for batch passphrase handling in `sm/`.
- **Risks/observations**:
  - Minimal API hides global-state behavior; call sequencing matters.
- **Study notes**:
  - Pair with `passphrase.c` when auditing secret lifetime/zeroization behavior.

## FILE: `sources/security/gnupg/sm/qualified.c`
- **Purpose**: Handles “qualified signature” policy checks and user consent prompts.
- **Important symbols/config**:
  - Lazy-loaded global trust file state: `listname`, `listfp`.
  - `read_list` parses `qualified.txt` entries (`SHA-1 fingerprint + country code`).
  - `gpgsm_is_in_qualified_list`, `gpgsm_qualified_consent`, `gpgsm_not_qualified_warning`.
  - Uses `opt.qualsig_approval` and `opt.no_qes_note` for messaging policy.
- **Dependencies**:
  - System config dir (`gnupg_sysconfdir`), KSBA subject extraction, agent confirmation dialog.
- **Integration role**:
  - Enforces user-awareness and policy gate around legally significant qualified signatures.
- **Risks/observations**:
  - Trust source is flat file + SHA-1 fingerprints; operational integrity depends on system file management.
  - File handle is cached; runtime file changes are not re-opened (only rewound).
  - Prompt text is URL-escaped manually before agent confirmation.
- **Study notes**:
  - Audit where these checks are invoked in sign flows to verify policy is always applied.

