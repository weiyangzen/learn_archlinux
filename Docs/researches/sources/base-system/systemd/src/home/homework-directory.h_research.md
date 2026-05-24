# Research: sources/base-system/systemd/src/home/homework-directory.h

Source group: `group-008648-43892dd32e4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/home/homed-manager.c`
- Purpose: Core `systemd-homed` manager implementation; owns daemon startup wiring, home discovery (records/images/devices), key/signature policy, GC, and disk rebalance scheduling.
- Important symbols/config:
  - `KEY_PATHS_NULSTR` search order for `local.private`/`.public` keys.
  - UID policy: `uid_is_home()`, `UID_CLAMP_INTO_HOME_RANGE`, `manager_acquire_uid()` with NSS/IPC/quota collision checks.
  - Discovery paths: `.identity` records in `home_record_dir()`, `.home`/`.homedir` images under `get_home_root()`, GPT `SD_GPT_USER_HOME` block devices.
  - Rebalance state machine entrypoints: `manager_schedule_rebalance()`, `manager_rebalance_now()`, `manager_rebalance_calculate()/apply()`.
- Dependencies/integration: heavily uses `sd-event`, `sd-bus`, `sd-varlink`, `sd-device`; integrates with `Home` objects (`homed-home.*`), bus API (`homed-manager-bus.*`), varlink methods (`homed-varlink.*`), crypto/signature helpers (`user-record-sign.*`, OpenSSL via `crypto-util`), and quota/fs helpers.
- Risks:
  - TOCTOU/event-loss resilience depends on periodic rescans (`IN_Q_OVERFLOW`/SIGUSR1 handling mitigates but does not eliminate races).
  - UID uniqueness check is heuristic (`search_quota()` scans “usual suspects”, not full FS coverage).
  - Signature acceptance policy is strict but operationally sensitive to key deployment/permissions.
  - Rebalance math and concurrent activity handling (`-EBUSY`) can defer work; starvation risk if homes remain busy.
- Study notes: trace call graph from `manager_startup()`; then follow `home_new/home_set_record/home_schedule_operation` in `homed-home.*` to understand state transitions and operation execution.

## FILE: `sources/base-system/systemd/src/home/homed-manager.h`
- Purpose: Public manager contract and state container for homed.
- Important symbols/config:
  - `RebalanceState` enum (`OFF/IDLE/WAITING/PENDING/SHRINKING/GROWING`).
  - `Manager` fields for event loop, bus/varlink, home indexes (`homes_by_*`), key material, deferred event sources, rebalance message queues.
  - Exported APIs: startup, UID augmentation, rescan/GC/rebalance scheduling, record verification/signing, home lookup.
- Dependencies/integration: couples forward decls from `homed-forward.h` with `UserRecord`; shared by manager/bus/varlink/home modules.
- Risks: struct is broad and mutable; invariants (e.g., rebalance queues/state coupling) are implicit, so misuse in other compilation units can cause subtle logic bugs.
- Study notes: map each field to its owner functions in `homed-manager.c` to identify lifecycle invariants.

## FILE: `sources/base-system/systemd/src/home/homed-operation.c`
- Purpose: Operation object allocation, completion bookkeeping, and deferred D-Bus reply emission.
- Important symbols/config:
  - `operation_new()` initializes message ref, `send_fd`, pending result state.
  - `operation_free()` sends success/failure reply when `result >= 0`, then cleans refs/fds/errors.
  - `operation_result()` sets outcome and copies `sd_bus_error`.
- Dependencies/integration: used by home/manager operation scheduler; relies on `sd-bus` reply helpers and `UserRecord` secret lifecycle.
- Risks: double-completion/missed-completion would produce wrong bus behavior; caller must ensure `operation_result()` is set exactly once per logical completion.
- Study notes: inspect where `operation_unref` is called in home operation queues to verify reply timing.

