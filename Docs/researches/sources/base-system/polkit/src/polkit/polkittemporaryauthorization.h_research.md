# Research: sources/base-system/polkit/src/polkit/polkittemporaryauthorization.h

Source group: `group-004338-5bac3fafd7c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/polkit/src/polkit/polkittemporaryauthorization.h`
- **Purpose:** Public API declaration for `PolkitTemporaryAuthorization`, representing cached/temporary authorization grants.
- **Important symbols/config:** GObject type macros (`POLKIT_TYPE_TEMPORARY_AUTHORIZATION`, casts/checks), getters for id/action/subject/time obtained/time expires.
- **Dependencies:** `glib-object.h`, `gio/gio.h`, `polkittypes.h`; direct-include guard forces inclusion via `<polkit/polkit.h>`.
- **Integration role:** Read-only interface used by higher-level authority APIs when listing or inspecting temporary auth entries.
- **Risks:** Header-only view; lifecycle/ownership semantics for returned pointers depend on implementation not shown.
- **Study notes:** Times are `guint64`; confirm unit/clock source in implementation before using for expiration logic.

## `sources/base-system/polkit/src/polkit/polkittypes.h`
- **Purpose:** Central forward-declaration header for core polkit object types.
- **Important symbols/config:** Opaque typedefs for authority/subject/identity/user/group/process/session/etc.; GLib ≥2.44 `G_DEFINE_AUTOPTR_CLEANUP_FUNC` registrations.
- **Dependencies:** `glib-object.h`.
- **Integration role:** Breaks include cycles and standardizes type visibility across public headers.
- **Risks:** “Dummy typedef” opaque types hide structure intentionally; consumers must use APIs only.
- **Study notes:** Autoptr cleanup implies all listed types are `GObject`-managed and unref-safe.

## `sources/base-system/polkit/src/polkit/polkitunixgroup.c`
- **Purpose:** Implements `PolkitUnixGroup` identity object backed by UNIX GID.
- **Important symbols/config:** GObject property `gid`; constructors `polkit_unix_group_new()` / `_new_for_name()`; `PolkitIdentityIface` methods `hash/equal/to_string`.
- **Dependencies:** libc group DB (`getgrnam`, `getgrgid`), GLib/GObject, `polkitidentity`, `polkiterror`.
- **Integration role:** Enables policy matching and serialization of group identities (`unix-group:<name|gid>`).
- **Risks:** Uses non-reentrant NSS calls (`getgrnam/getgrgid`); error message on missing name relies on `errno` after NSS lookup.
- **Study notes:** Sentinel `gid == -1` used as invalid/unset; hash uses transformed integer (`gid*2+1`) to avoid overlap pattern with user hash style.

## `sources/base-system/polkit/src/polkit/polkitunixgroup.h`
- **Purpose:** Public API for UNIX group identity type.
- **Important symbols/config:** Type macros, constructors by gid/name, `get_gid`/`set_gid`.
- **Dependencies:** POSIX types, GLib/GIO, `polkittypes.h`; include guard enforces umbrella header inclusion.
- **Integration role:** Consumer-facing creation and inspection of group identities passed to authority checks.
- **Risks:** Mutable setter allows post-construction identity mutation, which can surprise code using identities as hash keys.
- **Study notes:** Return type is `PolkitIdentity*` for constructors, reinforcing interface-oriented use.

## `sources/base-system/polkit/src/polkit/polkitunixnetgroup.c`
- **Purpose:** Implements `PolkitUnixNetgroup` identity object using NIS netgroup name.
- **Important symbols/config:** Property `name`; constructor `polkit_unix_netgroup_new`; identity iface `hash/equal/to_string`.
- **Dependencies:** GLib/GObject, `polkitidentity`, `polkiterror`; build-time `HAVE_SETNETGRENT` gate.
- **Integration role:** Adds netgroup principal support in policy identity comparisons (`unix-netgroup:<name>`).
- **Risks:** `polkit_unix_netgroup_new()` hard-asserts if `HAVE_SETNETGRENT` is missing; invalid build/runtime config can abort.
- **Study notes:** Equality is name-based (`g_strcmp0`); no normalization/canonicalization of netgroup names.

## `sources/base-system/polkit/src/polkit/polkitunixnetgroup.h`
- **Purpose:** Public API for UNIX netgroup identity.
- **Important symbols/config:** Type macros, constructor by name, `get_name`/`set_name`.
- **Dependencies:** POSIX headers, GLib/GIO, `polkittypes.h`; umbrella include restriction.
- **Integration role:** Lets clients represent netgroup identities for authorization context.
- **Risks:** Mutable name setter can invalidate hash/equality assumptions if object already used in maps/sets.
- **Study notes:** Constructor returns `PolkitIdentity*`, same abstraction pattern as user/group identities.

