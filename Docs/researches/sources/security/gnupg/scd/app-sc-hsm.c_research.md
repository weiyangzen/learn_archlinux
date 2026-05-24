# Research: sources/security/gnupg/scd/app-sc-hsm.c

Source group: `group-026479-0fed8e6f89f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/scd/app-piv.c`
- **Purpose**: PIV backend for `scdaemon`; implements card selection, metadata discovery, key/cert read/write, key generation/import, PIN/PUK/admin-key operations, and crypto ops (sign/auth/decipher) over ISO7816 APDUs.
- **Important symbols/config**:
  - PIV algorithm IDs (`PIV_ALGORITHM_*`) and PIV AID (`piv_aid`).
  - `data_objects[]`: central registry of PIV DO tags, cache policy, keyref/OID mapping, usage semantics.
  - `app_local_s`: per-app cache, YubiKey flag, and PIN-cache presence guards.
  - Core entrypoints: `app_select_piv`, `do_readcert`, `do_readkey`, `do_writecert`, `do_writekey`, `do_genkey`, `do_sign`, `do_decipher`, `do_change_chv`.
- **Dependencies**:
  - ISO7816/APDU transport (`iso7816_*`, `iso7816_apdu_direct`).
  - TLV parsing/building (`find_tlv`, local `add_tlv`, `concat_tlv_list`, `put_data`).
  - Crypto/X.509 layers (`libgcrypt`, `ksba`, helper funcs in `app_help_*`).
  - Global card framework in `app.c` via function table assignment.
- **Integration role**:
  - Registers as `APPTYPE_PIV` and fills `app->fnc.*` callbacks used by generic dispatch in `app.c`.
  - Supports multi-app YubiKey workflows with `reselect` and `check_aid`.
  - Bridges card-native objects to GnuPG abstractions (`KEYPAIRINFO`, keygrip, keyref strings like `PIV.9A`).
- **Risks / notable edge cases**:
  - **Likely bug**: `get_keygrip_by_tag` initializes `*r_got_cert = 0` and does not set it true on certificate path; this can suppress `CERTINFO` emission in `send_keypair_and_cert_info`.
  - **Likely bug**: `get_chv_status` checks `!keyrefstr` instead of parsed `keyref < 0`, so invalid names may pass `-1` downstream.
  - Non-standard behavior: stores generated public key in cert DO (`0x7f49`) to satisfy GnuPG flow; interoperability depends on tolerant consumers.
  - Caching + card hotplug/state drift is explicitly guarded but still sensitive in shared-reader scenarios.
  - ECC signature parsing uses lightweight TLV parsing on DER structures; malformed/atypical encodings could fail.
- **Study notes**:
  - Read in this order: `app_select_piv` → `data_objects[]` → read path (`readcert_by_tag`/`do_readkey`) → write/gen path (`do_writekey`/`do_genkey`) → crypto path (`do_sign`/`do_decipher`).
  - Track where PIN verification is forced (`9C` signing key) versus conditional.
  - Compare YubiKey-proprietary branches (`INS 0xFE`, attestation `0xF9`) against standard PIV flows.

## `sources/security/gnupg/scd/app-sc-hsm.c`
- **Purpose**: SmartCard-HSM backend; discovers key/cert objects from EF structures, exposes cert/key metadata, and implements sign/auth/decipher operations with PIN verification.
- **Important symbols/config**:
  - AID `sc_hsm_aid`.
  - EF prefix enums (`SC_HSM_*_PREFIX`) for PrKDF/CD/Cert files.
  - Linked-list caches: `cdf_object_s` (cert descriptors+image cache), `prkdf_object_s` (key descriptors/usage/keyref).
  - Startup metadata path: `read_meta` → `list_ef` → `read_ef_prkd` / `read_ef_cd`.
  - Crypto entrypoints: `do_sign`, `do_auth`, `do_decipher`.
- **Dependencies**:
  - Low-level APDU (`apdu_send_le`, `apdu_send_simple`) and ISO7816 status mapping.
  - BER/TLV parser helpers (`parse_ber_header`, `find_tlv`).
  - `ksba` for cert parsing and keygrip extraction.
