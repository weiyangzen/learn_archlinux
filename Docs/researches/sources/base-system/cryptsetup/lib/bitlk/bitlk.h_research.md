# Research: sources/base-system/cryptsetup/lib/bitlk/bitlk.h

Source group: `group-001250-63dcf412ba6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/lib/bitlk/bitlk.c`

**Purpose**
- Implements BitLocker (BITLK) metadata parsing, key derivation/decryption, and device-mapper activation flow for cryptsetup.

**Important symbols/configuration**
- On-disk identifiers and layout constants: `BITLK_SIGNATURE`, `BITLK_SIGNATURE_TOGO`, bootcodes, metadata offsets/sizes (`BITLK_FVE_METADATA_SIZE`, header lengths).
- KDF settings: `BITLK_KDF_HASH="sha256"`, `BITLK_KDF_ITERATION_COUNT=0x100000`.
- Protection/type mapping helpers: `get_vmk_protection`, `get_vmk_protection_string`, `get_bitlk_type_string`.
- Core flows:
  - `BITLK_read_sb`: reads signature/superblock, validates FVE metadata copy via CRC32, parses entries (`VMK`, `FVEK`, header, description), records crypto params.
  - `BITLK_get_volume_key`: tries VMK slots (passphrase/recovery/startup/clearkey), decrypts VMK, validates metadata MAC/hash, decrypts final FVEK.
  - `_activate`/`BITLK_activate_by_volume_key`: builds dm table with `dm-zero` for metadata/header regions and `dm-crypt` for data regions.
- Parsers/utilities:
  - `parse_vmk_entry`, `parse_external_key_entry`, `get_startup_key`, `get_recovery_key`, `bitlk_kdf`, `decrypt_key`, `get_clear_key`.

**Dependencies**
- Internal cryptsetup APIs: hashing, UTF conversion, key objects, logging, disk I/O (`read_lseek_blockwise`), dm target creation.
- Crypto primitives through backend wrappers (`crypt_bitlk_decrypt_key`, `crypt_hash_*`, CRC32).
- `libuuid` for GUID string conversion.

**Integration role**
- This is the BITLK backend used by higher-level cryptsetup open/dump/activate paths.
- Produces parsed metadata + unlocked FVEK, then materializes mapped device via dm targets.

**Risks / edge cases**
- Strong strictness: many parser checks return `-EINVAL`; malformed or vendor-variant metadata may fail hard.
- Unsupported modes/slots (`TPM`, smart card, EOW type, non-normal state) intentionally blocked.
- Activation depends on kernel dm capabilities (`EBOIV`, `Elephant`, large sector support, `dm-zero`); failures are runtime/kernel-feature dependent.
- Notable type mismatch risk: `params->sha256_fve` is treated as 32-byte hash buffer in this file, but header type appears pointer-array-like (see below), which is suspicious and worth verifying.

**Study notes**
- Trust model is layered: signature/offset checks -> CRC32 of selected metadata copy -> VMK-based MAC/hash validation -> key unwrap.
- Clearkey path is special: decrypts nested encrypted VMK using a nested key present in metadata.
- Segment synthesis logic is key for understanding how BitLocker’s relocated header/metadata are hidden from plaintext view.

---

## FILE: `sources/base-system/cryptsetup/lib/bitlk/bitlk.h`

**Purpose**
- Declares BITLK public/internal interface and shared constants/types for parser/decrypt/activate implementation.

**Important symbols/configuration**
- Sizes/constants: `BITLK_NONCE_SIZE`, `BITLK_SALT_SIZE`, `BITLK_VMK_MAC_TAG_SIZE`, validation block sizes, `BITLK_STATE_NORMAL`.
- Enums defining semantic mapping:
  - `BITLKEncryptionType`
  - `BITLKVMKProtection`
  - `BITLKFVEEntryType`
  - `BITLKFVEEntryValue`
- Data carriers:
  - `struct bitlk_vmk`, `struct bitlk_fvek`, `struct bitlk_validation`, `struct bitlk_metadata`.
- API surface:
  - `BITLK_read_sb`, `BITLK_dump`, `BITLK_get_volume_key`, `BITLK_activate_by_volume_key`, and free helpers.

**Dependencies**
- Forward declarations of `crypt_device`, `device`, `volume_key`; ties directly to cryptsetup core.

**Integration role**
- Contract layer between BITLK implementation and callers in cryptsetup; centralizes wire-format constants and parsed metadata schema.

**Risks / edge cases**
- `struct bitlk_metadata::sha256_fve` is declared as `const char *sha256_fve[32]`; implementation uses it like raw 32-byte digest storage. This is likely ABI/typing bug risk and should be audited.
- Ownership semantics are implicit (which fields are heap-owned/freeable); callers must follow free helpers correctly.

**Study notes**
- Header enums mirror on-disk numeric tags; keeping these synchronized with parser logic is critical.
- Good candidate for focused audit: `bitlk_metadata` field types vs actual use in `bitlk.c` (especially digest and constness).