## FILE: `sources/base-system/systemd/src/home/homed-operation.h`
- Purpose: Operation types and data model for queued/immediate home actions.
- Important symbols/config:
  - `OperationType` includes acquire/release/lock/deactivate variants plus `OPERATION_IMMEDIATE`.
  - `Operation` fields: refcount, optional bus message, optional secret, call flags, optional `send_fd`, completion tuple (`result/error/ret`).
  - Helper `operation_result_unref()` for one-shot finalize-and-unref.
- Dependencies/integration: consumed by manager/home logic to serialize or fan out work across homes.
- Risks: shared operation for multi-home actions depends on correct refcounting semantics.
- Study notes: verify `n_ref` increments/decrements around `LockAllHomes()`-style fanout paths.

## FILE: `sources/base-system/systemd/src/home/homed-varlink.c`
- Purpose: Varlink `io.systemd.UserDatabase` backend for homed-provided user/group/membership records.
- Important symbols/config:
  - `LookupParameters` dispatch target for JSON args.
  - Trust gate `client_is_trusted()` (root or owning uid) controls privileged field visibility in `build_user_json()`.
  - Methods: `vl_method_get_user_record`, `vl_method_get_group_record`, `vl_method_get_memberships`.
  - Service isolation via `service` parameter matching `m->userdb_service`; sentinel `NoRecordFound`.
- Dependencies/integration: tied to `Manager` home maps and `manager_get_home_by_name()` alias/realm matching; uses `user_record/group_record` synthesis and varlink JSON dispatch/reply APIs.
- Risks:
  - Authorization is UID-based and intentionally minimal; correctness depends on peer credential integrity.
  - Bulk enumeration paths can be heavy with many homes.
  - Conflicting filters return protocol errors; callers must handle sentinel/error semantics correctly.
- Study notes: cross-check with `manager_bind_varlink()` setup to see how socket/service naming and `SYSTEMD_BYPASS_USERDB` avoid recursion.

## FILE: `sources/base-system/systemd/src/home/homed-varlink.h`
- Purpose: Declares varlink method handlers exported by homed.
- Important symbols/config: three entrypoints for user/group/membership lookup.
- Dependencies/integration: referenced when binding methods in manager varlink server setup.
- Risks: none in header itself; contract stability matters for varlink interface compatibility.
- Study notes: pair with generated interface definitions (`varlink-io.systemd.*.h`) for schema-level view.

## FILE: `sources/base-system/systemd/src/home/homed.c`
- Purpose: Daemon main entry; parses service args, constructs manager, starts manager, enters event loop.
- Important symbols/config:
  - `service_parse_argv()` registers bus implementations (`manager_object`, `log_control_object`).
  - Process `umask(0022)`.
  - Readiness/stopping notifications via `notify_start(...)`.
- Dependencies/integration: thin wrapper around manager lifecycle and `sd_event_loop`.
- Risks: startup failures propagate directly; little retry logic here by design.
- Study notes: main logic is intentionally minimal; deeper behavior is all in manager/home modules.

## FILE: `sources/base-system/systemd/src/home/homed.conf`
- Purpose: Default config template for `[Home]` section.
- Important symbols/config:
  - `DefaultStorage=` and `DefaultFileSystemType=btrfs` shown commented as compile-time defaults.
  - Drop-in workflow via `/etc/systemd/homed.conf.d/`.
- Dependencies/integration: parsed by `manager_parse_config_file()` (not shown in this group).
- Risks: misconfigured defaults affect provisioning behavior globally.
- Study notes: inspect `homed-conf.*` and `homed.conf(5)` for precedence/validation semantics.

## FILE: `sources/base-system/systemd/src/home/homework-blob.c`
- Purpose: Safe reconciliation and replacement of per-user blob directories between embedded identity blobs and system blob store.
- Important symbols/config:
  - `copy_one_blob()` validates filename, manifest hash, regular file type, size cap (`BLOB_DIR_MAX_SIZE`), and rehash-after-copy to detect source mutation.
  - `replace_blob_at()` builds temp destination dir, copies vetted blobs, atomically installs with `install_file(..., INSTALL_REPLACE)`.
  - Public APIs: `home_reconcile_blob_dirs()` and `home_apply_new_blob_dir()`.
