# Research: sources/base-system/systemd/src/core/org.freedesktop.systemd1.policy.in

Source group: `group-008618-6c509a3c0b8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/core/namespace.c`
**Purpose**
- Implements mount-namespace construction and hardening for units (`setup_namespace()`), including path protections, bind/tmpfs/image mounts, private `/dev`, `/proc`, `/sys`, private tmp handling, and extension overlay refresh.

**Important symbols / configuration**
- Core data model: `MountMode`, `MountEntry`, `MountList`, `MountEntryState`.
- Static policy tables map high-level knobs to mount rules: `protect_*_table`, `apivfs_table`, `private_bpf_no_table`, etc.
- Main pipeline:
  1. Build mount plan (`append_*` helpers),
  2. Normalize/sort/prune (`sort_and_drop_unused_mounts`, `drop_*`),
  3. Enter namespace + root mount setup,
  4. Apply mounts (`apply_mounts` + `apply_one_mount`),
  5. Post-process remount flags (`make_read_only`, `make_noexec`, `make_nosuid`).
- Extension refresh path: `refresh_extensions_in_namespace()` with child/grandchild FD-passing flow for overlay reconfiguration.

**Dependencies**
- Heavy use of systemd internals: mount utilities, path chase/normalize, image/verity/mstack subsystems, PID namespace helpers, SELinux labeling, loop devices, string/strv alloc helpers.
- Linux mount API usage includes legacy `mount(2)` and newer `fsopen/fsconfig/fsmount/move_mount/open_tree`.

**Integration role**
- Backend for many unit sandboxing options (e.g., `ProtectSystem=`, `ProtectHome=`, `PrivateTmp=`, `PrivateDevices=`, `MountAPIVFS=`, extension images/directories).
- Consumes `NamespaceParameters` (from `namespace.h`) provided by higher-level unit execution logic.

**Risks**
- Very high complexity and many fallback branches (privilege-limited/userns/old-kernel paths) increase regression surface.
- Order-sensitive behavior: sorting, duplicate pruning, symlink chasing, and post-remount phases must stay consistent.
- Extension overlay refresh depends on delicate FD lifetime/kernel semantics (explicit note about kernel < 6.15).

**Study notes**
- Read in this order: `setup_namespace()` -> `append_*` builders -> `sort_and_drop_unused_mounts()` -> `apply_mounts()`/`apply_one_mount()`.
- Trace one concrete scenario (e.g., `ProtectSystem=strict + PrivateTmp=disconnected + extension images`) to understand mode interactions.

---

### FILE: `sources/base-system/systemd/src/core/namespace.h`
**Purpose**
- Declares namespace-related policy enums, mount data structures, and APIs used by core execution code.

**Important symbols / configuration**
- Policy enums: `ProtectHome`, `ProtectSystem`, `ProtectProc`, `PrivateBPF`, `PrivateTmp`, `PrivateUsers`, `ProtectControlGroups`, `PrivatePIDs`, etc.
- Configuration carrier: `NamespaceParameters` (central contract for `setup_namespace()`).
- Resource pinning: `PinnedResource` for pre-opened root directory/image/mstack handles.
- Utility APIs: add/free helpers for `BindMount`, `MountImage`, `TemporaryFileSystem`; parsing/stringification declarations for policy enums.

**Dependencies**
- Depends on core forward declarations, runtime scope, image policy/options, varlink mountfsd integration types.

**Integration role**
- Public interface boundary between unit configuration/execution logic and namespace implementation (`namespace.c`).

**Risks**
- `NamespaceParameters` is large and easy to misuse; inconsistent field combinations can produce subtle mount behavior.
- Enum/string-table coupling requires synchronized maintenance across parser/output paths.

**Study notes**
- Treat `NamespaceParameters` as the authoritative checklist for namespace features.
- Cross-reference each field with `setup_namespace()` consumption points.

---

### FILE: `sources/base-system/systemd/src/core/org.freedesktop.systemd1.conf`
**Purpose**
- D-Bus daemon policy for `org.freedesktop.systemd1` bus name: defines which messages are allowed to reach systemd over D-Bus.

**Important symbols / configuration**
- `root` policy: full send/receive and name ownership.
- `default` policy starts with `deny send_destination="org.freedesktop.systemd1"` then whitelists specific interfaces/methods.
- Distinguishes:
  - Broadly readable operations (introspection, status/list/get methods),
  - Potentially privileged operations (start/stop/reload/unit-file/env management) that are allowed at bus-policy level and then further gated elsewhere (typically polkit).

**Dependencies**
- D-Bus policy schema (`busconfig.dtd`); runtime interaction with systemd D-Bus interfaces and polkit checks in service code.

