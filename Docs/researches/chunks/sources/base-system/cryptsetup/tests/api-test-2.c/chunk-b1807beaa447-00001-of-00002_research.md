# Chunk Research: `sources/base-system/cryptsetup/tests/api-test-2.c` (chunk `b1807beaa447-00001-of-00002`)

## Scope
- Source file: `sources/base-system/cryptsetup/tests/api-test-2.c`
- Analyzed byte range: `0..262144` only
- Approximate line coverage in decoded chunk: `1..5914`
- Chunk ends mid-statement inside `KeyslotContextAndKeyringLink`.

## High-Level Purpose
This chunk contains a large portion of cryptsetup API tests focused on LUKS2 behavior (with some LUKS1/convert paths), including:
- Device/test fixture setup and teardown
- LUKS2 format/load/activate/deactivate/suspend/resume flows
- Header backup/restore and detached header paths
- Token registration and token-based activation flows
- PBKDF and keyslot behavior checks
- Reencryption API validation and state-machine checks
- Keyring integration tests (conditional on kernel keyring support)

The code is test harness logic, not production cryptsetup implementation.

## Visible Configuration/Data

### Compile-time gates
- `#if KERNEL_KEYRING`: enables Linux keyring syscall wrappers and keyring-specific tests/cleanup.
- `#if HAVE_DECL_DM_TASK_RETRY_REMOVE`: toggles `dmsetup remove --retry` usage.
- Additional feature gates appear in chunked test bodies (e.g., reencryption sections), but their final wiring in `main` is outside this chunk.

### Constants and test fixtures
- Device names and mapper aliases:
  - `CDEVICE_1`, `CDEVICE_2`, `H_DEVICE`, `L_DEVICE_*`, `L_PLACEHOLDER`, `DEVICE_EMPTY`, `DEVICE_ERROR`
- Image/header/test files:
  - `IMAGE1`, `IMAGE_EMPTY`, `IMAGE_EMPTY_SMALL`, `IMAGE_EMPTY_SMALL_2`, `EMPTY_HEADER`, `BACKUP_FILE`, `REQS_LUKS2_HEADER`, `NO_REQS_LUKS2_HEADER`, `IMAGE_PV_LUKS2_SEC`
- Keys/passphrases:
  - `KEY1`, `KEY2`, `PASSPHRASE`, `PASSPHRASE1`, `PASS0..PASS8`, `KEYFILE1`, `KEYFILE2`
- Keyring descriptors:
  - `TEST_KEYRING_USER(_NAME)`, `TEST_KEYRING_SESSION(_NAME)`, `TEST_KEY_VK_*`, `KEY_DESC_TEST0/1`
- Conversion fixtures:
  - `CONV_DIR` and many `CONV_*` file names for LUKS1/LUKS2 conversion scenarios.

### Global state
- Runtime globals: `cd`, `cd2` (`struct crypt_device *`), loop/dev path pointers (`DEVICE_1..DEVICE_6`, `THE_LOOP_DEV`, etc.), `_fips_mode`.
- PBKDF defaults cached globally via `get_luks_pbkdf_defaults()`:
  - `default_luks1_hash`, `default_luks1_iter_time`
  - `default_luks2_pbkdf`, `default_luks2_iter_time`, `default_luks2_memory_kb`, `default_luks2_parallel_threads`
- Minimal “fast test” PBKDF profiles:
  - `min_pbkdf2` (`pbkdf2`, low iterations)
  - `min_argon2` (`argon2id`, low cost)

## Key Helpers and Infrastructure

### Resource/setup helpers
- `cpus_online()`: cached online CPU count.
- `adjusted_pbkdf_memory()`: scales memory target based on host RAM.
- `get_luks2_offsets(...)`: derives header and payload offsets, with alignment rules.
- `get_luks_pbkdf_defaults()`: reads cryptsetup defaults for LUKS1/LUKS2 PBKDFs.
- `_setup()`: creates temporary loop/image fixtures, dm devices, unpacks artifacts, probes env support, sets logging callback, initializes PBKDF defaults.
- `_cleanup()` and `_cleanup_dmdevices()`: remove mapper devices, detach loops, delete temporary files, unlink keyrings where applicable.

