# Research: sources/base-system/cryptsetup/lib/fvault2/fvault2.h

Source group: `group-001254-18d8792adeca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/fvault2/fvault2.c`

**Purpose**
- Implements FileVault2-compatible metadata parsing, key derivation/unwrapping, and device activation for cryptsetup.
- Reads on-disk CoreStorage structures, extracts decryption parameters, derives the final XTS volume key from a passphrase, and maps the decrypted logical volume via dm-crypt.

**Important symbols / configuration**
- Format constants:
  - `FVAULT2_CORE_STORAGE_MAGIC` (`"CS"`), `FVAULT2_VOL_HEADER_SIZE` (`512`), `FVAULT2_MD_BLOCK_SIZE` (`8192`), `FVAULT2_MAX_OFF` (`1 GiB`).
  - Key sizes: `FVAULT2_AES_KEY_SIZE` (`16`), `FVAULT2_XTS_KEY_SIZE` (`32`), wrapped key sizes from header (`24`).
- Packed on-disk structs:
  - `volume_header`, `metadata_block_*`, `volume_groups_descriptor`, wrapping structs for KEK and volume key.
- Core internal helpers:
  - `_check_crc` validates CRC32C with required seed `0xffffffff`.
  - `_unwrap_key` implements AES Key Wrap inverse (NIST SP 800-38F), limited to 128-bit KEK/wrapped material.
  - `_search_xml` regex-extracts plist values.
  - `_parse_metadata_block_0x0019/_0x001a/_0x0305` extract cryptographic and volume layout parameters.
- Main flow:
  - `FVAULT2_read_metadata` -> `_read_volume_header` -> `_read_disklabel` -> `_read_encrypted_metadata`.
  - `FVAULT2_get_volume_key` derives passphrase key (`PBKDF2-SHA256`), unwraps KEK, unwraps volume key half, computes second XTS half as `SHA256(vol_key_half || family_uuid_bin)` truncated to 16 bytes.
  - `FVAULT2_activate_by_volume_key` calls `_activate` to create dm target.

**Dependencies**
- cryptsetup internals (`internal.h`): device I/O, logging, cipher/hash/PBKDF wrappers, secure alloc/free, dm setup.
- `uuid` library (`uuid_parse`, `uuid_unparse`), POSIX regex, libc parsing/allocation.
- AES-ECB and AES-XTS primitives provided by cryptsetup crypto backend.

**Integration role**
- Acts as the FileVault2 backend module bridging Apple CoreStorage metadata to cryptsetup’s generic volume-key and dm-crypt activation path.
- Fills `fvault2_params` consumed by higher-level CLI/library flows and supports dump/activation functions.

**Risks / edge cases**
- XML parsing via regex is brittle to unexpected plist formatting/order/whitespace.
- Hardcoded assumptions: only specific metadata block types (`0x0019`, `0x001A`, `0x0305`), 128-bit KEK/wrapped-key path, fixed struct sizes and offsets.
- Strict CRC and bounds checks improve safety but may reject variant/corrupted real-world metadata.
- `FVAULT2_MAX_OFF` (1 GiB) is a strong cap; devices with metadata beyond this are rejected.
- `_parse_metadata_block_0x001a` parses size with base-16 `strtoull`; malformed/alternate numeral forms can fail.
- No explicit authentication beyond CRC for metadata blocks (integrity model depends on format design).

**Study notes**
- Track endianness carefully: mixed `le*` and `be*` fields (notably CoreStorage magic is big-endian).
- Understand how encrypted metadata key is built: first half from `key_data`, second half from physical volume UUID bytes.
- Status bitmask (`FVAULT2_ENC_MD_PARSED_*`) enforces presence of all required metadata blocks before success.
- Good entry points for tracing behavior: `FVAULT2_read_metadata`, `FVAULT2_get_volume_key`, `_read_encrypted_metadata`.

---

## `sources/base-system/cryptsetup/lib/fvault2/fvault2.h`

**Purpose**
- Public interface for the FileVault2 module inside cryptsetup: metadata read, volume-key derivation, dump, activation, and key-size query.

**Important symbols / configuration**
- Constants:
  - `FVAULT2_WRAPPED_KEY_SIZE` (`24`)
  - `FVAULT2_PBKDF2_SALT_SIZE` (`16`)
  - `FVAULT2_UUID_LEN` (`37`, UUID string + null terminator)
- `struct fvault2_params` carries parsed metadata and derived activation parameters:
  - cipher fields (`cipher`, `cipher_mode`, `key_size`)
  - KDF/wrapping inputs (`pbkdf2_iters`, `pbkdf2_salt`, `wrapped_kek`, `wrapped_vk`)
  - identifiers (`family_uuid`, `ph_vol_uuid`)
  - logical volume geometry (`log_vol_off`, `log_vol_size`)

**Dependencies**
- Requires forward declarations of `struct crypt_device`, `struct volume_key`, and (for `FVAULT2_dump`) `struct device` from surrounding cryptsetup headers.
- Uses fixed-width integer and size types.

**Integration role**
- Contract between this backend and callers in cryptsetup: parse once into `fvault2_params`, then either derive a volume key from passphrase or activate directly with a supplied key.

**Risks / edge cases**
- Field sizes are fixed; callers must treat arrays as binary blobs where applicable (`salt`, wrapped keys), not C strings.
- Header exposes `struct device *` in API without directly declaring it here (depends on include ordering in consumers).

**Study notes**
- Use this header as the lifecycle map:
  1. `FVAULT2_read_metadata`
  2. `FVAULT2_get_volume_key` (or external key path)
  3. `FVAULT2_activate_by_volume_key`
  4. optional `FVAULT2_dump` for diagnostics.

