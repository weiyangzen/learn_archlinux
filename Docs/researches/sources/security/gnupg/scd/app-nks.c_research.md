# Research: sources/security/gnupg/scd/app-nks.c

Source group: `group-026476-2aff92454674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/scd/app-nks.c`

### Purpose
Implements the `scdaemon` application backend for Telesec/TCOS NKS-family smart cards (NKS, SigG/eSign, IDLM). It handles card selection, key/cert discovery, PIN workflows, signing, decryption, cert read/write, and keygrip-based lookup for GnuPG smartcard operations.

### Important symbols and configuration
- AIDs and app IDs:
  - `aid_nks`, `aid_sigg`, `aid_esign`, `aid_idlm`
  - `NKS_APP_NKS`, `NKS_APP_SIGG`, `NKS_APP_ESIGN`, `NKS_APP_IDLM`
- Core object maps:
  - `filelist[]`: authoritative FID map with app binding, minimum card version, cert type, key usage flags (`isauthkey/issignkey/isencrkey`), and key reference (`kid`).
- Per-app state:
  - `struct app_local_s`: active app, IDLM-only mode, QES app selection, mass-signature-card detection, app reselect flag, FID/keygrip cache.
  - `struct fid_cache_s`: keygrip/algo cache per `(app,fid)`.
- Version behavior:
  - `app->appversion` drives many branches (notably `15`/`232` => signature card v2/eSign behavior, PIN IDs, ECC handling).

### Dependencies
- ISO 7816/APDU stack: `iso7816_*` and `apdu.h` for file/app selection, record/binary I/O, PIN verify/change, MSE, sign/decrypt.
- GnuPG/scdaemon helpers:
  - `app_help_*` (certificate/pubkey/keygrip extraction, cert length probing, bit counting)
  - status emitters `send_status_info`, `send_keyinfo`, `send_status_direct`
  - utility/parsing helpers (`parse_ber_header`, TLV functions, keyref parsing helpers).
- Crypto metadata:
  - `gcry_md_*` for digest length and ASN.1 OID handling.
  - RSA S-expression conversion helpers.

### Integration role
- Entry point: `app_select_nks(app)` detects/selects card application (NKS fallback to IDLM), sets `apptype`, determines version/QES app, and wires `app->fnc.*` callbacks.
- Exposed operations via callback table:
  - discovery: `do_learn_status`, `do_getattr`, `do_with_keygrip`
  - key/cert I/O: `do_readcert`, `do_readkey`, `do_writecert`, `do_writekey` (mostly unimplemented for generic writekey)
  - crypto: `do_sign`, `do_decipher`
  - PIN lifecycle: `do_check_pin`, `do_change_pin`, internal `verify_pin`.
- Cross-app routing:
  - `switch_application` and `parse_keyref`/`find_fid_by_keyref` transparently move between NKS and SigG/eSign domains.

### Risks and edge cases
- Complex version/app matrix:
  - Multiple special cases for v2/v3/v15/232 and IDLM; easy to regress PIN mapping or key routing.
- Cache limitations:
  - Keygrip cache comments note incomplete design and disabled lookup path for keygrip→FID; potential inefficiency/inconsistency.
- Partial feature support:
  - `do_writekey` ends in `GPG_ERR_NOT_IMPLEMENTED`; comments indicate planned but unfinished MSE store flow.
- Cert parsing assumptions:
  - `readcert_from_ef` accepts specific BER wrappers (SEQUENCE/SET + optional userCertificate container); unusual encodings may fail.
- Security/UX sensitivity:
  - PIN handling includes NullPIN semantics and retry counter logic; mapping mistakes can lock users out or prompt wrong credential.
- Silent fallback behavior:
  - Some app-switch failures are intentionally ignored in discovery paths, which can hide incomplete card visibility.

### Study notes
- Start with control flow: `app_select_nks` → callback table → each `do_*` entry.
- Treat `filelist[]` as the contract between logical key IDs and on-card objects.
- For auth issues, inspect:
  - `parse_pwidstr` (name→pwid/app mapping),
  - `verify_pin` (min/max rules + pinpad path),
  - `get_chv_status`/`CHV-STATUS`.
- For key lookup bugs, follow:
  - `find_fid_by_keyref` + `iterate_over_filelist` + `keygripstr_from_pk_file`.
- For crypto interoperability, compare RSA vs ECC branches in `do_sign`/`do_decipher` and MSE setup bytes.

