# Research: sources/base-system/systemd/src/sbsign/authenticode.c

Source group: `group-008802-f220ce26d275`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sbsign/authenticode.c`

- **Purpose:** Defines Authenticode-related ASN.1 types (`Spc*`, `DigestInfo`, etc.) and generated encode/decode/new/free functions, while avoiding direct link-time `libcrypto` symbol references.
- **Key symbols/mechanism:**
  - Trampolines: `openssl_ASN1_*_it()` wrappers call `sym_ASN1_*_it` pointers at runtime.
  - Macro remaps: `#define ASN1_item_* sym_ASN1_item_*` and `#define ASN1_*_it openssl_ASN1_*_it`.
  - ASN.1 type declarations via `ASN1_SEQUENCE` / `ASN1_CHOICE`.
  - Function generation via `IMPLEMENT_ASN1_FUNCTIONS(...)`.
- **Dependencies:** OpenSSL ASN.1 macro system plus `crypto-util.h` dynamic symbol table (`sym_*`); assertions require `dlopen_libcrypto()` initialization first.
- **Integration role:** Supplies runtime ASN.1 constructors/serializers used by `sbsign.c` (`SpcPeImageData_new`, `i2d_SpcIndirectDataContent`, etc.) for Authenticode PKCS#7 content.
- **Risks:**
  - Hard runtime dependency on prior `dlopen_libcrypto()`; otherwise `sym_*` may be `NULL` and assertions/crashes occur.
  - Macro-based generated code is fragile if OpenSSL macro behavior changes.
- **Study notes:** This file is a linker/ABI isolation workaround: static initializers need constant function addresses, so trampolines bridge static tables to runtime-loaded symbols.

## `sources/base-system/systemd/src/sbsign/authenticode.h`

- **Purpose:** Declares Authenticode OIDs, ASN.1-backed structs, and function prototypes for generated OpenSSL ASN.1 helpers.
- **Important symbols/config:**
  - OIDs: `SPC_INDIRECT_DATA_OBJID` (`1.3.6.1.4.1.311.2.1.4`), `SPC_PE_IMAGE_DATA_OBJID` (`...2.1.15`).
  - Types: `SpcAttributeTypeAndOptionalValue`, `AlgorithmIdentifier`, `DigestInfo`, `SpcIndirectDataContent`, `SpcString`, `SpcSerializedObject`, `SpcLink`, `SpcPeImageData`.
  - `DECLARE_ASN1_FUNCTIONS(...)` for each type.
  - Cleanup helpers: `DEFINE_TRIVIAL_CLEANUP_FUNC_FULL(...)` for key structs.
- **Dependencies:** OpenSSL ASN.1 public types (`ASN1_OBJECT`, `ASN1_TYPE`, etc.) and systemd cleanup macro infrastructure (`shared-forward.h`).
- **Integration role:** Shared contract between ASN.1 implementation (`authenticode.c`) and signer logic (`sbsign.c`).
- **Risks:** `type` tag fields in CHOICE-like structs (`SpcString`, `SpcLink`) must match ASN.1 schema expectations; misuse can produce malformed DER.
- **Study notes:** Header is schema-centric and minimal; behavior is primarily from generated functions in `.c`.

## `sources/base-system/systemd/src/sbsign/meson.build`

- **Purpose:** Build wiring for the `systemd-sbsign` executable.
- **Important config:**
  - Target name: `systemd-sbsign`.
  - Condition gate: `HAVE_OPENSSL`.
  - Sources: `sbsign.c`, `authenticode.c`.
  - Dependency set: `libopenssl_cflags`.
- **Dependencies:** Meson build templates (`libexec_template`) and OpenSSL feature/config detection.
- **Integration role:** Ensures sbsign tool is only built when OpenSSL support is available.
- **Risks:** Build-time OpenSSL presence does not eliminate runtime symbol-loading pitfalls; runtime path still relies on `dlopen` flow in code.
- **Study notes:** Small but critical: this is the feature toggle boundary for the whole signing command.

## `sources/base-system/systemd/src/sbsign/sbsign.c`

- **Purpose:** Implements `systemd-sbsign` CLI for EFI Secure Boot signing, including direct signing and offline signing workflows.
- **Important symbols/flows:**
  - CLI args/state: `arg_certificate`, `arg_private_key`, `arg_prepare_offline_signing`, `arg_signed_data`, `arg_signed_data_signature`, etc.
  - Command path: `verb_sign`.
  - Authenticode content builder: `spc_indirect_data_content_new()`.
  - PKCS#7 helpers:
    - `pkcs7_new_with_attributes()`
    - `pkcs7_populate_data_bio()`
    - `pkcs7_add_digest_attribute()`
  - Time handling: `asn1_timestamp()` uses `SOURCE_DATE_EPOCH` via `parse_source_date_epoch()`.
  - PE integration: `pe_hash`, `pe_load_headers`, cert table update, checksum rewrite.
- **Dependencies:**
  - Dynamic OpenSSL interface (`dlopen_libcrypto`, many `sym_*` calls).
  - systemd utility layers (arg parsing, file I/O, temp file/linking, PE parsing/checksum, logging).
  - Authenticode ASN.1 types from `authenticode.h/.c`.
- **Integration role:** Orchestrator that ties OpenSSL signing, Authenticode ASN.1 encoding, and PE binary mutation into one command-line tool.
- **Risks:**
  - Memory ownership is subtle (`TAKE_PTR`, `_cleanup_`, direct field assignment into OpenSSL internals like `si->auth_attr`, `si->enc_digest`).
  - ASN.1 parsing/encoding error handling relies heavily on OpenSSL error queue; malformed offline inputs can fail late.
  - PE certificate table alignment/size logic is correctness-critical; partial writes are guarded, but file-format edge cases remain sensitive.
  - Requires `dlopen_libcrypto()` before any generated ASN.1 wrappers; ordering is enforced in `verb_sign` but fragile across future refactors.
- **Study notes:**
  - Two operating modes:
    - `--prepare-offline-signing`: emits DER signed-attributes blob only.
    - Normal signing: signs inline or injects provided attribute signature, then writes WIN_CERTIFICATE + updates PE headers/checksum.
  - Uses SHA-256 specifically in `spc_indirect_data_content_new()` (`NID_sha256` + `sym_EVP_sha256()` for PE hash).

