# Research: sources/base-system/systemd/src/login/10-systemd-logind-root-ignore-inhibitors.rules.example

Source group: `group-008722-e7a2bbe95863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/login/10-systemd-logind-root-ignore-inhibitors.rules.example`
- **Purpose:** Example Polkit JavaScript rule that grants `root` permission to bypass logind inhibitors for power/sleep actions.
- **Important symbols/config:** Matches action IDs like `org.freedesktop.login1.*-ignore-inhibit`; returns `polkit.Result.YES` when `subject.user == "root"`. Enabled by symlink into `/etc/polkit-1/rules.d/`.
- **Dependencies:** Polkit rule engine + logind D-Bus action names.
- **Integration role:** Authorization layer counterpart to logind’s `polkit_action_ignore_inhibit` actions (defined in `logind-action.c`).
- **Risks:** Broad privilege escalation for root over inhibitor safety checks; if copied without review, can bypass app/session protection during shutdown/suspend.
- **Study notes:** Keep this aligned with exact action IDs exposed by current logind; mismatch silently weakens expected behavior.

### `sources/base-system/systemd/src/login/inhibit.c`
- **Purpose:** Implements `systemd-inhibit` CLI: either acquire an inhibitor lock and run a command, or list active inhibitors.
- **Important symbols/config:**  
  - Actions: `ACTION_INHIBIT`, `ACTION_LIST`.  
  - Defaults in run path: `what=idle:sleep:shutdown`, `why="Unknown reason"`, `mode=block`.  
  - Filters for listing: `--what` (colon-split exact-word containment), `--who`, `--why` (case-insensitive `fnmatch`), `--mode`.
- **Dependencies:** `sd-bus` to `org.freedesktop.login1.Manager` methods `Inhibit` and `ListInhibitors`; table/pager/json output helpers; polkit agent for interactive auth.
- **Integration role:** User-facing client for creating inhibitor FDs consumed by logind policy/execution paths.
- **Risks:**  
  - Inhibitor only lives while returned FD stays open; accidental FD lifecycle bugs in callers can drop protection.  
  - `fnmatch`-based `--why` filtering may surprise users expecting plain substring matching.
- **Study notes:** The fork/exec path intentionally ignores `SIGINT` in parent so child receives it; lock persistence is tied to parent-held duplicated FD.

### `sources/base-system/systemd/src/login/loginctl.c`
- **Purpose:** Implements `loginctl` command surface for querying and controlling sessions, users, and seats.
- **Important symbols/config:**  
  - Verb framework (`VERB(...)`) groups session/user/seat operations.  
  - Output controls: `--json`, `-P/--property`, `--value`, `--full`, `--no-legend`, `--lines`, `--output`.  
  - Control knobs: `--signal`, `--kill-whom`, remote transport via `--host/--machine`.
- **Dependencies:** `sd-bus` (login1 manager/session/user/seat methods), property mapping/printing, journal display, cgroup/sysfs display, polkit agent for privileged operations.
- **Integration role:** Primary admin/operator frontend to logind D-Bus APIs; includes compatibility fallback (`ListSessionsEx` → `ListSessions` + per-session property reads).
- **Risks:**  
  - Fallback paths increase bus round-trips and can race with disappearing objects (`UNKNOWN_OBJECT` handling already defensive).  
  - Behavior varies local vs remote transport (e.g., process tree/journal fallbacks).
- **Study notes:** `print_property()` has custom decoding for tuple/array properties (`(so)`, `(uo)`, `a(so)`), which is key for stable human-readable output.

### `sources/base-system/systemd/src/login/logind-action.c`
- **Purpose:** Core decision/execution logic for logind handle actions (power, reboot, sleep variants, lock, secure attention, factory reset).
- **Important symbols/config:**  
  - `handle_action_data_table[]` maps each `HandleAction` to target unit, inhibitor class, polkit action IDs, sleep operation, messages.  
  - Sleep selection order: suspend-then-hibernate → hybrid-sleep → suspend → hibernate.  
  - `manager_handle_action()` gates by inhibit key, lid timing holdoff, edge-vs-level semantics.
- **Dependencies:** Manager state (`logind.h`), inhibitor checks, seat/session helpers, sleep capability checks, D-Bus execution (`bus_manager_shutdown_or_sleep_now_or_later`), config parser hooks.
- **Integration role:** Central bridge from button/idle/D-Bus trigger events to actual system targets/policy enforcement.
- **Risks:**  
  - Action permission and inhibitor semantics depend on exact table wiring; wrong polkit IDs or inhibit class mapping changes security/UX.  
  - Fallback-to-suspend behavior for unsupported sleep modes may differ from admin intent.
- **Study notes:** Public string table values are API metadata and explicitly must stay stable (`PrepareForShutdownWithMetadata` consumers).

### `sources/base-system/systemd/src/login/logind-action.h`
- **Purpose:** Public internal interface for action enums, masks, lookup, parsing, and manager dispatch entrypoints.
- **Important symbols/config:**  
  - `HandleAction` enum includes high-level `HANDLE_SLEEP` and special values (`LOCK`, `SECURE_ATTENTION_KEY`, `FACTORY_RESET`).  
  - `HandleActionSleepMask` bitmask and default `HANDLE_ACTION_SLEEP_MASK_DEFAULT`.  
  - `HandleActionData` contract fields: systemd target, inhibit/polkit mapping, sleep op, logging metadata.
