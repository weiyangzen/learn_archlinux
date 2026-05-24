# Research: sources/base-system/cryptsetup/lib/integrity/integrity.h

Source group: `group-001255-8953e571d61c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/lib/integrity/integrity.c`

- **Purpose**: Implements libcryptsetup’s dm-integrity lifecycle: read/validate on-disk superblock, derive key/tag sizes, build dm target definitions, activate mappings, and perform format-time initialization (including temporary helper mappings).
- **Important symbols/configuration**:
  - `INTEGRITY_metadata_device`: special-case device selection for `CRYPT_LUKS2` (metadata on data device even with detached header).
  - `INTEGRITY_read_superblock`: core parser/validator for `struct superblock` (`SB_MAGIC`, version range `SB_VERSION_1..6`, endian conversion, overflow guard on sector/block math).
  - `INTEGRITY_key_size`, `INTEGRITY_hash_tag_size`, `INTEGRITY_tag_size`: policy tables for integrity algorithm naming (`hmac(...)`, `phmac(...)`, `poly1305`, `aead`, etc.) and IV/auth tag sizing by cipher mode (`xts-random`, `gcm-random`, `ccm-random`, `random`).
  - `INTEGRITY_create_dmd_device` / `INTEGRITY_activate_dmd_device` / `INTEGRITY_activate`: construct and load dm-integrity targets, including refresh path and kernel capability checks (`DM_INTEGRITY_*_SUPPORTED` flags).
  - `INTEGRITY_format`: formats via temporary dm device creation/removal, then re-reads superblock flags (notably inline mode).
- **Dependencies**:
  - Internal cryptsetup abstractions: `crypt_device`, `device_*`, `dm_*`, `create_or_reload_device`, `dm_query_device`, `dm_targets_free`, logging helpers.
  - Kernel/device-mapper capabilities surfaced through `dm_flags`.
  - `uuid` library for unique temporary mapper names.
- **Integration role**:
  - Sits between high-level cryptsetup commands/API and low-level dm-integrity target setup.
  - Encodes compatibility/feature gating logic (inline mode, fixed padding, recalculation security restrictions) before device activation.
  - Supplies metadata parsing used by dump/info/data-size code paths.
- **Risks / edge cases**:
  - Algorithm tables are hardcoded with `FIXME` notes; backend capability drift could desync key/tag size assumptions.
  - Temporary dm device creation/removal during format can fail mid-sequence; cleanup exists but still sensitive to partial state.
  - Security-sensitive recalculate activation logic depends on multiple flags and key presence; regressions here could weaken activation policy.
  - Parsing relies on strict superblock version bounds; newer kernel metadata versions require code update to avoid false incompatibility.
- **Study notes**:
  - Trace `dm_integrity_target_set` call sites to understand final table parameters and how `params` are serialized.
  - Verify how `crypt_get_data_offset`, `crypt_get_sector_size`, and `crypt_get_integrity_tag_size` are sourced/configured by higher layers.
  - Review refresh flow in `INTEGRITY_activate` for key substitution behavior (`vk ?: existing`) and potential key-rotation implications.

## `sources/base-system/cryptsetup/lib/integrity/integrity.h`

- **Purpose**: Public/internal interface contract for integrity handling plus on-disk superblock layout constants.
- **Important symbols/configuration**:
  - Superblock identity/versioning: `SB_MAGIC`, `SB_VERSION_1..6`.
  - Feature/state flags: `SB_FLAG_HAVE_JOURNAL_MAC`, `SB_FLAG_RECALCULATING`, `SB_FLAG_DIRTY_BITMAP`, `SB_FLAG_FIXED_PADDING`, `SB_FLAG_FIXED_HMAC`, `SB_FLAG_INLINE`.
  - `struct superblock` is `packed`; includes versioned fields (comments mark V2/V3/V5/V6 semantics).
  - Declares operational APIs: read/dump/data-size, key/tag sizing, format, activate, and lower-level dmd creation/activation helpers.
- **Dependencies**:
  - Forward declarations tie this header to core cryptsetup/device-mapper types without full include coupling.
  - ABI/data compatibility depends on exact struct field order/size.
- **Integration role**:
  - Defines the canonical metadata schema shared with `integrity.c`.
  - Acts as boundary for other libcryptsetup modules invoking dm-integrity operations.
- **Risks / edge cases**:
  - `packed` superblock struct must remain binary-compatible with kernel metadata expectations; accidental field changes are high risk.
  - Flag comments indicate version-conditional meaning; callers must avoid applying flags outside supported versions.
- **Study notes**:
  - Cross-check this struct/flags against current kernel dm-integrity metadata documentation to validate version alignment.
  - Audit all users of `SB_FLAG_*` to ensure they respect version-specific behavior noted in comments.

