# Research: sources/base-system/systemd/src/home/homework-password-cache.c

Source group: `group-008649-f038169b541d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/home/homework-luks.c`

- **Purpose**: Core LUKS-backed home lifecycle implementation for `systemd-homed`: create, activate, deactivate, resize, lock/unlock, password rotation, fs checks, and encrypted identity token handling in LUKS2 metadata.
- **Important symbols/config**:
  - Size/alignment macros: `DISK_SIZE_ROUND_DOWN`, `DISK_SIZE_ROUND_UP`, `GPT_LUKS2_OVERHEAD`.
  - State markers: `run_mark_dirty*()` via `user.home-dirty` xattr.
  - Main entrypoints: `home_setup_luks`, `home_activate_luks`, `home_deactivate_luks`, `home_create_luks`, `home_resize_luks`, `home_passwd_luks`, `home_lock_luks`, `home_unlock_luks`, `home_auto_shrink_luks`.
  - LUKS token identity path: `format_luks_token_text`, `luks_validate_home_record`, `home_store_header_identity_luks`.
  - PBKDF policy split: `build_good_pbkdf` vs `build_minimal_pbkdf` (minimal for token-derived high-entropy secrets).
  - Optional lock behavior via env var `SYSTEMD_LUKS_LOCK`.
- **Dependencies**:
  - Dynamic libs: libcryptsetup, libblkid, libfdisk, OpenSSL EVP (all via `dlopen_*` wrappers).
  - Loop/device tooling, mount helpers, fsck/mkfs/resize utilities, sd-device/event, JSON/user-record APIs, kernel keyring.
- **Integration role**:
  - Bridges `UserRecord` policy fields (disk size, cipher, UUIDs, mount options, discard, resize mode, PBKDF config) to concrete block+filesystem operations.
  - Coordinates with mount code (`homework-mount.c`), password cache, and identity reconciliation paths.
- **Risks**:
  - Large state machine with many partial-failure edges (loop/DM/mount/partition rewrite sequencing).
  - Resize path mixes GPT, loop sizing, LUKS payload offsets, and fs-specific online/offline rules; error handling correctness is critical.
  - Security-sensitive key handling is careful (`erase_and_free`) but complexity raises regression risk.
  - Device/udev timing races mitigated via waits; still operationally sensitive.
- **Study notes**:
  - Best reading order: setup/activate/deactivate -> create -> resize -> token crypto helpers.
  - Track `HomeSetup` flags closely; behavior changes substantially with `HOME_SETUP_ALREADY_ACTIVATED` and resize flags.

## `sources/base-system/systemd/src/home/homework-luks.h`

- **Purpose**: Public interface for LUKS home operations used by other `homework-*` units.
- **Important symbols/config**:
  - Exposes lifecycle APIs, maintenance helpers (`run_fitrim`, `run_fallocate`, `run_mark_dirty*`), and `wait_for_block_device_gone`.
- **Dependencies**:
  - Relies on forward-declared `UserRecord`, `HomeSetup`, `PasswordCache`, `crypt_device`.
- **Integration role**:
  - Defines module boundary for LUKS orchestration from higher-level homed workflows.
- **Risks**:
  - API is broad and flag-heavy; misuse from callers can trigger wrong mode/path combinations.
- **Study notes**:
  - Map each exported function to corresponding implementation branch in `homework-luks.c` before modifying behavior.

## `sources/base-system/systemd/src/home/homework-mount.c`

- **Purpose**: Mount namespace setup and mount movement for home activation, plus optional idmapped mount setup for UID shifting.
- **Important symbols/config**:
  - FS-specific defaults in `mount_options_for_fstype`; override via env `SYSTEMD_HOME_MOUNT_OPTIONS_<FSTYPE>`.
  - Key flows: `home_unshare_and_mount`, `home_move_mount`, `home_shift_uid`.
  - User namespace map generation: `make_home_userns`, `append_identity_range`.
- **Dependencies**:
  - Kernel mount/unshare APIs (`unshare`, `open_tree`, `mount_setattr`, `move_mount`), namespace and mount utility wrappers.
- **Integration role**:
  - Called by LUKS create/activate/resize paths to stage mounts under runtime dir and move to final home path.
- **Risks**:
  - Kernel/filesystem feature variability for idmapped mounts; fallback paths must remain correct.
  - Mount option construction combines defaults + discard + user options; invalid combos can fail activation.
- **Study notes**:
  - Verify behavior on kernels lacking `open_tree`/`mount_setattr` and on filesystems without idmap support.

## `sources/base-system/systemd/src/home/homework-mount.h`

- **Purpose**: Header for mount and UID-shift helpers.
- **Important symbols/config**:
  - Declares `home_mount_node`, `home_unshare_and_mkdir`, `home_unshare_and_mount`, `home_move_mount`, `home_shift_uid`.
- **Dependencies**:
  - Uses shared forward declarations from `homework-forward.h`.
