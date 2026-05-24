# Research: sources/base-system/systemd/src/core/emergency-action.c

Source group: `group-008610-5e86a6cdd7a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dynamic-user.c`
- **Purpose:** Implements allocation, realization, persistence, lookup, and teardown of dynamic UID/GID identities used by units/services.
- **Important symbols/configuration:** `DynamicUser`, `DynamicCreds`, `UID_CLAMP_INTO_RANGE`, `pick_uid()`, `dynamic_user_realize()`, `dynamic_user_push()/pop()` (AF_UNIX datagram state store), `/run/systemd/dynamic-uid/$UID` lock files, refcount path (`dynamic_user_unref/destroy`), reload persistence (`dynamic_user_serialize/deserialize`).
- **Dependencies:** `hashmap`, NSS lookups (`getpwnam/getpwuid/getgrnam/getgrgid` wrappers), IPC cleanup checks (`search_ipc`), socket fd passing (`send_one_fd_iov/receive_one_fd_iov`), locking (`posix_lock`, `flock`), manager lifecycle.
- **Integration role:** Core bridge between unit-level credential requests and globally coordinated UID/GID assignment; survives daemon reload by serializing socket fds; prevents collisions via lockfiles + name/uid lookup rules.
- **Risks:** Complex multi-process locking (POSIX lock on socket + BSD lock on UID file) is race-sensitive; stale lockfile edge cases; static user/group name collision handling (`-EILSEQ`) may surprise callers; 100-try UID search can fail under exhaustion (`-EBUSY`).
- **Study notes:** The storage socket acts as single-source-of-truth state machine (`empty` / `uid-only` / `uid+lockfd`), enabling PID1 and children to coordinate without shared memory.

## `dynamic-user.h`
- **Purpose:** Public core API/types for dynamic identity management.
- **Important symbols/configuration:** `DynamicUser` (manager pointer, refcount, socket pair, flexible `name[]`), `DynamicCreds` (user/group pair), lifecycle APIs (`*_unref`, `*_destroy`, `*_close`, `*_done`), lookup/serialization APIs.
- **Dependencies:** `core-forward.h` type forward declarations (`Manager`, `FDSet`, etc.).
- **Integration role:** Contract consumed by execution/service paths needing dynamic users/groups and reload-safe persistence.
- **Risks:** API has multiple teardown variants with different semantics; misuse can leak sockets/locks or drop active users too early.
- **Study notes:** Header comment is important: one `DynamicUser` represents both UID+GID under one name; differing user/group names require `DynamicCreds`.

## `efi-random.c`
- **Purpose:** Restricts visibility/modifiability of EFI loader entropy-related variable (`LoaderSystemToken`).
- **Important symbols/configuration:** `lock_down_efi_variables()`, `EFIVAR_PATH(EFI_LOADER_VARIABLE_STR("LoaderSystemToken"))`, `chattr_fd(..., FS_IMMUTABLE_FL)` then `fchmod(..., 0600)`.
- **Dependencies:** efivars path macros, chattr helpers, logging.
- **Integration role:** Hardening step to reduce information leakage to unprivileged users.
- **Risks:** Best-effort only; failures are logged and ignored, so protection may be absent on some systems/filesystems.
- **Study notes:** Function intentionally tolerates missing variable (`ENOENT`) and continues boot/runtime.

## `efi-random.h`
- **Purpose:** Declaration surface for EFI variable lockdown routine.
- **Important symbols/configuration:** `void lock_down_efi_variables(void);`
- **Dependencies:** none beyond inclusion.
- **Integration role:** Allows manager/core startup code to invoke EFI hardening without depending on implementation file.
- **Risks:** Minimal; single-function API.
- **Study notes:** Keep an eye on where it is called in boot/init path to understand effective hardening coverage.

## `emergency-action.c`
- **Purpose:** Executes configured emergency actions (exit/reboot/poweroff/kexec/halt variants, normal/force/immediate).
- **Important symbols/configuration:** `EmergencyAction` string table, `log_and_status()`, `emergency_action()`, `parse_emergency_action()`, flags gating (`WARN`, `SLEEP_5S`, `IS_WATCHDOG`), manager objective mutations vs target jobs.
- **Dependencies:** manager job engine, special targets (`SPECIAL_*`), reboot helpers (`raw_reboot`, `update_reboot_parameter_and_warn`), container/virt detection.
- **Integration role:** Central policy executor for watchdog failures/timeouts and similar fatal conditions.
- **Risks:** Immediate actions call `sync()` and `reboot()` directly; subtle behavior differences between system manager, user manager, and container mode (`exit` rewritten to poweroff on system host).
- **Study notes:** Shutdown-target-active short-circuit avoids conflicting emergency requests during ongoing shutdown.

