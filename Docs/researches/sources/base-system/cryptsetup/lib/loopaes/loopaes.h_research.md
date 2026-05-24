# Research: sources/base-system/cryptsetup/lib/loopaes/loopaes.h

Source group: `group-001256-11685573201e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/cryptsetup/lib/loopaes/loopaes.c`

**Purpose**
- Implements loop-AES compatibility logic in cryptsetup: parse keyfiles, derive volume keys, and activate a dm-crypt mapping using loop-AES-style parameters.
- Bridges user-provided key material into kernel dm-crypt target formats (`cbc-plain64` for single key, `cbc-lmk` for multi-key).

**Important Symbols / Configuration**
- `get_hash(key_size)`: default digest selection by output key size (`16->sha256`, `24->sha384`, `32->sha512`).
- `get_tweak(keys_count)`: loop-AES compatibility tweak on first byte (`64->0x55`, `65->0xF4`).
- `hash_key` / `hash_keys`: per-key hashing pipeline via `crypt_hash_*`; allocates combined key buffer and wraps into `struct volume_key`.
- `keyfile_is_gpg`: heuristic detection of armored PGP keyfiles (`BEGIN PGP MESSAGE`), explicitly rejected.
- `LOOPAES_parse_keyfile`:
  - Normalizes EOLs to `\0`.
  - Parses up to `LOOPAES_KEYS_MAX` null-delimited strings.
  - Enforces equal key lengths and allowed key counts: `1`, `64`, or `65`.
- `LOOPAES_activate`:
  - Prepares `crypt_dm_active_device`, adjusts block geometry.
  - Selects required kernel feature flag (`DM_PLAIN64_SUPPORTED` or `DM_LMK_SUPPORTED`).
  - Builds cipher string with `asprintf`, configures target via `dm_crypt_target_set`, creates mapping via `dm_create_device`.

**Dependencies**
- Internal cryptsetup APIs: `crypt_hash_*`, `crypt_safe_alloc/free`, `crypt_alloc_volume_key_by_safe_alloc`, device and dm helpers (`device_block_adjust`, `dm_crypt_target_set`, `dm_create_device`, `dm_flags`, `dm_targets_free`).
- Logging/i18n helpers: `log_dbg`, `log_err`, `log_std`, `_()`.
- Standard C libs: allocation/string/error handling.

**Integration Role**
- Serves as loop-AES adapter module in `libcryptsetup`: converts legacy keyfile semantics into modern cryptsetup volume-key objects and activates compatible dm mappings.
- Likely called from higher-level cryptsetup command flows when loop-AES mode is requested.

**Risks / Edge Cases**
- Keyfile parser is strict: any malformed termination, uneven key lengths, or unsupported key count fails hard (`-EINVAL`).
- GPG detection is heuristic and limited to first ~100 bytes; binary/encrypted formats outside that heuristic may fail differently.
- Hash choice depends on `crypt_get_volume_key_size(cd)`; unsupported sizes lead to `hash_name == NULL` and immediate failure.
- Security-sensitive byte tweak (`key_ptr[0] ^= tweak`) is compatibility-critical; accidental change would silently break interoperability.

**Study Notes**
- Verify how `crypt_get_volume_key_size(cd)` is set for loop-AES call paths; this controls digest and output key shape.
- Trace callsites of `LOOPAES_parse_keyfile` to confirm buffer ownership/mutability expectations (function mutates input buffer in place).
- Confirm kernel capability checks around `DM_LMK_SUPPORTED`/`DM_PLAIN64_SUPPORTED` across target kernel versions.

---

### `sources/base-system/cryptsetup/lib/loopaes/loopaes.h`

**Purpose**
- Public interface for loop-AES support within cryptsetup’s internal library boundary.

**Important Symbols / Configuration**
- `LOOPAES_KEYS_MAX` = `65`: hard upper bound used by parser and loop-AES key semantics.
- Function contracts:
  - `LOOPAES_parse_keyfile(...)`: parse + derive `struct volume_key`, return `keys_count`.
  - `LOOPAES_activate(...)`: create active mapped device with loop-AES-compatible cipher mode.

**Dependencies**
- Forward declarations for `struct crypt_device` and `struct volume_key`.
- Uses `<stdint.h>` and `<stddef.h>` for stable ABI types.

**Integration Role**
- Defines the module boundary consumed by other cryptsetup components handling activation/open flows for loop-AES volumes.

**Risks / Edge Cases**
- `LOOPAES_KEYS_MAX` is part of behavioral contract; mismatches with implementation or callers could cause parsing/validation divergence.
- API requires mutable keyfile buffer (`char *buffer`) for in-place normalization; callers must not pass immutable memory.

**Study Notes**
- Check all callers for correct lifecycle of returned `struct volume_key` and for proper propagation of `keys_count` into `LOOPAES_activate`.
- Validate header inclusion scope to ensure loop-AES support is compiled only where intended.