### Keyring syscall wrappers (`KERNEL_KEYRING`)
- Wrappers around `add_key`, `request_key`, `keyctl` operations.
- Helpers to locate/unlink dm-crypt volume keys in keyrings:
  - `_kernel_key_by_segment(_and_type)`
  - `_drop_keyring_key*`
  - `_volume_key_in_keyring`

### Token callbacks
- `test_open`, `test_open_pass`, `test_open_pass1`: token open handlers returning passphrase buffers.
- `test_validate`: token validation callback checking a marker in JSON.

## Primary Test Functions in This Chunk

From this byte range, these top-level test routines are fully present:
- `UseLuks2Device`
- `SuspendDevice`
- `AddDeviceLuks2`
- `Luks2MetadataSize`
- `UseTempVolumes`
- `Luks2HeaderRestore`
- `Luks2HeaderLoad`
- `Luks2HeaderBackup`
- `ResizeDeviceLuks2`
- `TokenActivationByKeyring`
- `Tokens`
- `LuksConvert`
- `Pbkdf`
- `Luks2KeyslotAdd`
- `Luks2KeyslotParams`
- `Luks2ActivateByKeyring`
- `Luks2Requirements`
- `Luks2Integrity`
- `Luks2Refresh`
- `Luks2Flags`
- `Luks2Reencryption`
- `LuksKeyslotAdd`
- `VolumeKeyGet`

Partially present (truncated by chunk boundary):
- `KeyslotContextAndKeyringLink` (starts in this chunk, continues in chunk 2)

## Visible Cryptsetup API Surface (Observed in Chunk)
The following API families are actively exercised here:
- Context lifecycle and metadata:
  - `crypt_init`, `crypt_init_by_name`, `crypt_init_by_name_and_header`, `crypt_init_data_device`, `crypt_load`, `crypt_free`
- Formatting/conversion/repair:
  - `crypt_format`, `crypt_convert`, `crypt_repair`, `crypt_wipe`, `crypt_zero`
- Activation and runtime device operations:
  - `crypt_activate_by_passphrase`, `crypt_activate_by_volume_key`, `crypt_activate_by_keyfile(_offset)`, `crypt_activate_by_keyring`, `crypt_activate_by_token(_pin)`, `crypt_activate_by_keyslot_context`
  - `crypt_deactivate`, `crypt_suspend`, `crypt_resume_by_*`, `crypt_resize`, `crypt_status`, `crypt_get_active_device`
- Header and detached metadata:
  - `crypt_header_backup`, `crypt_header_restore`, `crypt_header_is_detached`, `crypt_set_data_device`, `crypt_set_data_offset`, `crypt_set_metadata_size`, `crypt_get_metadata_size`
- Keyslots and volume key operations:
  - `crypt_keyslot_add_*`, `crypt_keyslot_change_by_passphrase`, `crypt_keyslot_destroy`, `crypt_keyslot_status`, `crypt_keyslot_get_*`, `crypt_keyslot_set_*`
  - `crypt_volume_key_get`, `crypt_volume_key_get_by_keyslot_context`, `crypt_volume_key_verify`, `crypt_volume_key_keyring`
- PBKDF configuration:
  - `crypt_set_pbkdf_type`, `crypt_get_pbkdf_default`, `crypt_get_pbkdf_type(_params)`, `crypt_set_iteration_time`
- Tokens:
  - `crypt_token_register`, `crypt_token_json_set/get`, `crypt_token_assign_keyslot`, `crypt_token_unassign_keyslot`, `crypt_token_status`, `crypt_token_is_assigned`, `crypt_token_luks2_keyring_set/get`, `crypt_token_max`
- Reencryption:
  - `crypt_reencrypt_init_by_passphrase`, `crypt_reencrypt_init_by_keyslot_context`, `crypt_reencrypt_run`, `crypt_reencrypt_status`
- Label/flags/info queries:
  - `crypt_set_label`, `crypt_get_label`, `crypt_get_subsystem`, `crypt_persistent_flags_get/set`, plus getters for cipher/UUID/offset/sector/key sizes.

