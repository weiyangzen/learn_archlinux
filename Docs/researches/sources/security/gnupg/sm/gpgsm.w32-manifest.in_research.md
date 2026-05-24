# Research: sources/security/gnupg/sm/gpgsm.w32-manifest.in

Source group: `group-026484-765f49bfbe7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/sm/decrypt.c`
- **Purpose:** Implements CMS decryption pipeline: recipient key unwrapping (RSA/ECC/PWRI), symmetric content decryption (CBC/GCM), padding/tag verification, and compliance/audit signaling.
- **Important symbols/configuration:**
  - `struct decrypt_filter_parm_s` carries cipher handle/state, IV, buffering, and `is_de_vs` compliance tracking.
  - `pwri_decrypt`, `pwri_parse_pbkdf2` handle password-recipient info (PBKDF2 + wrapped CEK frame checks).
  - `ecc_kem_pkdecrypt` and `ecdh_derive_kek` support ECC/KEM recipient flow.
  - `decrypt_filter` (CBC-style block/padding handling) vs `decrypt_gcm_filter` (stream + later tag check).
  - `gpgsm_decrypt` is the top-level parser/dispatcher.
- **Dependencies:** libksba CMS parser/writer, libgcrypt cipher/KDF/KEM/S-exp APIs, keydb lookup, gpg-agent (`gpgsm_agent_pkdecrypt`, passphrase prompts), compliance helpers (`gnupg_*_is_compliant`), audit/status reporting.
- **Integration role:** Core inbound S/MIME decrypt path used by `gpgsm --decrypt`; bridges CMS recipient metadata to agent-side private-key operations and streaming plaintext output.
- **Risks:** Complex recipient fallback paths (PWRI/KEKRI/ECC), manual block/padding handling, hard-coded assumptions (e.g., PWRI block size 16), potential subtle auth/padding oracle concerns if error channels differ, and fragile interoperability points around legacy S-expression/session-key framing.
- **Study notes:** Trace `ksba_cms_parse` stop reasons (`BEGIN_DATA/END_DATA/READY`) and recipient loop behavior; pay attention to where compliance is downgraded (`dfparm.is_de_vs = 0`) and where final failure is enforced (`opt.require_compliance`).

### `sources/security/gnupg/sm/delete.c`
- **Purpose:** Deletes certificates from key storage, including duplicate entries and optional ephemeral-certificate handling for unique identifiers.
- **Important symbols/configuration:**
  - `delete_one` performs classify → lock keydb → resolve ambiguity/duplicates → delete.
  - Uses `KEYDB_SEARCH_MODE_FPR/KEYGRIP` to enable ephemeral search mode.
  - `gpgsm_delete` iterates user-provided names.
- **Dependencies:** `classify_user_id`, keydb search/delete APIs, fingerprint helper (`gpgsm_get_fingerprint`), status reporting (`STATUS_DELETE_PROBLEM`).
- **Integration role:** Backend for `--delete-key(s)` command path in `gpgsm.c`.
- **Risks:** Ambiguity handling is fingerprint-based and may still fail for truly distinct certs matching the selector; lock is held for full operation (contention sensitivity).
- **Study notes:** Duplicate deletion loop (`while (duplicates--)`) intentionally re-searches to restore cursor position before each delete.

### `sources/security/gnupg/sm/encrypt.c`
- **Purpose:** Builds CMS encrypted/auth-enveloped messages: generates session key/IV, encrypts content stream, wraps CEK per recipient (RSA/ECC), emits final CMS object.
- **Important symbols/configuration:**
  - `struct dek_s` stores content-encryption algorithm/mode/key/IV/cipher handle.
  - `init_dek` enforces minimum-strength symmetric key and initializes cipher.
  - `ecdh_encrypt` implements RFC5753-style ECC key agreement + AES key wrap of CEK.
  - `encrypt_dek` chooses RSA `gcry_pk_encrypt` vs ECC KEM path.
  - `encrypt_cb` does block-buffered streaming encryption with PKCS#7-like padding.
  - `gpgsm_encrypt` orchestrates recipient setup, compliance checks, CMS build loop, GCM tag insertion.
