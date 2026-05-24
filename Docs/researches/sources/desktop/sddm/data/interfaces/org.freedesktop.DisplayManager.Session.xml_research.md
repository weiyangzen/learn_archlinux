# Research: sources/desktop/sddm/data/interfaces/org.freedesktop.DisplayManager.Session.xml

Source group: `group-017518-e3a6d8f6fa03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.DisplayManager.Seat.xml`
- **Purpose:** Defines the seat-level D-Bus contract for `org.freedesktop.DisplayManager.Seat` (greeter/user/guest switching and locking).
- **Important symbols/config:** Methods `SwitchToGreeter`, `SwitchToUser(username, session_name)`, `SwitchToGuest(session_name)`, `Lock`; properties `CanSwitch` (`b`), `HasGuestAccount` (`b`), `Sessions` (`ao`).
- **Dependencies:** D-Bus introspection schema; freedesktop DisplayManager interface naming; consumers that resolve object paths from `Sessions`.
- **Integration role:** Acts as client/server ABI between SDDM internals and seat-aware session switch UI/workflows.
- **Risks:** No explicit error semantics in XML; guest/session-name behavior is implementation-defined; `Sessions` is object-path only (requires extra lookups); capability flags can drift from real backend state.
- **Study notes:** Trace where these methods are invoked and mapped to backend seat/session objects; verify object-path lifecycle when sessions are removed.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.DisplayManager.Session.xml`
- **Purpose:** Minimal per-session D-Bus contract for display-manager sessions.
- **Important symbols/config:** Method `Lock`; properties `Seat` (`o`) and `UserName` (`s`).
- **Dependencies:** D-Bus; object-path linkage back to seat objects.
- **Integration role:** Lightweight session handle used by higher-level seat/manager collections.
- **Risks:** Very small surface means missing metadata must be queried elsewhere; lock behavior/authorization unspecified at schema level.
- **Study notes:** Check whether `Lock` forwards to logind/session locker and how `UserName` maps to account identity source.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.DisplayManager.xml`
- **Purpose:** Top-level D-Bus interface for DM-wide seat/session discovery and lifecycle signals.
- **Important symbols/config:** Signals `SeatAdded/Removed`, `SessionAdded/Removed`; properties `Seats` (`ao`), `Sessions` (`ao`). `AddSeat`-style methods are commented out (non-active API here).
- **Dependencies:** D-Bus signal/property watching by clients; object-path resolvers for referenced seat/session objects.
- **Integration role:** Entry point for observers (greeter components, switchers, monitoring) to maintain live seat/session model.
- **Risks:** Signal ordering/race windows vs property polling; commented XML block is unusual and may confuse tooling if copied elsewhere; object-path validity depends on timely removal handling.
- **Study notes:** Validate how consumers reconcile initial `Seats/Sessions` snapshot with subsequent add/remove signals.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.login1.Manager.xml`
- **Purpose:** Full introspection for `org.freedesktop.login1.Manager` (systemd-logind manager API), likely vendored for client bindings.
- **Important symbols/config:** Large method set for session/user/seat lookup, activation, power actions, inhibit API, lock/unlock, device attach/flush; many privileged annotations `org.freedesktop.systemd1.Privileged=true`; QtDBus type annotations for complex tuples/lists.
- **Dependencies:** systemd-logind D-Bus service; QtDBus annotation handling; polkit/privilege model for privileged calls.
- **Integration role:** Canonical OS session-control backend used by display manager for switching, locking, power, and lifecycle tracking.
- **Risks:** Privileged calls can fail frequently (policy/config dependent); string-returning `Can*` methods require non-boolean interpretation; property change annotations (`const`, `false`) impact cache/invalidation logic.
- **Study notes:** Map exactly which manager methods SDDM actually uses; verify signal subscriptions (`SessionNew/Removed`, `SeatNew/Removed`, `PrepareFor*`) and fallback behavior when unavailable.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.login1.Seat.xml`
- **Purpose:** Seat object contract from logind for active session and VT switching behavior.
- **Important symbols/config:** Properties `Id`, `ActiveSession (so)`, `Sessions a(so)`, `CanMultiSession`, `CanTTY`, `CanGraphical`, idle hints; methods `Terminate`, `ActivateSession`, `SwitchTo`, `SwitchToNext`, `SwitchToPrevious`; QtDBus tuple annotations.
- **Dependencies:** logind seat model and VT subsystem semantics.
- **Integration role:** Per-seat control plane used by DM to navigate active sessions and assess seat capabilities.
- **Risks:** Multi-session/TTY/graphical capability flags can vary by hardware/backend; switch methods may fail on non-VT platforms; tuple payload parsing must match Qt type aliases.
- **Study notes:** Confirm how SDDM chooses between `ActivateSession` vs `SwitchTo*` paths and handles non-graphical seats.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.login1.Session.xml`
- **Purpose:** Rich logind session object schema including identity, terminal/display, control, and device handoff.
- **Important symbols/config:** Extensive const properties (`Id`, `User`, `Seat`, `TTY`, `Display`, `Type`, `Class`, etc.); mutable/runtime properties (`Active`, `State`, idle hints); methods for lifecycle/control (`Activate`, `Lock/Unlock`, `TakeControl`, `TakeDevice`, `ReleaseDevice`, `Kill`); signals `PauseDevice`, `ResumeDevice`, `Lock`, `Unlock`; Qt method/property annotations (`requestLock`, `className`).
- **Dependencies:** logind device arbitration and session state machine; QtDBus codegen expectations for aliases and renamed methods.
- **Integration role:** Core bridge for compositor/DM interactions with active user sessions and DRM/input device ownership transitions.
- **Risks:** Device FD passing (`TakeDevice`/`ResumeDevice`) is high-complexity and failure-prone; `State` not guaranteed to emit on every transition (`EmitsChangedSignal=false`); naming remaps in Qt annotations can hide API mismatches.
- **Study notes:** Audit consumers for correct handling of pause/resume device signals and for polling when `State` change signals are suppressed.

### `sources/desktop/sddm/data/interfaces/org.freedesktop.login1.User.xml`
- **Purpose:** logind user object introspection for per-user session aggregation and lifecycle control.
- **Important symbols/config:** Identity/runtime properties (`UID`, `GID`, `Name`, `RuntimePath`, `Service`, `Slice`), display/session refs (`Display (so)`, `Sessions a(so)`), state/idle/linger; methods `Terminate`, `Kill` with privileged annotation.
- **Dependencies:** logind user accounting and cgroup/service metadata.
- **Integration role:** Provides user-centric view complementary to seat/session objects (useful for login state, linger, session lists).
- **Risks:** `State`/`Linger` marked with `EmitsChangedSignal=false` can cause stale caches; tuple/list decoding required for session references; privileged termination APIs are policy-gated.
- **Study notes:** Check whether SDDM relies on user-level object paths directly or derives user info only through session objects.

