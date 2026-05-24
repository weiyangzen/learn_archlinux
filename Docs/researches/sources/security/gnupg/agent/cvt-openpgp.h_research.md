# Research: sources/security/gnupg/agent/cvt-openpgp.h

Source group: `group-026411-bdfb0e184fc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/agent/command.c`

- **Purpose:** Main Assuan command server for `gpg-agent`; parses client commands, enforces policy (`restricted`, `ephemeral`, loopback rules), dispatches crypto/key/card/cache operations, and manages per-connection state.
- **Important symbols/configuration:**  
  `server_local_s` (connection state: cache flags, keydesc, keywrap keys, nonce tracking, card keyinfo cache), global `eventcounter` (`any/key/card/maybe_key_change`), size guards (`MAXLEN_CIPHERTEXT`, `MAXLEN_KEYPARAM`, `MAXLEN_KEYDATA`, `MAXLEN_PUT_SECRET`, `KEYWRAP_KEYSIZE`), `leave_cmd` error normalization/logging.
- **Command surface/integration:** Registers large Assuan table (`HAVEKEY`, `KEYINFO`, `PKSIGN`, `PKDECRYPT`, `GENKEY`, `IMPORT_KEY`, `EXPORT_KEY`, `PASSWD`, `SCD`, `KEYTOCARD`, `KEYTOTPM`, cache/secret/env/admin commands). Many handlers call into agent core (`agent_*`), smartcard diversion (`divert_*`), and OpenPGP conversion (`convert_from_openpgp`, `convert_to_openpgp`).
- **Security model behaviors:** Frequent `ctrl->restricted` checks gate sensitive commands; confidential Assuan mode used for passphrases/key material; explicit wiping (`wipememory`/zeroing) for buffers; nonce-based short-lived cache chaining (`CACHE_NONCE`, `PASSWD_NONCE`).
- **Protocol/state nuances:** `RESET` clears transient operation state but keeps ephemeral store; `OPTION` mutates per-session env/pinentry behavior; `io_monitor` suppresses noisy/self-connection logging; `GETINFO cmd_has_option` advertises optional command features.
- **Risks/footguns:** Very large monolithic handler increases regression risk; manual parsing/mutation of input buffers is error-prone; some comments acknowledge limitations (default Assuan buffering for sensitive data, key-change tracking FIXME); keywrap key transport is only conditionally meaningful if channel trust is weak.
- **Study notes:** Trace critical flows end-to-end: `SETHASH -> PKSIGN`, `KEYWRAP_KEY -> IMPORT_KEY/EXPORT_KEY`, `PASSWD` nonce lifecycle, and `KEYINFO` list vs ssh-list behavior; verify how `restricted` and `allow_loopback_pinentry` alter each path.

## `sources/security/gnupg/agent/cvt-openpgp.c`

- **Purpose:** Bidirectional conversion between OpenPGP transfer-format secret keys and agent internal S-expression key format, including decrypt/unprotect and re-protect logic.
- **Important symbols/configuration:**  
  `convert_from_openpgp_main` (core parser/converter), `do_unprotect` (S2K/cipher decrypt + checksum/SHA1 validation + MPI reconstruction), `convert_transfer_key` (openpgp-native protected-private-key form), `apply_protection` + `convert_to_openpgp` (export path).
