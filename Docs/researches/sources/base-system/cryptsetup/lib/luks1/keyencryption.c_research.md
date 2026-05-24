# Research: sources/base-system/cryptsetup/lib/luks1/keyencryption.c

Source group: `group-001257-010473a15d1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/lib/luks1/af.c`

- **Purpose:** Implements LUKS1 AF splitter/merger (anti-forensic key material diffusion). It expands one key block into many stripes (`AF_split`) and reconstructs it (`AF_merge`).
- **Important symbols/config:**
  - `XORblock`: bytewise XOR primitive used in split/merge chaining.
  - `hash_buf`: hashes `IV || chunk` into output (IV derived from stripe index).
  - `diffuse`: applies hash per digest-sized chunk across a block.
  - `AF_split_sectors`: computes stripe storage size rounded to sector count.
- **Dependencies:** `crypt_hash_*`, `crypt_random_get`, `crypt_safe_alloc/free`, endianness helpers, `SECTOR_SIZE`.
- **Integration role:** Core cryptographic transform used by keyslot write/read paths (`LUKS_set_key` and `LUKS_open_key`) before/after keyslot encryption.
- **Risks/edge cases:**
  - No explicit guard for `blocknumbers == 0` (unsigned `blocknumbers - 1` underflow risk).
  - Correctness depends on `crypt_safe_alloc` giving deterministic initial buffer state (expected zeroed state).
  - Hash algorithm must be available (`crypt_hash_size(hash_name) > 0`).
- **Study notes:** The algorithm is iterative: random stripes + diffusion state, then final XOR-constructed stripe; merge replays the same chain to recover original key.

## FILE: `sources/base-system/cryptsetup/lib/luks1/af.h`

- **Purpose:** Public interface for AF splitter and keyslot encrypt/decrypt helpers.
- **Important symbols/config:**
  - `AF_split`, `AF_merge`, `AF_split_sectors`.
  - `LUKS_encrypt_to_storage`, `LUKS_decrypt_from_storage`.
- **Dependencies:** `struct crypt_device`, `struct volume_key` (opaque types from broader cryptsetup code).
- **Integration role:** Boundary between LUKS1 key management logic and AF/encryption implementation files.
- **Risks/notes:**
  - Header comment says “return -1 on error”, but implementations return negative errno-style codes; docs are stale vs behavior.

## FILE: `sources/base-system/cryptsetup/lib/luks1/keyencryption.c`

- **Purpose:** Encrypts/decrypts keyslot material on metadata device sectors.
- **Important symbols/config:**
  - `LUKS_encrypt_to_storage` / `LUKS_decrypt_from_storage`: primary APIs.
  - `LUKS_endec_template`: fallback path using temporary dm-crypt mapping.
  - `_error_hint`: operator-facing diagnostics for cipher/mode misconfiguration.
  - Enforces whole-sector I/O (`MISALIGNED_512` checks), uses `SECTOR_SIZE`.
- **Dependencies:** `crypt_storage_*` userspace crypto wrapper, dm-crypt target/device APIs, device blockwise I/O helpers, `O_DIRECT|O_SYNC`.
- **Integration role:** Called by key management when writing AF-split key material to slot area and reading it back.
- **Risks/edge cases:**
  - Fallback requires kernel/device-mapper support and permissions; many failures collapse to `-EIO` (reduced error specificity).
  - Temporary mapping lifecycle must complete cleanly; code force-removes mapping in cleanup.
  - Read path checks for undersized device using `fstat`, but still returns generic I/O errors upward.

## FILE: `sources/base-system/cryptsetup/lib/luks1/keymanage.c`

- **Purpose:** Main LUKS1 header/keyslot lifecycle manager: validate/read/write header, backup/restore, repair, add/open/delete keys, wipe metadata areas, activate mapping.
- **Important symbols/config:**
  - Geometry/validation: `LUKS_keyslot_area`, `LUKS_device_sectors`, `LUKS_check_device_size`, `LUKS_check_keyslots`.
  - Header I/O: `LUKS_read_phdr`, `LUKS_write_phdr`, `LUKS_hdr_backup`, `LUKS_hdr_restore`.
  - Recovery: `_keyslot_repair`, `_check_and_convert_hdr`.
  - Key lifecycle: `LUKS_set_key`, `LUKS_open_key_with_hdr`, `LUKS_del_key`, `LUKS_verify_volume_key`.
  - Activation/wipe: `LUKS1_activate`, `LUKS_wipe_header_areas`.
- **Dependencies:** `af.c` AF routines, keyencryption APIs, PBKDF/HMAC/random helpers, device and dm subsystems, UUID library, endian conversion.
- **Integration role:** Central coordinator between on-disk LUKS1 metadata format and runtime unlock/slot operations.
- **Risks/edge cases:**
  - Strong assumptions on constants (`assert(LUKS_STRIPES == 4000)`, aligned layout).
  - Repair logic changes header fields and may disable/wipe corrupted inactive slots; active slots are intentionally not repaired.
  - Many paths normalize diverse failures to `-EINVAL`/`-EIO`; callers need careful logging/context.
  - Detached/bogus header handling in wipe/validation has conservative fallbacks (e.g., minimum 4 KiB wipe).
- **Study notes:** Useful reading order: header parsing/endian conversion -> keyslot validation -> set/open key flow (PBKDF2 -> AF split/merge -> encrypt/decrypt storage) -> destructive ops (delete/wipe/restore).

## FILE: `sources/base-system/cryptsetup/lib/luks1/luks.h`

- **Purpose:** Defines LUKS1 on-disk header schema, constants, and public function prototypes for the LUKS1 module.
- **Important symbols/config:**
  - Format constants: `LUKS_MAGIC`, `LUKS_NUMKEYS=8`, `LUKS_STRIPES=4000`, `LUKS_ALIGN_KEYSLOTS=4096`.
  - Crypto-related sizes: `LUKS_DIGESTSIZE=20`, `LUKS_SALTSIZE=32`, keyslot enable/disable markers.
  - `struct luks_phdr`: fixed-size packed-style metadata structure with keyblock array and padding.
- **Dependencies:** `libcryptsetup.h` types/enums (`crypt_keyslot_info`, `crypt_pbkdf_type`, etc.).
- **Integration role:** Contract shared by all LUKS1 source files for metadata interpretation and API surface.
- **Risks/notes:**
  - Legacy SHA1-sized digest field (`LUKS_DIGESTSIZE 20`) reflects LUKS1 format limits.
  - Endianness note is critical: integer fields stored in network byte order on disk.