- **Dependencies:** `logind-forward.h`, `logind-inhibit.h`, `sleep-config.h`, config parser macros.
- **Integration role:** Type/config contract shared by action engine (`logind-action.c`) and manager configuration (`logind-core.c` defaults + parsed overrides).
- **Risks:** Bit shifts depend on enum numeric positions; reordering enum members can silently break mask semantics.
- **Study notes:** Inline validators (`handle_action_valid`, `HANDLE_ACTION_IS_*`) are used heavily to guard runtime branching.

### `sources/base-system/systemd/src/login/logind-brightness.c`
- **Purpose:** Asynchronous/coalescing brightness writer for slow sysfs-backed brightness/LED devices.
- **Important symbols/config:**  
  - `BrightnessWriter` tracks device path, latest brightness, active child, queued bus messages (`current_messages`/`pending_messages`), and `again` flag.  
  - Writes happen in forked child (`sd_device_set_sysattr_value("brightness", ...)`) to avoid blocking main event loop.
- **Dependencies:** `sd-device`, `sd-event`, `sd-bus`, `PidRef` fork/watch utilities, `hashmap` + `Set` message dedupe/storage.
- **Integration role:** Manager service for D-Bus brightness change requests; ensures responsive daemon while preserving completion reply semantics.
- **Risks:**  
  - Complexity in message-coalescing can cause subtle reply ordering expectations for clients.  
  - Child failure mapped to generic protocol error (`-EPROTO`) may hide specific hardware/sysfs failure details from callers.
- **Study notes:** Only messages expecting replies are tracked; fire-and-forget callers are naturally ignored.

### `sources/base-system/systemd/src/login/logind-brightness.h`
- **Purpose:** Declares manager brightness write API.
- **Important symbols/config:** `int manager_write_brightness(Manager*, sd_device*, uint32_t, sd_bus_message*)`.
- **Dependencies:** `logind-forward.h` for `Manager`.
- **Integration role:** Narrow entry point used by other logind components/D-Bus handlers to invoke coalesced async brightness writes.
- **Risks:** API requires valid `sd_device` syspath availability; caller-side lifetime assumptions matter.
- **Study notes:** Passing `sd_bus_message*` enables deferred completion replies tied to actual write completion.

### `sources/base-system/systemd/src/login/logind-button.c`
- **Purpose:** Handles input-event devices for power/suspend/hibernate/reboot keys, secure attention sequence, lid and dock switches.
- **Important symbols/config:**  
  - Interested keys list + modifier mapping (`ButtonModifierMask`).  
  - Long-press threshold `LONG_PRESS_DURATION = 5s` with separate timers per key type.  
  - Lid behavior uses edge trigger + post-event recheck while closed.
- **Dependencies:** Linux input ioctls (`EVIOCGBIT`, `EVIOCGKEY`, `EVIOCGSW`, `EVIOCSMASK`), sd-event IO/time/post handlers, manager action dispatcher (`manager_handle_action`).
- **Integration role:** Hardware-event ingestion layer feeding logind policy/action engine (`logind-action.c`) and property change notifications.
- **Risks:**  
  - Device capability probing/masks are kernel-feature dependent; unsupported `EVIOCSMASK` degrades filtering.  
  - Modifier-state correctness depends on initialization and release-event delivery; missed events could affect secure attention detection.
- **Study notes:** Supports short vs long press routing by delaying action until release when a long-press alternate action is configured.

### `sources/base-system/systemd/src/login/logind-button.h`
- **Purpose:** Defines button device model and API.
- **Important symbols/config:** `Button` struct fields (event sources, fd, seat, modifier mask, lid/dock state); modifier helper macros.
- **Dependencies:** `logind-forward.h`.
- **Integration role:** Shared contract between manager core and button handler implementation.
- **Risks:** Bitmask macros are permissive OR-checks; any stale modifier bits affect secure attention gating.
- **Study notes:** `Button` owns event sources/fd lifecycle; `button_free()` is the cleanup boundary.

### `sources/base-system/systemd/src/login/logind-core.c`
- **Purpose:** Core manager state/config defaults and object lifecycle glue for devices, seats, sessions, users, inhibitors, buttons.
- **Important symbols/config:**  
  - `manager_reset_config()` sets many behavioral defaults (key/lid actions, inhibit ignore flags, idle behavior, limits, linger/session policies).  
  - Parses `systemd/logind.conf` (+ drop-ins).  
  - Autovt policy (`n_autovts`, `reserve_vt`, `manager_spawn_autovt()`), lid/dock/external-display power logic.
- **Dependencies:** userdb lookups, cgroup mappings, sd-device seat/button discovery, bus calls to systemd manager (`StartUnit`), button/device/session/user modules.
- **Integration role:** Central orchestrator for logind runtime model; ties hardware/device discovery and user/session bookkeeping to configured policy.
- **Risks:**  
  - External display heuristic depends on connector naming/status sysfs conventions; may misclassify edge hardware.  
  - Failure in power-status probing is treated as “on AC”, biasing lid behavior toward non-suspend safety.
- **Study notes:** `manager_shall_kill()` defaults to not killing root unless explicitly configured; this is a key policy safeguard.