**Integration role**
- First authorization layer before systemd method handlers run.

**Risks**
- Large allowlist is sensitive to drift; new D-Bus methods must be intentionally categorized or clients may get access failures.
- Security posture depends on correct pairing with polkit/server-side auth checks.

**Study notes**
- For any D-Bus method change, review this file and matching polkit action mapping together.

---

### FILE: `sources/base-system/systemd/src/core/org.freedesktop.systemd1.policy.in`
**Purpose**
- Polkit action definitions for privileged systemd-manager operations.

**Important symbols / configuration**
- Actions include: `reply-password`, `manage-units`, `manage-unit-files`, `set-environment`, `reload-daemon`, `bypass-dump-ratelimit`.
- Default auth levels mostly `auth_admin` / `auth_admin_keep`.
- `manage-unit-files` implies `reload-daemon` and `manage-units`.

**Dependencies**
- Polkit policy schema; built/installed with substituted `{{LIBEXECDIR}}` path for helper executable annotation.

**Integration role**
- Second authorization layer (after D-Bus policy allow) for operations that mutate manager state.

**Risks**
- Policy granularity impacts UX and security; implication chains must match real privilege boundaries.
- Template substitution/install path errors could break helper invocation (`reply-password`).

**Study notes**
- Audit together with D-Bus method-to-action mapping in manager code when adding/removing privileged calls.

---

### FILE: `sources/base-system/systemd/src/core/org.freedesktop.systemd1.service`
**Purpose**
- D-Bus activation descriptor for service name `org.freedesktop.systemd1`.

**Important symbols / configuration**
- `Name=org.freedesktop.systemd1`
- `Exec=/bin/false`
- `User=root`

**Dependencies**
- D-Bus service activation mechanism.

**Integration role**
- Acts as a guard/stub: prevents normal activation from launching a separate daemon; real system manager owns the bus name directly.

**Risks**
- Misinterpretation during packaging/debugging (looks nonfunctional by design).
- If bus ownership flow changes, this stub must stay aligned.

**Study notes**
- Treat as intentional “do not auto-spawn” configuration, not a runtime daemon unit.

---

### FILE: `sources/base-system/systemd/src/core/path.c`
**Purpose**
- Implements `.path` unit type: inotify-based file/path monitoring that triggers another unit (typically `.service`).

**Important symbols / configuration**
- Watch mechanics: `path_spec_watch/unwatch/fd_event`, with per-`PathType` inotify masks.
- Trigger evaluation: `path_spec_check_good`, `path_check_good`, `path_enter_waiting/running/dead`.
- Rate limiting: `trigger_limit` defaults (`2s`, burst `200`) in `path_add_extras`.
- State machine: `PATH_DEAD/WAITING/RUNNING/FAILED`, mapped to unit active states.
- Serialization/deserialization support for daemon-reexec persistence.
- Deferred trigger-notify handler to avoid job-install reentrancy assertions.

**Dependencies**
- Core unit/job manager, sd-event loop, inotify helpers, D-Bus error helpers, activation-details framework.

**Integration role**
- One unit type vtable (`path_vtable`) inside PID1/user manager; bridges filesystem events to unit job creation.
- Exports activation metadata via env/pairs (`TRIGGER_PATH`).

**Risks**
- Inotify race windows are mitigated by post-watch recheck but still sensitive under heavy churn.
- Glob/symlink/directory watches can produce spurious or missed semantics if paths are unstable.
- Start-limit and trigger-limit interactions can silently suppress activations.

**Study notes**
- Follow state transitions from `path_start()` and `path_dispatch_io()` first.
- Then inspect notify coupling (`path_trigger_notify_impl`) to understand re-arming behavior.

---

### FILE: `sources/base-system/systemd/src/core/path.h`
**Purpose**
- Public/internal declarations for `.path` unit implementation types and APIs.

**Important symbols / configuration**
- Enums: `PathType`, `PathResult`.
- Structures: `PathSpec` (one watched path), `Path` (unit object state), `ActivationDetailsPath`.
- API declarations for watch/unwatch lifecycle and string-table lookups.
- Cast helpers and exported vtables.

**Dependencies**
- `unit.h` core object model, event source types, activation-details infrastructure.

**Integration role**
- Header contract consumed by parser, bus property code, and `path.c` implementation.

**Risks**
- Struct fields are stateful and tightly coupled to runtime lifecycle (`inotify_fd`, `primary_wd`, `previous_exists`); incorrect initialization/cleanup can leak FDs or mis-trigger.

**Study notes**
- Read alongside `path.c`; semantics are mostly encoded in implementation, header defines shape and invariants.