- **Dependencies:** libgcrypt cipher/PK/S-exp/KEM, libksba CMS writer, recipient cert metadata, compliance module, audit subsystem.
- **Integration role:** Core `--encrypt` implementation; called from command dispatcher.
- **Risks:** Manual block buffering/padding logic, ECC curve/OID mapping assumptions, mode-specific behavior (GCM tag stage) could impact interoperability if parameters diverge.
- **Study notes:** Compare algorithm-selection symmetry with `decrypt.c` (`encr-algo`/`wrap-algo` OIDs and KDF mapping).

### `sources/security/gnupg/sm/export.c`
- **Purpose:** Exports public certs and secret keys (PKCS#12 or raw PKCS#8/PKCS#1) from keydb/agent.
- **Important symbols/configuration:**
  - Duplicate suppression table (`duptable_t`, `insert_duptable`) avoids repeated cert output.
  - `gpgsm_export` writes cert images with optional PEM/base64 encapsulation.
  - `gpgsm_p12_export` locates unique cert + keygrip and drives private-key export format.
  - `sexp_to_kparms` extracts RSA/ECC key parameters from S-expression.
  - `export_p12` unwraps agent-exported wrapped key using KEK, rebuilds PKCS#12/raw structures via `minip12`.
- **Dependencies:** keydb, libksba cert image APIs, gpg-agent keywrap/export APIs, libgcrypt AESWRAP/S-exp/MPI, `minip12` builders.
- **Integration role:** Backend for `--export` and secret-key export commands.
- **Risks:** Sensitive key material transiently present in process memory; correctness depends on S-expression parameter parsing and legacy RSA parameter ordering assumptions.
- **Study notes:** Understand separation of concerns: agent controls private key custody; this file only unwraps under agent-provided KEK and repackages.

### `sources/security/gnupg/sm/fingerprint.c`
- **Purpose:** Certificate identity utilities: fingerprint, keygrip, algorithm info, short IDs, cert IDs, RSA modulus extraction.
- **Important symbols/configuration:**
  - `gpgsm_get_fingerprint` computes/caches SHA-1 fingerprint in cert user-data.
  - Formatting helpers: `gpgsm_get_fingerprint_string`, `..._hexstring`.
  - `gpgsm_get_keygrip` hashes canonical pubkey S-exp via libgcrypt.
  - `gpgsm_get_key_algo_info` returns PK algo + nbits + optional curve mapping.
  - `gpgsm_get_certid` builds issuer-hash.serial identifier.
- **Dependencies:** libksba cert fields/hash hook, libgcrypt digest/PK/S-exp/MPI, OpenPGP curve name helpers.
- **Integration role:** Shared utility layer across import/export/delete/encrypt/decrypt/status paths.
- **Risks:** SHA-1-centric identifiers are legacy but deeply embedded; parsing of serial S-expression is strict and can fail on malformed input.
- **Study notes:** Cache behavior (`"sha1-fingerprint"`) matters for performance in repeated keydb traversals.

### `sources/security/gnupg/sm/gpgsm-w32info.rc`
- **Purpose:** Windows resource metadata for `gpgsm.exe` (icon, version info, manifest binding).
- **Important symbols/configuration:** Uses shared macros from `../common/w32info-rc.h`; sets `FileDescription`, product/version/company fields; embeds icon and `RT_MANIFEST`.
- **Dependencies:** Windows resource compiler, shared GnuPG Windows metadata headers/assets.
- **Integration role:** Build-time packaging for Windows binaries; no runtime crypto logic.
- **Risks:** Mostly metadata drift/inconsistency risk (version strings, branding), not security logic risk.
- **Study notes:** `L"GnuPG\x2019s X.509/CMS tool"` includes Unicode apostrophe in description.

### `sources/security/gnupg/sm/gpgsm.c`
- **Purpose:** Main executable entrypoint: option parsing, environment/setup, policy/compliance setup, keydb/resource initialization, command dispatch, shutdown.
- **Important symbols/configuration:**
  - Large option/command enum + `opts[]` table define CLI behavior.
  - Global runtime state: `opt`, `gpgsm_errors_seen`, assert flags, debug/compliance defaults.
  - Default ciphers: `DEFAULT_CIPHER_ALGO` (`AES256-CBC`) and DE-VS override (`AES256-GCM`).
  - Core helpers: `set_debug`, `set_cmd`, recipient collection, stream open helpers.
  - `main` performs two-stage parse (pre-parse + full parse with config), then dispatches to `gpgsm_encrypt/decrypt/sign/verify/import/export/...`.
- **Dependencies:** gpgrt argparse/logging, libgcrypt/libksba, npth, keydb, dirmngr/agent integrations, compliance/common modules.
- **Integration role:** Central orchestrator connecting all `sm/*.c` subsystems and command semantics.
- **Risks:** High complexity in option interactions (compliance, autostart, keyboxd, status-fd); subtle behavior differences between server and CLI modes; error/status coupling across global counters.
- **Study notes:** For behavioral debugging, follow lifecycle checkpoints: pre-parse → secure mem init → config parse → compliance validation → key setup → dispatch → audit/final status in `gpgsm_exit`.

### `sources/security/gnupg/sm/gpgsm.h`
- **Purpose:** Primary shared header for GpgSM module types, globals, feature flags, and cross-file API declarations.
- **Important symbols/configuration:**
  - Global `opt` struct defines almost all runtime knobs.
  - Debug/compliance/compat flags (`DBG_*`, `COMPAT_*`).
  - `server_control_s` session context (encoding flags, output format, OCSP, policy, caches, audit).
  - `certlist_s`, cache item structs, root CA flags, and broad function prototypes for all subsystems.
- **Dependencies:** gpg-error, ksba, common utility/status/audit/session/compliance headers.
- **Integration role:** Contract layer tying together command code, crypto flows, keydb, agent/dirmngr, and output/status APIs.
- **Risks:** Global mutable `opt` and wide control struct increase coupling; changes here ripple across nearly all `sm` modules.
- **Study notes:** Treat `opt` as process-global policy and `ctrl_t` as per-operation/session state; many behaviors depend on both.

### `sources/security/gnupg/sm/gpgsm.w32-manifest.in`
- **Purpose:** Template Windows application manifest for `gpgsm`.
- **Important symbols/configuration:** Declares assembly identity/version, supported OS GUIDs (Vista→10), and `requestedExecutionLevel` as `asInvoker`.
- **Dependencies:** Build system substitutes `@BUILD_VERSION@`; embedded via resource script.
- **Integration role:** Windows runtime compatibility/UAC metadata only.
- **Risks:** OS support metadata may lag newer Windows versions; execution level choice affects privilege expectations.
- **Study notes:** No cryptographic/runtime protocol logic here.

### `sources/security/gnupg/sm/import.c`
- **Purpose:** Imports certs (DER/PEM/CMS/pkcs12), optionally re-imports ephemeral certs, and imports private keys from PKCS#12 into agent via wrapped transport.
- **Important symbols/configuration:**
  - `stats_s` tracks import counters/status summary.
  - `check_and_store` performs basic/optional chain validation then keydb store + issuer-chain walk.
  - `import_one` detects content type (`SIGNED_DATA`, `PKCS12`, raw cert) and processes multiple PEM blocks.
  - `reimport_one` clears ephemeral flags by fingerprint lines.
  - PKCS#12 path: `parse_p12` + `p12_to_skey` + `rsa_key_check` + agent KEK wrapping/import.
- **Dependencies:** keydb, libksba readers/cert/CMS, libgcrypt MPI/S-exp/AESWRAP, `minip12` parser, gpg-agent keywrap/import APIs.
- **Integration role:** Backend for `--import`; also used for startup import of common certs in `gpgsm.c`.
- **Risks:** PKCS#12 parsing/decryption is complex and memory-sensitive; RSA parameter validation/swapping logic is delicate; mixed success semantics (cert import may partly succeed even when key import fails).
- **Study notes:** Distinguish certificate import errors vs secret-key import errors and resulting status codes (`IMPORT_OK`, `IMPORT_PROBLEM`, `STATUS_ERROR import.parsep12`).