- Dependencies/integration: uses `UserRecord->blob_manifest`, blob paths from `home-util`, and temp/install/rm helpers for atomic updates.
- Risks:
  - Manifest omissions or hash mismatch silently skip blobs (integrity-preserving but may surprise callers).
  - Size cap stops further copies once exceeded; partial content may be expected behavior.
- Study notes: important for identity update flows; read alongside embedded identity load/store code for end-to-end reconciliation policy.

## FILE: `sources/base-system/systemd/src/home/homework-blob.h`
- Purpose: Blob reconciliation API declarations.
- Important symbols/config: two entrypoints for reconcile and apply-new operations.
- Dependencies/integration: included by home setup/resize paths.
- Risks: none in header itself.
- Study notes: use as index into blob lifecycle call sites.

## FILE: `sources/base-system/systemd/src/home/homework-cifs.c`
- Purpose: CIFS-backed home setup/activation/creation.
- Important symbols/config:
  - `home_setup_cifs()` parses `cifs_service`, mounts via `/bin/mount -t cifs` with `PASSWD_FD`, supports password fallback loop, and optional subdir creation (`HOME_SETUP_CIFS_MKDIR`).
  - `home_activate_cifs()` runs generic setup/refresh, then moves prepared mount to final home path.
  - `home_create_cifs()` ensures `/sbin/mount.cifs` exists, requires empty target directory, populates baseline content, writes binding.
- Dependencies/integration: depends on generic homework pipeline (`home_setup`, `home_refresh`, `home_move_mount`, `home_populate`) and user-record CIFS fields.
- Risks:
  - Shelling out to `/bin/mount` relies on external helper behavior and environment correctness.
  - Password trial loop can leak timing/attempt count information in logs.
  - Mount option composition includes user-provided extra options; validation is limited here.
- Study notes: verify credential handling path (`memfd` + `PASSWD_FD`) against mount.cifs expectations.

## FILE: `sources/base-system/systemd/src/home/homework-cifs.h`
- Purpose: CIFS homework API declarations.
- Important symbols/config: setup/activate/create function prototypes.
- Dependencies/integration: used by higher-level storage dispatch.
- Risks: none in header itself.
- Study notes: map callers in generic home operation dispatcher.

## FILE: `sources/base-system/systemd/src/home/homework-directory.c`
- Purpose: Local directory/subvolume/fscrypt activation/create/resize flows for non-LUKS storage.
- Important symbols/config:
  - `home_setup_directory()` bind-mounts image path into private workspace, remounts with record mount flags.
  - `home_activate_directory()` runs setup/refresh, extends embedded identity, then moves mount into place.
  - `home_create_directory_or_subvolume()` creates temporary dir/subvolume, optional quota setup, optional uid-shift mount, populates, then atomically renames into final image path.
  - `home_resize_directory()` performs setup, embedded identity reconcile, UID-shift/quota update, blob reconcile, persistence sync.
- Dependencies/integration: btrfs/quota helpers, mount namespace helpers, embedded identity/blob utilities, and generic setup pipeline.
- Risks:
  - Complex multi-step create/resize path spans mount, quota, UID mapping, and metadata reconciliation; error unwinding correctness is critical.
  - Subvolume fallback to plain directory changes quota/isolation characteristics.
- Study notes: follow `home_setup_done()` and undo paths to validate cleanup guarantees on failure.

## FILE: `sources/base-system/systemd/src/home/homework-directory.h`
- Purpose: Directory/subvolume workflow API declarations.
- Important symbols/config: setup/activate/create/resize prototypes.
- Dependencies/integration: used by storage-type dispatcher in homework core.
- Risks: none in header itself.
- Study notes: treat as entrypoint list for directory-like storage behavior.

