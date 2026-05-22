# Chunk Research Report

- Source: `sources/base-system/cryptsetup/tests/api-test-2.c`
- Chunk: `chunk-b1807beaa447-00002-of-00002`
- Byte range: `262144-275386`
- Scope note: analysis is restricted to visible code in this byte slice only.

## Visible Structure In This Chunk

This chunk contains:
1. Tail section of `Luks2Reencryption` test logic (function start is in previous chunk), including multiple sub-scenarios around keyring-linked volume keys and reencryption/decryption/encryption activation.
2. Helper `_crypt_load_check(struct crypt_device *_cd)` with `HAVE_BLKID` conditional behavior.
3. Full `Luks2Repair(void)` test.
4. Signal handler `int_handler`.
5. `main(int argc, char *argv[])` with argument parsing, setup, and ordered `RUN_()` test dispatch.

## APIs, Config, and Data Observed

## libcryptsetup / LUKS APIs
- `crypt_init`, `crypt_format`, `crypt_set_pbkdf_type`, `crypt_keyslot_add_by_volume_key`, `crypt_keyslot_add_by_key`.
- Reencryption APIs: `crypt_reencrypt_init_by_passphrase`, `crypt_reencrypt_run`.
- Activation APIs: `crypt_activate_by_passphrase`, `crypt_activate_by_keyslot_context`, `crypt_deactivate`.
- Keyslot context APIs: `crypt_keyslot_context_init_by_vk_in_keyring`, `crypt_keyslot_context_free`.
- Keyring link API: `crypt_set_keyring_to_link`.
- Load/repair APIs: `crypt_load`, `crypt_repair`, `crypt_metadata_locking`.
- Debug level API in `main`: `crypt_set_debug_level(_debug ? CRYPT_DEBUG_JSON : CRYPT_DEBUG_NONE)`.

## Kernel keyring / keyutils interactions
- `request_key("user", ..., NULL, 0)` checks whether linked VK keys are present.
- `keyctl_read` + byte mutation + `keyctl_update` intentionally corrupts a key and validates auth failure (`-EPERM`).
- `_drop_keyring_key_from_keyring_name(...)` removes linked key(s) to test failure/re-link behavior.

## Test harness and process APIs
- Assertion-style wrappers: `OK_`, `EQ_`, `FAIL_`, `NOTFAIL_`, `GE_`, `CRYPT_FREE`, `RUN_`.
- Device/test setup helpers: `_cleanup_dmdevices`, `create_dmdevice_over_loop`, `_cleanup`, `_setup`, `register_cleanup`.
- Process/OS: `getuid`, `getenv`, `exit`, `sigaction`, `snprintf`, `printf`, `_system`.

## Compile-time/runtime configuration gates
- `#if KERNEL_KEYRING && USE_LUKS2_REENCRYPTION`: reencryption test registration in `main` and keyring-specific test logic fallback warning in function tail.
- `#if HAVE_BLKID`: `_crypt_load_check` delegates to `crypt_load(..., CRYPT_LUKS, NULL)`, otherwise returns `-ENOTSUP`.
- `#ifndef NO_CRYPTSETUP_PATH`: test refuses to run when `CRYPTSETUP_PATH` is set.

## Important data values and constants used
- Ciphers/modes: `"aes"`, `"cbc-essiv:sha256"`, `"xts-plain64"`.
- Reencryption modes/flags: `CRYPT_REENCRYPT_ENCRYPT`, `CRYPT_REENCRYPT_DECRYPT`, `CRYPT_REENCRYPT_INITIALIZE_ONLY`.
- Resilience/hash for reencryption params: `"checksum"`, `"sha256"`.
- Keyring/user symbols: `TEST_KEY_VK_USER`, `TEST_KEY_VK_USER2`, `TEST_KEY_VK_USER_NAME`, `TEST_KEY_VK_USER2_NAME`, `keyring_in_user_id`, `keyring_in_user_str_id`.
- Device symbols: `CDEVICE_1`, `L_DEVICE_OK`, `H_DEVICE`, `DEVICE_6`, `DMDIR ...`.

## Control Flow and Behavioral Intent

## 1) Tail of reencryption scenario (entry truncated)
- Visible opening lines show finalization of an earlier subtest: reencryption run, activation by passphrase expected `0`, exactly one linked key expected present, then deactivate/free.
- Since the function entry is missing, initialization assumptions for this first tail segment are cross-chunk.

## 2) Reencryption: reactivation using two linked keys
- Fresh format on `L_DEVICE_OK` with LUKS2 and PBKDF setup.
- Adds two keyslots (`crypt_keyslot_add_by_volume_key` and `crypt_keyslot_add_by_key`), initializes reencryption with `INITIALIZE_ONLY`.
- Links two kernel key names via `crypt_set_keyring_to_link`.
- Passphrase activation is expected to populate both linked keyring entries.
- Builds keyslot contexts from key names and validates argument/error behavior:
  - `device=NULL` + single context -> `-ESRCH`.
  - invalid `context2`-only placements -> `-EINVAL`.
  - dual contexts succeed with and without mapping name.
- Drops linked keys, expects activation-by-context to fail, re-activates by passphrase to re-link, then context activation succeeds again.
- Corrupts linked key bytes with `keyctl_update`; subsequent activation fails `-EPERM`.