- **Integration role**:
  - Registers as `APPTYPE_SC_HSM`; fills standard callback table for `learn_status`, `readcert`, `getattr`, `sign`, `auth`, `decipher`.
  - Converts PKCS#15-like on-card metadata into GnuPG key/cert IDs (`HSM.<hex-objid>`).
- **Risks / notable edge cases**:
  - Static operation buffers cap RSA handling at 2048-bit in practice (`cdsblk[256]`, `p1blk[256]`), despite metadata carrying keysize.
  - Parser is tolerant and may skip malformed records (`parse_error` paths log+continue), so partial card state is possible.
  - **Suspicious logic**: in `do_sign`, branch `hashalgo == GCRY_MD_MD5 && indatalen == 20` uses `rmd160_prefix`; this looks inconsistent and worth verification.
  - PIN policy assumptions are fixed (min/max, keyref `0x81`) and may not match all deployments.
- **Study notes**:
  - Focus first on `read_ef_prkd` and `read_ef_cd` to understand object-model construction.
  - Then inspect `do_sign`/`do_decipher` APDU contracts (`0x68` sign, `0x62` decrypt).
  - Cross-check usage flag mapping (`parse_keyusage_flags`) with expected key capabilities.

## `sources/security/gnupg/scd/app.c`
- **Purpose**: Central card/application orchestrator for `scdaemon`: reader/card discovery, app selection/switching, lifecycle, locking, and dispatch to app-specific backends.
- **Important symbols/config**:
  - `app_priority_list[]`: global selection priority and app selectors (`openpgp`, `piv`, `sc-hsm`, etc.).
  - Card registry `card_top` + MRSW lock (`card_list_lock`) + per-card mutex (`card->lock`).
  - Key switching logic: `maybe_switch_app`, `run_reselect`, keyref/apptype mapping helpers.
  - Public dispatch wrappers: `app_readcert`, `app_readkey`, `app_sign`, `app_auth`, `app_decipher`, `app_genkey`, etc.
- **Dependencies**:
  - Reader/APDU infrastructure (`apdu_*`, `iso7816_*`).
  - Threading primitives (`npth_mutex`, `npth_cond`), platform-specific notification path (pipe vs Win32 event).
  - Application backends via `app_select_*` functions and callback tables.
- **Integration role**:
  - Owns the global state model: physical card context with multiple logical apps.
  - Ensures safe multiplexing across connections and app reselect for multi-applet cards (notably YubiKey OpenPGP/PIV).
  - Emits user/client status lines (`SERIALNO`, `DEVINFO_*`, `CARDTYPE`, etc.) and event notifications.
- **Risks / notable edge cases**:
  - Concurrency complexity is high (global MRSW + per-card locks + wait/signal paths); deadlock/starvation regressions are a maintenance risk.
  - `check_external_interference` is heuristic by design; shared-PCSC external APDU use can still produce state skew.
  - Serial-number normalization (`app_munge_serialno`) uses vendor-specific assumptions; compatibility risks if vendor formats change.
- **Study notes**:
  - Read top-down by lifecycle: `initialize_module_command` → `select_application`/`app_new_register` → command dispatch wrappers.
  - For bug hunting, trace lock acquisition order across `card_list_*` and `lock_card`.
  - For app-routing issues, inspect `apptype_from_keyref`, `maybe_switch_app`, and `select_all_additional_applications_internal`.

## `sources/security/gnupg/scd/atr.c`
- **Purpose**: ATR decoder utility; turns raw ATR bytes into a human-readable diagnostic string.
- **Important symbols/config**:
  - `fi_table` / `di_table` decode TA1 clock-rate conversion parameters.
  - Main API: `atr_dump(buffer, buflen)` returning an allocated textual report.
- **Dependencies**:
  - Uses estream memory file (`es_fopenmem`, `es_fclose_snatch`) and common logging/error facilities.
- **Integration role**:
  - Diagnostic helper for smartcard transport/protocol debugging, not an app backend.
- **Risks / notable edge cases**:
  - Parser is best-effort; it reports structural inconsistencies but keeps formatting output.
  - Limited protocol-depth assumptions (classic ATR interface byte walk); unusual proprietary ATRs may produce noisy warnings.
- **Study notes**:
  - Good reference for ATR field interpretation when debugging reader/card negotiation.
  - Cross-check reported TCK and historical bytes when card selection fails early.

