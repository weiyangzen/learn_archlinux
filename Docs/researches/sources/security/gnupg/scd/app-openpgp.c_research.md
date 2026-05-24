# Research: sources/security/gnupg/scd/app-openpgp.c

Source group: `group-026477-450d7548cd04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/scd/app-openpgp.c`

**Purpose**
- Implements the OpenPGP card application backend for `scdaemon`.
- Owns full smartcard lifecycle for this app: select/reselect, capability discovery, DO (data object) read/write/cache, PIN/CHV handling, key import/generation, sign/auth/decipher, cert/key metadata exchange.
- Bridges ISO7816 APDUs and GnuPG agent/status interfaces.

**Important Symbols / Configuration**
- `openpgp_aid[]`: AID used to select OpenPGP app (`D27600012401`).
- `data_objects[]`: central DO registry (tag, constructed/direct access, caching policy, ext-length behavior, description).
- `struct app_local_s`: major per-card state:
  - DO cache (`cache`), cached public keys (`pk[3]` + keygrips),
  - card capabilities (`cardcap`, `extcap`),
  - behavior flags (`flags`, `override`, `pincache`, `pinpad`),
  - per-slot key attributes (`keyattr[3]`) for RSA/ECC.
- `KDF_DATA_LENGTH_MIN/MAX` and `pin2hash_if_kdf`: KDF-DO-driven PIN hashing path.
- CHV/PW workflow: `verify_a_chv`, `verify_chv2`, `verify_chv3`, `do_change_pin`, `clear_chv_status`.
- Key operations:
  - read: `get_public_key`, `read_public_key`, `rsa_read_pubkey`, `ecc_read_pubkey`
  - write/import: `do_writekey`, `rsa_writekey`, `ecc_writekey`, template builders
  - generate: `do_genkey`
- Crypto command handlers: `do_sign`, `do_auth`, `do_decipher`.
- App entrypoint: `app_select_openpgp` wires function table (`app->fnc.*`).

**Dependencies**
- Smartcard transport/APDU helpers: `iso7816_*` APIs.
- GnuPG core utilities: memory/logging/status helpers (`xtrymalloc`, `send_status_*`, etc.).
- TLV parsing: `find_tlv`, `find_tlv_unchecked`.
- OpenPGP algo/curve helpers: `openpgp_curve_to_oid`, `openpgp_oid_*`, `get_keyalgo_string`.
- Libgcrypt primitives: S-expressions, MPI ops, hashing/KDF, signature verification.

**Integration Role**
- Acts as the OpenPGP-card module behind higher-level agent commands (`LEARN`, `GETATTR`, `SETATTR`, `READKEY`, `WRITECERT`, `WRITEKEY`, `GENKEY`, `SIGN`, `AUTH`, `DECIPHER`, `PASSWD`, `CHECKPIN`).
- Emits agent status lines (`KEYPAIRINFO`, `KEY-FPR`, `KEY-DATA`, etc.) consumed by client tools.
- Maintains compatibility paths for card/app versions (v1/v2/v3) and vendor quirks (notably YubiKey handling).

**Risks / Fragile Areas**
- Very stateful logic (`did_chv*`, cache, pin cache, force flags) can desync across error paths/hot-swap scenarios.
- Complex version/vendor conditionals increase regression risk.
- Sensitive memory handling is mixed; many paths wipe secrets, but correctness depends on all exits using wipe helpers.
- Fallback for v1 key retrieval shells out via `popen(gpg --list-keys --with-key-data ...)`; parsing/output coupling is brittle.
- TLV/DO robustness depends on malformed-card tolerance; many guards exist, but behavior varies by path.
- Potential table inconsistency: `data_objects[]` contains duplicate tag `0x00DA` (also labeled “Key Generation Date Attestation”), while comments list attestation date as `0xDD`; worth verifying against spec and intended DO mapping.

**Study Notes**
- Start from `app_select_openpgp`: it defines initialization order and capability derivation.
- Then trace DO access stack: `get_one_do` → `get_cached_data` → `iso7816_get_data`.
- For auth/PIN behavior, follow `verify_*` functions plus `parse_login_data` and KDF handling.
- For key material flows, compare RSA vs ECC paths (`*_read_pubkey`, `*_writekey`, template builders).
- For external behavior, inspect `do_getattr`, `do_setattr`, and `do_learn_status` (status protocol surface).

