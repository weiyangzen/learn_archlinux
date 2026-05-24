# Research: sources/security/gnupg/scd/app-p15.c

Source group: `group-026478-f9ea757be27e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/scd/app-p15.c`

**Purpose**
- Implements the PKCS#15 smartcard application backend for `scdaemon`.
- Handles card discovery/selection, directory parsing (ODF/CDF/PrKDF/PuKDF/AODF), token metadata, PIN workflows, cert/key mapping, and crypto operations (`sign`, `auth`, `decipher`).
- Registers the PKCS#15 app vtable in `app_select_p15()` (`learn_status`, `readcert`, `getattr`, `sign`, `auth`, `decipher`, `check_pin`, `with_keygrip`, etc.).

**Important symbols and configuration**
- Card identification:
  - `card_type_t`, `card_product_t`, `card_atr_list[]`, `IS_CARDOS_5`, `IS_STARCOS_3`.
  - AIDs: `pkcs15_aid`, `pkcs15be_aid`, `pkcs15dtrust4_aid`.
- PKCS#15 object models:
  - `cdf_object_s` (cert files), `prkdf_object_s`/`pukdf_object_s` (private/public keys), `aodf_object_s` (auth/PIN objects).
  - `app_local_s` caches parsed token/object state and card capability flags (`direct_path_selection`, `no_extended_mode`, `any_gpgusage`, etc.).
- Parsing and mapping:
  - ASN.1/BER parsers: `parse_common_obj_attr`, `parse_common_key_attr`, key usage/access parsers.
  - EF readers: `read_ef_tokeninfo`, `read_ef_odf`, `read_ef_cdf`, `read_ef_prkdf`, `read_ef_pukdf`, `read_ef_aodf`.
  - ID mapping helpers: `parse_certid`, `cdf_object_from_*`, `prkdf_object_from_keyidstr`.
- Crypto flow:
  - `keygrip_from_prkdf` derives keygrip/algorithm/bits from cert public key.
  - `do_sign`, `do_auth`, `do_decipher` apply card/vendor-specific MSE and APDU behavior.
- Vendor/card-specific behavior is heavily encoded (BELPIC, D-TRUST 3/4/6, STARCOS, MICARDO, CARDOS, Nexus, etc.).

**Dependencies**
- Smartcard I/O and APDU layer: `iso7816_*`, `apdu_get_atr`.
- Scdaemon framework: `app_t`, `ctrl_t`, status emission (`send_status_info`, `send_keyinfo`), card serial handling.
- ASN.1/TLV utilities: `parse_ber_header`, `find_tlv`.
- Crypto/cert libraries: Libksba (`ksba_cert_*`), Libgcrypt (`gcry_*`), OpenPGP fingerprint helpers.

**Integration role**
- Acts as the PKCS#15 adapter between raw card/APDU behavior and scdaemon’s abstract card operations.
- Produces LEARN/GETATTR outputs consumed by higher layers (`CERTINFO`, `KEYPAIRINFO`, `KEY-FPR`, `CHV-*`, `MANUFACTURER`, key IDs).
- Centralizes compatibility workarounds so upper layers can remain card-agnostic.

**Risks / fragility points**
- Complex BER parsing with many optional fields and vendor deviations; malformed or unusual cards may silently skip records.
- Significant vendor-specific branching in MSE and PIN semantics; regressions are easy when adding new card quirks.
- Key usage decisions combine PKCS#15 usage bits, certificate EKU, and custom GnuPG usage OIDs; mismatches can misclassify key capabilities.
- PIN handling includes transformations/padding/type constraints; edge-case encoding bugs can block auth or weaken UX.
- Cached state (`keygrip_valid`, cached certs, `pin_verified`) plus re-read paths can drift if card state changes unexpectedly.
- Some unsupported algorithms/encodings are hard-fail paths (e.g., certain PIN types, unsupported key object classes).

**Study notes**
- Best entry flow to trace: `app_select_p15()` → `read_p15_info()` → EF readers.
- For signing/decryption debugging: follow `prepare_verify_pin()` → `verify_pin()` → product-specific MSE in `do_sign`/`do_decipher`.
- For identity/key export behavior: inspect `do_getattr()`, `send_keypairinfo()`, `send_key_fpr()`, and `set_usage_string()`.
- This file intentionally mixes standards logic with compatibility hacks; future refactor candidates are:
  - card detection/profile dispatch,
  - unified BER object parser helpers,
  - vendor strategy table for MSE/PIN behaviors.