## 3) Decryption mode: reactivation using linked keys
- Re-formats device and initializes reencryption with `mode = CRYPT_REENCRYPT_DECRYPT` and `INITIALIZE_ONLY`.
- After passphrase activation, exactly one linked key expected to exist (second should not be linked in this mode/path).
- Validates context activation success/failure behavior before and after key drop.
- Re-activation by passphrase re-establishes expected link state.
- Corrupt key material again drives `-EPERM` on context activation.

## 4) Encryption mode on split header/data devices
- Recreates DM devices, uses `H_DEVICE` for header and `L_DEVICE_OK` as `params2.data_device` with sector size 512.
- Reencryption params are replaced with designated initializer for encryption mode and checksum resilience.
- Initialization and activation behavior mirror decryption scenario: one linked key expected, drop/relink cycle, then corruption-induced `-EPERM`.
- Frees both keyslot contexts at end and cleans DM devices.

## 5) `_crypt_load_check` helper
- If blkid support is built in: returns `crypt_load(_cd, CRYPT_LUKS, NULL)`.
- Else returns `-ENOTSUP` so tests can still compile and assert behavior around unsupported detection.

## 6) `Luks2Repair` test
- Builds a rollback command restoring `DEVICE_6` from backup image via `dd`.
- Sequence repeated twice (normal and metadata-locking disabled):
  - Initialize device.
  - Expect ambiguous signature load failure through `_crypt_load_check`.
  - Ensure `crypt_repair(..., CRYPT_LUKS1, ...)` fails.
  - Ensure explicit `CRYPT_LUKS2` repair succeeds and load succeeds.
  - Roll back and ensure autodetect (`CRYPT_LUKS`) repair path succeeds as well.
- Explicitly checks that disabling metadata locking does not alter repair behavior.

## 7) `main`
- Enforces root requirement (`getuid()!=0 -> exit 77`).
- Rejects environment when `CRYPTSETUP_PATH` is set (unless compile flag disables check).
- Parses `-v/--verbose` and `--debug`; debug implies verbose.
- Installs SIGINT/SIGTERM handlers that increment `_quit`.
- Registers cleanup callback; runs `_cleanup` before setup.
- Initializes test devices via `_setup`; exits 77 on setup failure.
- Sets debug verbosity and runs an ordered list of tests using `RUN_`.
- `Luks2Repair` is intentionally last because it disables metadata locking.

## Dependencies

## Internal dependencies (from other parts of file/chunks)
- Globals/locals referenced but not defined in this slice include: `cd`, `params2`, `pbkdf`, `rparams`, `kc`, `kc2`, `linked_kid`, `linked_kid2`, `vk_len`, `vk_buf`, `_quit`, `_verbose`, `_debug`, `r_header_size`, many device/key constants.
- Helper functions/macros defined elsewhere: `_drop_keyring_key_from_keyring_name`, `_cleanup_dmdevices`, `create_dmdevice_over_loop`, `_system`, `_cleanup`, `_setup`, `register_cleanup`, `RUN_`, and assertion wrappers.

## External/system dependencies
- libcryptsetup build features (`HAVE_BLKID`, reencryption support).
- kernel keyring services (`request_key`, `keyctl_*`) and compile-time `KERNEL_KEYRING`.
- dm/loop test infrastructure and root privileges.

## Risks and Edge Cases Noted

1. Partial-chunk truncation at the start
- The chunk begins mid-statement (`&rparams), 2);`), so one subtest’s setup and invariants are not visible here. Interpretation of that specific subtest is incomplete without previous chunk context.

2. Behavior coupled to compile flags
- Significant test paths are compiled out without `KERNEL_KEYRING` or `USE_LUKS2_REENCRYPTION`; `_crypt_load_check` changes semantics when `HAVE_BLKID` is off.

3. Environment sensitivity
- Tests require root and controlled env (`CRYPTSETUP_PATH` unset), plus functioning dm/loop devices.

4. Keyring mutation side effects
- Intentional `keyctl_update` corruption validates rejection paths, but can complicate debugging if cleanup/drop operations fail or names collide with existing user keyring state.

5. Shell rollback command construction
- `snprintf` command embeds `DEVICE_6` into a shell string for `_system`; correctness depends on safe constant values and shell execution behavior.

## Unresolved Cross-Chunk References

The following references are required to fully understand semantics but are outside this byte slice:
- Start and signature of the enclosing reencryption test function (the first visible lines are continuation only).
- Definitions of all test constants/macros (`TEST_KEY_*`, `CDEVICE_1`, `DEVICE_6`, `IMAGE_PV_LUKS2_SEC`, `DMDIR`, etc.).
- Type/initial values of shared structs and buffers (`params2`, `pbkdf`, `rparams`, `vk_buf`).
- Exact behavior of helper wrappers/macros (`OK_`, `EQ_`, `FAIL_`, `NOTFAIL_`, `GE_`, `CRYPT_FREE`, `RUN_`) and helper functions (`_system`, `_setup`, `_cleanup*`).
- Whether `_quit` is consumed by currently running tests (handler increments it here, but read sites are not visible in this chunk).

## High-Level Summary

This chunk covers the end-of-file orchestration and teardown side of `api-test-2.c`: advanced reencryption/keyring-link activation checks (including key corruption failure paths), LUKS2 repair behavior validation (with/without metadata locking), and the full test program `main` that enforces prerequisites and executes the suite in strict order.