- **Algorithm/key handling:** Supports RSA/DSA/ELG/ECC (and extraction path includes kyber variants); ECC has special curve handling (`Ed25519` eddsa flag, `Curve25519` djb-tweak); checks RSA `p < q`; computes keygrip from reconstructed public components.
- **Protection mechanics:** Uses OpenPGP S2K fields (`mode/algo/salt/count`), CFB cipher decrypt, old 16-bit checksum or SHA1 integrity mode, and passphrase-derived key setup (`s2k_hash_passphrase`).
- **Integration role:** Called by command-layer import/export and unprotect flows; returns canonical/padded S-expressions for writing by agent storage functions; can consume nonce-cached passphrase, explicit passphrase, or interactive pinentry callback path.
- **Risks/edge cases:** Complex parsing/stateful MPI mutation is fragile; checksum compatibility workaround (PGP 7 path) and mixed packet versions add subtle branches; wrong/malformed data can surface as `BAD_PASSPHRASE` vs `BAD_SECKEY`, so error semantics matter for callers.
- **Study notes:** Focus on three modes: interactive conversion, unattended openpgp-native retention, and native reprotection (`convert_from_openpgp_native`); map when key existence checks are enforced (`dontcare_exist`, `from_native`).

## `sources/security/gnupg/agent/cvt-openpgp.h`

- **Purpose:** Public interface for OpenPGP conversion routines used by agent modules.
- **Important symbols:** `convert_from_openpgp`, `convert_from_openpgp_native`, `convert_to_openpgp`.
- **Integration role:** Thin contract boundary between command/import-export logic and conversion engine.
- **Risks:** Minimal by itself; correctness depends on caller expectations for memory ownership and passphrase mode (`r_passphrase == NULL` meaning unattended/native format path).
- **Study notes:** Keep this header aligned with semantics in `cvt-openpgp.c`; especially argument meaning (`dontcare_exist`, `cache_nonce`, output buffers).

## `sources/security/gnupg/agent/divert-scd.c`

- **Purpose:** Implements smartcard (`scdaemon`) diversion path for sign/decrypt/key-write/generic SCD commands, with PIN UI callback mediation.
- **Important symbols/configuration:**  
  `getpin_cb` (parses prompt flags `N/A/P/R`, supports pinpad popup mode, repeat checks), `divert_pksign`, `divert_pkdecrypt`, `agent_card_ecc_kem`, `divert_writekey`, `divert_generic_cmd`.
- **Crypto formatting logic:** `encode_md_for_card` wraps digest in ASN.1 DigestInfo for non-PureEdDSA card signing; `divert_pkdecrypt` parses `enc-val` S-expressions for RSA/ECDH ciphertext extraction before card call.
- **Integration role:** Bridge layer between generic agent operations and `agent_card_*` APIs; used by command handlers when key material is shadowed/on-token.
- **Risks/edge cases:** Manual S-expression parsing and algorithm branching can reject or mis-handle uncommon forms; UI prompt composition is complex and localization-sensitive; pinpad popup lifecycle (`buf==NULL` modes) must stay consistent.
- **Study notes:** Validate behavior differences for PureEdDSA vs hashed-signing paths; inspect how `use_auth_call` toggling for TLS MD5SHA1 affects card backend.

## `sources/security/gnupg/agent/divert-tpm2.c`

- **Purpose:** TPM2 diversion backend for sign/decrypt/writekey and ECC KEM-related decrypt result normalization.
- **Important symbols/configuration:**  
  `divert_tpm2_pksign`, `divert_tpm2_pkdecrypt`, `divert_tpm2_writekey`, helper `agent_write_tpm2_shadow_key`, `agent_tpm2d_ecc_kem`.
- **Integration role:** Adapts generic agent operations to `agent_tpm2d_*` daemon calls; converts imported local private key into TPM shadow key metadata (`tpm2-v1`) and replaces on-disk key with shadow form.
- **Data-shape handling:** Parses `enc-val` similarly to card path; strips leading RSA `0x00` sign-byte for TPM unsigned integer expectations; normalizes ECC point output (with/without `0x40` prefix).
- **Risks/edge cases:** Writekey flow deletes original key before re-write and attempts restore on failure (recovery path exists but is still a critical window); strict ciphertext parsing may fail on variant encodings; ECC length assumptions can trigger `INV_DATA`.
- **Study notes:** Audit failure atomicity around `agent_write_tpm2_shadow_key`; compare decrypt parsing differences vs `divert-scd.c` to understand backend-specific constraints.