## Control Flow Patterns

### Test harness flow (within visible chunk)
- Each suite generally follows:
  1. Create/init target device context and optional detached metadata layout.
  2. Apply fast PBKDF or explicit PBKDF params for deterministic/fast test runs.
  3. Add one or more keyslots/tokens.
  4. Execute API under test with expected success/failure assertions (`OK_`, `EQ_`, `FAIL_`, `GE_`, `NOTFAIL_`).
  5. Validate side effects (status, keyslot state, token linkage, header state, keyring presence).
  6. Deactivate/free and teardown fixture artifacts.

### Environment-conditional branches
- FIPS mode:
  - `set_fast_pbkdf()` uses PBKDF2 instead of Argon2 in FIPS.
- Kernel keyring support:
  - Keyring tests guarded by `KERNEL_KEYRING` and runtime `t_dm_crypt_keyring_support()`.
  - If unsupported, many tests print warnings and skip keyring-specific assertions.
- Suspend/resume support:
  - If `crypt_suspend` returns `-ENOTSUP`, resume tests are skipped in-place.

### Reencryption state-machine checks
- `Luks2Reencryption` validates many invalid/valid combinations:
  - incompatible cipher/mode/key sizes
  - invalid hotzone/offset/alignment parameters
  - illegal state transitions (already running, wrong active mapping, bad context)
  - context-creation variants (passphrase vs keyslot-context)
  - status transitions (`NONE`, `CLEAN`, etc.)

## External/Local Dependencies
- libc/syscalls: `sysconf`, `mkstemp`, `snprintf`, `stat`, `remove`, `syscall`, etc.
- Linux keyring syscalls when enabled (`__NR_add_key`, `__NR_keyctl`, `__NR_request_key`).
- shell/system utilities invoked by harness helpers:
  - `dd`, `dmsetup`, `modprobe`, `rmmod`, `tar`, `xz`, `cp`, `rm`
- local test harness utilities/macros (from `api_test.h` or local test infra):
  - `OK_`, `FAIL_`, `EQ_`, `GE_`, `NOTFAIL_`, `_system`, `loop_attach/detach/device`, `create_dmdevice_over_loop`, `t_*` capability helpers, `prepare_keyfile`, `fips_mode`, etc.

## Risks and Notable Findings in This Chunk
- Global mutable state:
  - Heavy reliance on globals (`cd`, `cd2`, device path globals, default pbkdf globals) can create inter-test coupling if setup/cleanup partially fails.
- Environment brittleness:
  - Tests assume availability of dm-crypt, loop devices, keyring syscalls, and various command-line tools.
- Side-effect-heavy setup:
  - `_setup()` and `_cleanup()` perform destructive file/device operations; failures can leak state across runs.
- Tracked known issue in test comments:
  - In keyring + reencryption path, comment indicates expected bug: reencryption path does not unlink second VK (`// BUG: Reencryption code does not unlink the second VK`).
- Potential typo-like API names observed in chunk text:
  - `crypt_persistent_flasgs_get/set` appears in raw symbol extraction alongside `crypt_persistent_flags_get/set`; confirm in full-source context whether misspelling is intentional test artifact, macro alias, or dead text.

## Unresolved Cross-Chunk References (Must Be Continued in Chunk 2)
1. `KeyslotContextAndKeyringLink` is incomplete in this chunk.
- It is truncated during a `crypt_reencrypt_init_by_passphrase(...)` call at chunk end.
- Remaining assertions/cleanup/finalization and any additional sub-scenarios are outside this range.

2. File-level tail not visible here:
- `_crypt_load_check`, `Luks2Repair`, `int_handler`, and `main` are beyond this chunk boundary.
- Therefore, exact execution order and full test registration/invocation sequence cannot be confirmed from this chunk alone.

3. Final reconciliation of reencryption/keyring expectations:
- Some behavior narratives begin in this chunk and likely conclude with additional checks after line 5914.

## Byte-Range Compliance Notes
- This report is derived strictly from bytes `0..262144` of `api-test-2.c`.
- No claims are made about code beyond the visible chunk except as explicit “unresolved cross-chunk” handoff items.
