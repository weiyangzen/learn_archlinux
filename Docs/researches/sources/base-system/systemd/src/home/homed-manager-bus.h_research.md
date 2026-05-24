# Research: sources/base-system/systemd/src/home/homed-manager-bus.h

Source group: `group-008647-f5f49b0bd110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/home/homed-home-bus.c`
- **Purpose:** Per-home D-Bus surface for `org.freedesktop.home1.Home`; exposes properties, marshals method inputs, performs auth/polkit checks, and hands off to core `home_*` operations.
- **Important symbols/config:** `bus_home_client_is_trusted()`, `home_verify_polkit_async()`, `bus_home_get_record_json()`, `bus_home_update_record()`, `home_vtable`, `home_object`, `bus_home_emit_change()/remove()`.
- **Dependencies:** `sd-bus`/`sd-event`; `homed-home.*`, `homed-manager.*`, `homed-operation.*`; user-record parsing/formatting; polkit helpers.
- **Integration role:** Adapter layer between D-Bus API calls and the home state machine; also emits object add/change/remove signals and enumerates/finds dynamic home object paths.
- **Risks:** Async method flow (`return 1` pending reply) is easy to break; several paths intentionally destroy `Home*` (`remove/unregister`) so post-call access is unsafe; trusted/untrusted JSON stripping must stay correct to avoid privileged data leakage.
- **Study notes:** Track each method’s auth path (`polkit`, owner UID, or none) and whether completion is immediate vs deferred through `home_set_current_message()`.

## FILE: `sources/base-system/systemd/src/home/homed-home-bus.h`
- **Purpose:** Public interface for per-home bus handlers and emit helpers.
- **Important symbols/config:** Prototypes for all `bus_home_method_*`, `bus_home_update_record()`, `bus_home_get_record_json()`, `home_object`, and bus path/change emitters.
- **Dependencies:** Forward types from `homed-forward.h` (`Home`, `UserRecord`, `Hashmap`, `sd_bus_message`, `sd_bus_error`).
- **Integration role:** Contract boundary used by manager-level bus code and home core.
- **Risks:** Header/API drift would desync manager dispatch and implementation.
- **Study notes:** Useful map for “which bus method exists where” before diving into implementation bodies.

## FILE: `sources/base-system/systemd/src/home/homed-home.c`
- **Purpose:** Core home lifecycle/state machine: create/fixate/activate/auth/deactivate/update/resize/passwd/lock/unlock/remove, worker process orchestration, queued operations, status augmentation, and storage metrics.
- **Important symbols/config:** `RETRY_DEACTIVATE_USEC`, `HOME_USERS_MAX`, `PENDING_OPERATIONS_MAX`; `home_start_work()` (spawns `systemd-homework`), `home_set_state()`, `home_schedule_operation()`, `home_get_state()`, finish handlers (`home_*_finish`), `home_augment_status()`, `home_ratelimit()`.
- **Dependencies:** Heavy coupling to `UserRecord` APIs (validation, signatures, auth counters, password quality), `Manager` key/signing and rebalance APIs, `sd-event`/`sd-bus`, pid helpers, filesystem/quota/btrfs/luks utilities.
- **Integration role:** Execution engine behind bus methods; enforces state gating, serializes operations, tracks current/pending work, and converts low-level worker errors to D-Bus-facing errors.
- **Risks:** High state complexity and many transitional states; subtle lifetime hazards when `home_free()` happens mid-flow; sensitive secret handling across request/worker JSON; retry/defer/event ordering can introduce hard-to-reproduce races.
- **Study notes:** Read in this order: state helpers in header -> `home_get_state/home_set_state` -> `home_start_work` + `home_on_worker_process` -> queue dispatch (`home_dispatch_*`) -> public `home_*` APIs.

## FILE: `sources/base-system/systemd/src/home/homed-home.h`
- **Purpose:** Defines `HomeState`, `Home` structure, state classification helpers, and exported core lifecycle APIs.
- **Important symbols/config:** `HomeState` enum including acquire/while-active variants; helpers `HOME_STATE_IS_ACTIVE`, `HOME_STATE_IS_EXECUTING_OPERATION`, `HOME_STATE_SHALL_PIN`, `HOME_STATE_MAY_RETRY_DEACTIVATE`; `Home` fields for worker, queue, refs, deferred events, pins/locks, rebalance metrics.
- **Dependencies:** Forward decls in `homed-forward.h`, plus `pidref.h` and `stat-util.h`.
- **Integration role:** Central data model shared across manager, bus adapters, and operation logic.
- **Risks:** Incorrect helper predicates can misclassify policy (pinning, rebalancing, retry behavior) across many call sites.
- **Study notes:** Treat helper predicates as policy definitions; many behavioral decisions in `.c` are thin wrappers around these macros.

## FILE: `sources/base-system/systemd/src/home/homed-manager-bus.c`
- **Purpose:** Top-level D-Bus manager object `org.freedesktop.home1.Manager`; implements lookup/list/register/create/update/remove/lock/rebalance/signing-key methods and forwards per-user actions to home handlers.
- **Important symbols/config:** `manager_vtable`, `manager_object`; `lookup_user_name()`, `generic_home_method()`, `validate_and_allocate_home()`, `method_create_home()/update_home()`, `method_lock_all_homes()/deactivate_all_homes()`, signing key methods, deferred `AutoLogin` property emission.
- **Dependencies:** `homed-home-bus.*` + `homed-home.*`; polkit verification; NSS (`getpwnam/getgrnam/getpwuid/getgrgid`) conflict checks; crypto key helpers.
- **Integration role:** Entry point for global API and policy checks; allocates `Home` objects, validates signatures/conflicts, then delegates lifecycle execution to home core.
- **Risks:** Identity conflict handling spans homed maps + NSS and must remain strict; async polkit/reply behavior mirrors per-home risks; key management file writes/removals under `/var/lib/systemd/home` are security-sensitive.
- **Study notes:** Compare `CreateHome*` vs `RegisterHome` and `UpdateHome*` vs per-home `Update` to understand where validation/signing happens.

## FILE: `sources/base-system/systemd/src/home/homed-manager-bus.h`
- **Purpose:** Minimal declaration header for manager bus object implementation.
- **Important symbols/config:** `extern const BusObjectImplementation manager_object;`
- **Dependencies:** `homed-forward.h`.
- **Integration role:** Lets the manager register its D-Bus object tree (including child home objects).
- **Risks:** Low; mostly linkage/registration surface.
- **Study notes:** Pair with `manager_vtable` in `.c` when tracing externally visible API.