## `emergency-action.h`
- **Purpose:** Defines emergency action enums/flags and parser/executor APIs.
- **Important symbols/configuration:** `EmergencyAction` enum ordering (user-scope cutoff via `_EMERGENCY_ACTION_LAST_USER_ACTION`), `EmergencyActionFlags`, `parse_emergency_action()`.
- **Dependencies:** `core-forward.h`, errno constants.
- **Integration role:** Shared contract for config parsing and runtime execution paths.
- **Risks:** Enum ordering is semantically used for scope checks; reordering would break `parse_emergency_action()` logic.
- **Study notes:** User runtime scope rejects actions above `EXIT_FORCE` with `-EOPNOTSUPP`.

## `exec-credential.c`
- **Purpose:** End-to-end credential materialization for executed units: ingest (`LoadCredential=`/`ImportCredential=`/`SetCredential=`), optional decrypt, store in per-unit read-only credential directory, and refresh across namespaces.
- **Important symbols/configuration:**  
  - Data models: `ExecLoadCredential`, `ExecSetCredential`, `ExecImportCredential`.  
  - Builders: `exec_context_put_*`.  
  - Setup flow: `exec_setup_credentials()` → `setup_credentials_internal()` → `acquire_credentials()`.  
  - Source resolution: absolute path / inherited name / directory recurse / glob import.  
  - Security limits: `CREDENTIAL_SIZE_MAX`, `CREDENTIAL_ENCRYPTED_SIZE_MAX`, `CREDENTIALS_TOTAL_SIZE_MAX`.  
  - Decrypt paths: direct TPM-capable decrypt vs IPC decrypt (`always_ipc` when device access may be restricted).  
  - Mount strategy: dedicated credentials fs with read-only reconfigure, fallback to plain dir if lacking mount privileges.  
  - Runtime refresh: `unit_refresh_credentials()` with namespace helper child and mount exchange.
- **Dependencies:** file/mount/ns utilities, ACL/ownership helpers, credential crypto IPC, glob/recurse helpers, cgroup policy inspection, manager/unit execution context.
- **Integration role:** Critical execution-time security boundary: prepares immutable(ish) credential view scoped to unit and readable by target uid with minimal privilege exposure.
- **Risks:**  
  - Many branching paths (filesystem vs socket source, encrypted vs plaintext, mountfs vs plain dir) increase edge-case complexity.  
  - Fallback from ACL to chown depends on read-only mount/dir guarantees.  
  - Namespace refresh protocol depends on socket handshakes and child exit discipline (`-EPROTO` paths).  
  - Kernel workaround comments indicate behavior tied to kernel bugs/revisions.
- **Study notes:** Credential precedence is intentional: load/import first, then set-credentials as defaults only when ID not already present (no overwrite).

## `exec-credential.h`
- **Purpose:** Public API/types for credential configuration, setup, teardown, and refresh.
- **Important symbols/configuration:** structs for load/set/import credentials, `exec_setup_credentials()`, `unit_refresh_credentials()`, helper predicates (`exec_params_need_credentials`, `exec_context_has_credentials`), path helpers.
- **Dependencies:** `core-forward.h`.
- **Integration role:** Used by exec pipeline and unit management code to invoke credential preparation and lifecycle operations.
- **Risks:** Callers must honor lifecycle ordering (`destroy`/refresh timing) to avoid stale mounts or missing credentials.
- **Study notes:** API clearly separates context mutation (`put_*`) from runtime materialization (`exec_setup_credentials`).

## `exec-invoke.h`
- **Purpose:** Declares main process invocation entry point for unit commands.
- **Important symbols/configuration:** `exec_invoke(...)` signature linking command, context, params, runtime, cgroup context, and exit status.
- **Dependencies:** `core-forward.h` for opaque types.
- **Integration role:** Top-level integration node where credential setup and dynamic user handling are expected to be consumed indirectly through `ExecContext/ExecParameters`.
- **Risks:** Header-only view; behavior depends on implementation not shown here.
- **Study notes:** Useful anchor for tracing how `exec-credential` and dynamic identity logic are actually applied during spawn.