- **Integration role**:
  - Minimal API surface consumed by LUKS/home setup logic.
- **Risks**:
  - None in header itself; risk is contractual drift with implementation.
- **Study notes**:
  - Keep function signatures aligned with mount feature evolution (idmap/mount flags).

## `sources/base-system/systemd/src/home/homework-password-cache.c`

- **Purpose**: Manages cached secrets for home unlock flows, including loading LUKS volume key from kernel keyring.
- **Important symbols/config**:
  - `password_cache_free` securely clears cached key/password vectors.
  - `password_cache_load_keyring` looks up key name `homework-user-<username>` and stores `volume_key`.
- **Dependencies**:
  - Keyring helpers (`request_key`, `keyring_read`), secure memory erase helpers, `UserRecord`.
- **Integration role**:
  - Reduces unlock friction and repeated token interactions; consumed by LUKS password/activation paths.
- **Risks**:
  - Keyring lookup/read failures are non-fatal by design; operational behavior depends on fallback passwords.
- **Study notes**:
  - Check how cache lifetime is managed across command invocations to reason about persistence assumptions.

## `sources/base-system/systemd/src/home/homework-password-cache.h`

- **Purpose**: Defines `PasswordCache` structure and lightweight helpers.
- **Important symbols/config**:
  - Fields: `volume_key`, `volume_key_size`, `pkcs11_passwords`, `fido2_passwords`.
  - Inline `password_cache_contains()` determines “hardware-token-derived” password classification.
- **Dependencies**:
  - `strv_contains` for password membership checks.
- **Integration role**:
  - Shared contract for PBKDF policy decisions in LUKS keyslot management.
- **Risks**:
  - Password equality checks are plain string matching; correctness depends on canonicalized cached values.
- **Study notes**:
  - Understand this helper before changing keyslot PBKDF tuning logic.

## `sources/base-system/systemd/src/home/homework-pkcs11.c`

- **Purpose**: PKCS#11 callback used to authenticate to token and decrypt stored key material into a password.
- **Important symbols/config**:
  - `pkcs11_callback` handles protected auth path, PIN-required login, retry semantics, decrypt operation.
  - Maps PKCS#11 outcomes to meaningful errno-style signals (`-ENOLCK`, `-ETOOMANYREFS`, `-EUCLEAN`, etc.).
- **Dependencies**:
  - `p11-kit`/PKCS#11 API, pkcs11 utility helpers, base64 encoding.
- **Integration role**:
  - Feeds decrypted passwords into password cache / unlock flows for LUKS operations.
- **Risks**:
  - Incorrect PIN retry handling can push token toward lockout; error mapping is security- and UX-critical.
- **Study notes**:
  - Confirm token policy branches (protected path vs PIN) when integrating new authentication UX.

## `sources/base-system/systemd/src/home/homework-pkcs11.h`

- **Purpose**: PKCS#11 callback contract and data carrier definition.
- **Important symbols/config**:
  - `struct pkcs11_callback_data` links user records, encrypted key blob, and decrypted password output.
  - Callback declarations guarded by `#if HAVE_P11KIT`.
- **Dependencies**:
  - Depends on PKCS#11 types and `homework-forward.h`.
- **Integration role**:
  - Connects token iteration utility code with homed’s secret extraction logic.
- **Risks**:
  - Conditional compilation means feature availability varies by build config.
- **Study notes**:
  - Validate call sites for graceful behavior when `HAVE_P11KIT` is disabled.

## `sources/base-system/systemd/src/home/homework-quota.c`

- **Purpose**: Applies user home size policy as filesystem quota (btrfs qgroup or classic UID quota), with auto-detection.
- **Important symbols/config**:
  - `home_update_quota_btrfs`, `home_update_quota_classic`, `home_update_quota_auto`.
  - Uses `h->disk_size`; no-op when unset (`UINT64_MAX`).
- **Dependencies**:
  - `quotactl` wrappers, btrfs quota helpers, fs type detection via `statfs`.
- **Integration role**:
  - Enforces size constraints at filesystem layer for non-LUKS and/or mounted-home contexts.
- **Risks**:
  - Backend-specific semantics and units (`QIF_DQBLKSIZE`, qgroup behavior) can cause mismatch if assumptions drift.
  - Auto mode fails on unsupported fs/subvolume state by design.
- **Study notes**:
  - Compare quota behavior with LUKS-image sizing policy to avoid conflicting limits.

## `sources/base-system/systemd/src/home/homework-quota.h`

- **Purpose**: Header exposing quota update functions.
- **Important symbols/config**:
  - Declares explicit backend functions and auto-selector.
- **Dependencies**:
  - Shared forward declarations only.
- **Integration role**:
  - Simple API surface for callers needing quota enforcement.
- **Risks**:
  - Minimal; mostly interface stability concern.
- **Study notes**:
  - Keep error semantics consistent with callers that may treat quota failures as hard/soft errors.