## `sources/base-system/polkit/src/polkit/polkitunixprocess.c`
- **Purpose:** Core subject implementation for UNIX processes with PID/start-time/UID, plus PIDFD-based hardening against PID reuse.
- **Important symbols/config:** Properties `pid`, `start-time`, `uid`, `pidfd`, `pidfd-is-safe`, `gids`; constructors (`new`, `new_full`, `new_for_owner`, `new_pidfd`); subject iface `hash/equal/to_string/exists*`; platform-specific `get_start_time_for_pid`.
- **Dependencies:** GLib/GObject/GIO async APIs, `/proc` parsing on Linux, `sysctl` on BSDs, optional `pidfd_open` syscall, `polkiterror`.
- **Integration role:** Primary “caller process” subject used by policy evaluation and temporary auth matching.
- **Risks:** Fallback to PID+start_time is documented as security-weak versus end-to-end safe PIDFD provenance; UID retrieval is explicitly racy; heavy reliance on procfs parsing robustness.
- **Risks:** Likely defect in `polkit_unix_process_set_pid()`: `pidfd_open` uses `process->pid` instead of function arg `pid`, which can open wrong PIDFD or fail unexpectedly.
- **Study notes:** `pidfd_is_safe` distinguishes trusted PIDFD origin (e.g., passed from D-Bus peer metadata) from locally opened PIDFD; equality accepts same PID when both have PIDFD even without start-time equality.

## `sources/base-system/polkit/src/polkit/polkitunixprocess.h`
- **Purpose:** Public API for UNIX process subject.
- **Important symbols/config:** Deprecated constructors (`new`, `new_full`) favor `new_for_owner`; PIDFD APIs (`get/set_pidfd`, `get_pidfd_is_safe`); UID/GID/start-time accessors.
- **Dependencies:** POSIX, GLib/GIO, `polkittypes.h`; include restriction via umbrella header.
- **Integration role:** Exposes process subject construction paths for callers with varying trust levels of identity metadata.
- **Risks:** API includes mutable setters for identity-critical fields; misuse can create mismatched process metadata.
- **Study notes:** Deprecation annotations signal migration toward caller-supplied trusted owner data and PIDFD flows.

## `sources/base-system/polkit/src/polkit/polkitunixsession-systemd.c`
- **Purpose:** `PolkitUnixSession` backend using `systemd-logind` (`sd-login`) for session lookup and existence checks.
- **Important symbols/config:** `GInitable`/`GAsyncInitable` object with `session-id` and construct-only `pid`; lookup via `sd_pid_get_session`, fallback `sd_pid_get_owner_uid` + `sd_uid_get_display`; `exists_sync` via `sd_session_get_uid`.
- **Dependencies:** `libsystemd` (`<systemd/sd-login.h>`), GLib/GObject async init patterns.
- **Integration role:** Modern Linux backend mapping process→session for session-scoped policy logic.
- **Risks:** Fallback to “display session for UID” can be ambiguous on multi-session users; deprecated `GSimpleAsyncResult` APIs still used.
- **Study notes:** This file and ConsoleKit variant provide same type/API with different transport backends chosen at build time.

## `sources/base-system/polkit/src/polkit/polkitunixsession.c`
- **Purpose:** `PolkitUnixSession` backend using ConsoleKit D-Bus APIs.
- **Important symbols/config:** Same object/type contract as systemd variant; process→session via `org.freedesktop.ConsoleKit.Manager.GetSessionForUnixProcess`; existence via `Session.GetUser`.
- **Dependencies:** GLib D-Bus (`g_bus_get_sync`, `g_dbus_connection_call_sync`), system bus ConsoleKit service.
- **Integration role:** Legacy/non-systemd session resolution backend.
- **Risks:** Hard dependency on ConsoleKit service/object paths; if service absent, object init/existence fails; uses deprecated `GSimpleAsyncResult`.
- **Study notes:** Code structure intentionally mirrors systemd version to keep public API stable while swapping backend.

## `sources/base-system/polkit/src/polkit/polkitunixsession.h`
- **Purpose:** Public API for UNIX session subject abstraction.
- **Important symbols/config:** Constructor by session ID; async/sync constructors by process ID; `get/set_session_id`.
- **Dependencies:** GLib/GIO, `polkittypes.h`; umbrella include guard.
- **Integration role:** Unified consumer API independent of whether backend is ConsoleKit or systemd-logind.
- **Risks:** `set_session_id` mutability can break hash/equality invariants if object used in hashed collections.
- **Study notes:** Process-based constructors rely on backend-specific `GInitable` implementation in one of the `.c` variants.

## `sources/base-system/polkit/src/polkit/polkitunixuser.c`
- **Purpose:** Implements `PolkitUnixUser` identity object backed by UID, with lazy username resolution.
- **Important symbols/config:** Property `uid`; constructors by uid/name; cached `name` field from `getpwuid`; identity iface `hash/equal/to_string`.
- **Dependencies:** libc passwd DB (`getpwnam`, `getpwuid`), GLib/GObject, `polkitidentity`, `polkiterror`.
- **Integration role:** Canonical user principal for policy identities (`unix-user:<name|uid>`).
- **Risks:** NSS calls are non-reentrant and environment-dependent; cached name can go stale if account database changes during object lifetime.
- **Study notes:** Uses sentinel `uid == -1` invalid; hash formula differs from group (`uid*2`) to keep user/group domains separated stylistically.

## `sources/base-system/polkit/src/polkit/polkitunixuser.h`
- **Purpose:** Public API for UNIX user identity.
- **Important symbols/config:** Type macros, constructors (`new`, `new_for_name`), uid getter/setter, `get_name`.
- **Dependencies:** POSIX headers, GLib/GIO, `polkittypes.h`; umbrella include guard.
- **Integration role:** Entry point for clients to create user identities passed into polkit authority and rules paths.
- **Risks:** Mutable UID setter can invalidate prior hash/equality semantics if mutated after insertion in keyed containers.
- **Study notes:** `get_name` can return `NULL` if UID cannot be resolved; callers should handle unresolved accounts.