## FILE: `sources/base-system/systemd/src/home/homework-fido2.c`
- Purpose: Derive a secret from FIDO2 token HMAC and return base64-encoded result.
- Important symbols/config:
  - `fido2_use_token()` maps enrollment metadata (`up/uv/client_pin`) to runtime flags and permission checks.
  - Uses RP ID `"io.systemd.home"` and `fido2_use_hmac_hash(...)`.
  - Compile-time gating with `#if HAVE_LIBFIDO2`.
- Dependencies/integration: consumes `UserRecord` policy + secret token PINs; output is used as effective password material in other unlock flows.
- Risks:
  - Behavior depends on token interactivity permissions; mismatches return specialized errors.
  - If libfido2 unavailable, operation hard-fails with `EOPNOTSUPP`.
- Study notes: check token enrollment path to confirm flag compatibility assumptions (`*_IF_NEEDED` legacy compatibility).

## FILE: `sources/base-system/systemd/src/home/homework-fido2.h`
- Purpose: FIDO2 helper declaration.
- Important symbols/config: `fido2_use_token(...)` prototype.
- Dependencies/integration: used by password/effective-secret acquisition logic.
- Risks: none in header itself.
- Study notes: pair with PKCS#11 analog for full token-secret strategy.

## FILE: `sources/base-system/systemd/src/home/homework-forward.h`
- Purpose: Lightweight forward declarations shared by homework modules.
- Important symbols/config: forward-declares `HomeSetupFlags`, `PasswordCache`, `HomeSetup`.
- Dependencies/integration: avoids heavy includes across homework submodules.
- Risks: type drift if forward decls diverge from concrete definitions.
- Study notes: locate concrete structs/enums in homework core headers before deep debugging.

## FILE: `sources/base-system/systemd/src/home/homework-fscrypt.c`
- Purpose: fscrypt-backed home key management, setup, creation, and password rotation.
- Important symbols/config:
  - Keyring operations: `home_flush_keyring_fscrypt()`, `fscrypt_upload_volume_key()`, descriptor derivation via double-SHA512 (`calculate_key_descriptor`).
  - Slot formats:
    - Legacy v1 (PBKDF2 + AES-CTR, read-only compatibility path).
    - v2 `$v2:...` (PBKDF2 iterations + AES-256-GCM + explicit IV/tag); new writes use v2.
  - Setup path `home_setup_fscrypt()` reads policy descriptor, unlocks via xattr slots (`trusted.fscrypt_slot<N>`), uploads keys (thread + user keyring), then bind-mounts workspace.
  - Create path `home_create_fscrypt()` generates volume key/policy, writes slots, applies quota/population, persists binding.
  - Password change path `home_passwd_fscrypt()` rewrites slots from unlocked key and prunes stale slot xattrs.
- Dependencies/integration: OpenSSL via `crypto-util`, Linux fscrypt ioctls/xattrs/keyctl, generic homework mount/quota/populate flows, `PasswordCache` (PKCS#11/FIDO2 + plain passwords).
- Risks:
  - Security posture depends on slot integrity and keyring hygiene; v1 remains weaker legacy compatibility.
  - Filesystem/kernel capability gates (`ENOLINK` paths) can alter behavior by platform.
  - Multiple secret sources and slot iteration increase complexity; error mapping is subtle (`ENOANO`, `ENOKEY`, etc.).
- Study notes: high-priority file for security review; validate slot parsing/writing invariants and migration behavior from v1 to v2 in tests.

## FILE: `sources/base-system/systemd/src/home/homework-fscrypt.h`
- Purpose: fscrypt workflow API declarations.
- Important symbols/config: setup/create/passwd/keyring-flush prototypes.
- Dependencies/integration: called by higher-level storage operation dispatcher.
- Risks: none in header itself.
- Study notes: use with `homework-fscrypt.c` to map full lifecycle entrypoints.

