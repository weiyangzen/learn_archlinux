# Research: sources/base-system/cryptsetup/lib/tcrypt/tcrypt.c

Source group: `group-001261-62c6bf71c540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/lib/tcrypt/tcrypt.c`

**Purpose**
- Implements TrueCrypt/VeraCrypt-compatible header parsing, key derivation, header decryption, device-mapper activation/deactivation, and runtime introspection for TCRYPT volumes.

**Important symbols and configuration**
- `tcrypt_kdf[]`: Supported PBKDF2 variants (legacy TrueCrypt + VeraCrypt), including hash, default iterations, and VeraCrypt PIM formulas (`veracrypt_pim_const`, `veracrypt_pim_mult`).
- `tcrypt_cipher[]`: Cipher-chain catalog (XTS/LRW/CBC/CBI legacy), per-cipher key/IV offsets and chain key sizing.
- Header validation/conversion:
  - `TCRYPT_hdr_from_disk()` verifies header/key CRC32 and converts BE fields to CPU endianness.
- Decryption path:
  - `TCRYPT_init_hdr()` builds password/keyfile pool, derives candidate header keys via `crypt_pbkdf`, tries decrypt+magic detection.
  - `TCRYPT_decrypt_hdr()` iterates cipher chains; recognizes `TRUE` and optional `VERA` magic.
  - Special handlers: `decrypt_blowfish_le_cbc()`, `TCRYPT_decrypt_cbci()` for unsupported backend legacy behavior.
- Mapping lifecycle:
  - `TCRYPT_activate()` builds one or more dm-crypt layers for chained ciphers.
  - `TCRYPT_deactivate()` removes main and legacy subdevices.
  - `TCRYPT_init_by_name()` reconstructs TCRYPT params from active dm device(s).
- Offset helpers: `TCRYPT_get_data_offset()`, `TCRYPT_get_iv_offset()`.
- Export helpers: `TCRYPT_get_volume_key()`, `TCRYPT_dump()`.

**Dependencies**
- Internal cryptsetup APIs: PBKDF (`crypt_pbkdf`), cipher backend (`crypt_cipher_*`), secure memory (`crypt_safe_*`), CRC (`crypt_crc32`), device abstraction, dm-crypt target creation/query/removal.
- Kernel capabilities: dm-crypt flags (`DM_TCW_SUPPORTED`, `DM_PLAIN64_SUPPORTED`) and crypto algorithms availability.
- Struct contracts from `tcrypt.h` and `libcryptsetup` parameter flags (`CRYPT_TCRYPT_*`).

**Integration role**
- Core compatibility layer between on-disk TrueCrypt/VeraCrypt metadata and Linux dm-crypt mappings.
- Bridges user input (passphrase/keyfiles/PIM/flags) to validated header decode and operational device-mapper setup.

**Risks / edge cases**
- Broad brute-force matrix (KDF × cipher chains) can be expensive; behavior depends on kernel crypto support.
- System-header offset inference is heuristic; code explicitly notes possible wrong offsets in ambiguous disk layouts.
- Legacy modes partly unsupported for activation (`-tcrypt` path returns `-ENOTSUP`).
- Subdevice cleanup still includes legacy UUID matching fallback (`FIXME` comments).
- Security-sensitive logic relies on exact key offsets/chain ordering; misconfiguration breaks compatibility silently until magic check fails.

**Study notes**
- Track control flow in this order: `TCRYPT_read_phdr` → `TCRYPT_init_hdr` → (`crypt_pbkdf` + `TCRYPT_decrypt_hdr`) → `TCRYPT_hdr_from_disk`.
- For mapping behavior, read `TCRYPT_activate` with `tcrypt_cipher[]` side-by-side; chained ciphers create stacked dm devices (`name`, `name_1`, `name_2`).
- VeraCrypt PIM handling modifies iterations only for `veracrypt` entries; important for unlock troubleshooting.

---

### `sources/base-system/cryptsetup/lib/tcrypt/tcrypt.h`

**Purpose**
- Declares TCRYPT/VeraCrypt header constants, packed on-disk header structure, and public internal APIs used by cryptsetup’s TCRYPT implementation.

**Important symbols and configuration**
- Header sizing/layout constants:
  - `TCRYPT_HDR_SALT_LEN=64`, `TCRYPT_HDR_LEN=448`, `TCRYPT_HDR_KEY_LEN=192`.
  - Magic constants: `TCRYPT_HDR_MAGIC="TRUE"`, `VCRYPT_HDR_MAGIC="VERA"`.
- Header location constants:
  - Normal/hidden/backup/system offsets (`TCRYPT_HDR_HIDDEN_OFFSET`, `_BCK`, `TCRYPT_HDR_SYSTEM_OFFSET`, etc.).
- Keyfile/pool constants:
  - `TCRYPT_KEY_POOL_LEN=64`, `VCRYPT_KEY_POOL_LEN=128`, `TCRYPT_KEYFILE_LEN=1048576`.
- `struct tcrypt_phdr`:
  - Packed union exposing encrypted bytes (`e`) and parsed fields (`d`) including `version`, sizes, `mk_offset`, `sector_size`, CRCs, and 256-byte key material.

**Dependencies**
- Uses fixed-width integer types; forward-declares cryptsetup/device-mapper types (`crypt_device`, `crypt_params_tcrypt`, `dm_target`, `volume_key`, `device`).
- API surface consumed by `tcrypt.c` and likely other cryptsetup internal modules.

**Integration role**
- Defines the ABI/contract for reading, decoding, activating, and introspecting TCRYPT volumes.
- Centralizes format constants so parsing and activation logic stay aligned with on-disk metadata format.

**Risks / edge cases**
- `__packed__` layout is critical; any accidental structural change can corrupt parsing compatibility.
- Negative offset macros (`TCRYPT_HDR_HIDDEN_OFFSET_OLD`, etc.) require careful signed/unsigned handling at call sites.

**Study notes**
- Treat `tcrypt_phdr` as canonical format map; validate all field-size assumptions against `assert(sizeof(struct tcrypt_phdr) == 512)` in `tcrypt.c`.
- Constants here directly drive seek/decode behavior; changes are high-impact and should be regression-tested with real TrueCrypt/VeraCrypt samples.

