# Research: sources/desktop/plasma-workspace/libnotificationmanager/kcfg/notificationsettings.kcfgc

Source group: `group-012661-f5c7e3c68395`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/badgesettings.kcfg`
- **Purpose:** Defines persisted badge-related notification settings in `plasmanotifyrc`.
- **Important symbols/config:** Group `Badges`; entry `InTaskManager` (`Bool`, default `true`).
- **Dependencies:** KDE KConfigXT schema (`kcfg` XML, namespace `http://www.kde.org/standards/kcfg/1.0`).
- **Integration role:** Acts as the data schema consumed by generated settings code (via matching `.kcfgc`) for task-manager badge behavior.
- **Risks:** Single toggle only; limited granularity. Default-on may surprise users who expect badges disabled.
- **Study notes:** Track where `InTaskManager` is read to confirm whether it controls rendering, counting, or both.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/badgesettings.kcfgc`
- **Purpose:** Codegen configuration for `badgesettings.kcfg`.
- **Important symbols/config:** `NameSpace=NotificationManager`, `ClassName=BadgeSettings`, exported visibility macro, `Mutators=true`, `DefaultValueGetters=true`, `Notifiers=true`, `GenerateProperties=true`, `ParentInConstructor=true`.
- **Dependencies:** Generated class depends on `notificationmanager_export.h`.
- **Integration role:** Produces a QObject-friendly settings wrapper with setters/signals/properties for badge settings.
- **Risks:** Broad mutability + notifiers can create many update paths; callers must avoid feedback loops.
- **Study notes:** Verify generated API naming and emitted notifier signals used by UI/QML bindings.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/behaviorsettings.kcfg`
- **Purpose:** Defines per-application/per-group notification behavior toggles.
- **Important symbols/config:** `kcfgfile` parameters `GroupEntry`, `DesktopEntry`; dynamic group `$(DesktopEntry)` under `parentGroupName="$(GroupEntry)"`; entries `ShowPopups`, `ShowPopupsInDndMode`, `ShowInHistory`, `ShowBadges`.
- **Dependencies:** KConfigXT parameter substitution for dynamic group paths in `plasmanotifyrc`.
- **Integration role:** Supports per-source behavior overrides (desktop entry scoped).
- **Risks:** Dynamic key/group composition is error-prone if inputs are malformed or inconsistent; defaults can mask missing explicit policy.
- **Study notes:** Inspect callers that construct `GroupEntry`/`DesktopEntry` to confirm canonicalization and migration behavior.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/behaviorsettings.kcfgc`
- **Purpose:** Codegen configuration for behavior settings class.
- **Important symbols/config:** `ClassName=BehaviorSettings`; full property/mutator/notifier/default-getter generation enabled; exported symbol visibility.
- **Dependencies:** `notificationmanager_export.h`.
- **Integration role:** Generates runtime class to read/write per-app behavior flags with change notifications.
- **Risks:** High configurability can produce conflicting effective behavior across app/global levels.
- **Study notes:** Review precedence logic between this class and global notification settings.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/donotdisturbsettings.kcfg`
- **Purpose:** Defines Do-Not-Disturb state and auto-trigger policies.
- **Important symbols/config:** Group `DoNotDisturb`; entries `Until` (`DateTime`, empty default), `WhenScreensMirrored`/`WhenScreenSharing`/`WhenFullscreen` (`Bool`, default `true`), `NotificationSoundsMuted` (`Bool`, default `false`).
- **Dependencies:** KConfigXT DateTime serialization/parsing; `plasmanotifyrc`.
- **Integration role:** Central persistence for DND expiry and automatic activation conditions.
- **Risks:** Empty `Until` requires clear semantic handling (inactive vs indefinite); multiple auto-trigger booleans can conflict with user expectations.
- **Study notes:** Confirm timezone/clock-change behavior for `Until` and interaction with manual DND toggles.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/donotdisturbsettings.kcfgc`
- **Purpose:** Codegen config for DND settings wrapper.
- **Important symbols/config:** `ClassName=DoNotDisturbSettings`; mutators/default getters/notifiers/properties all enabled; parent in constructor enabled.
- **Dependencies:** Export header inclusion.
- **Integration role:** Provides reactive API for DND policy/state changes.
- **Risks:** Frequent state transitions may emit many notifier signals; subscribers should debounce if needed.
- **Study notes:** Check which components own this class instance to avoid duplicated writes.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/eventsettings.kcfg`
- **Purpose:** Defines per-event metadata and user-configurable event actions/sounds.
- **Important symbols/config:** `kcfgfile arg="true"` with parameter `eventId`; group `Event/$(eventId)`; keys `Name`, `Comment`, `IconName`, `Context`, `Urgency`, `Action`, `Sound`.
- **Dependencies:** KConfigXT argument-based config target/group resolution.
- **Integration role:** Event catalog schema; mixes informational fields and user-editable execution fields.
- **Risks:** `eventId` scoping is critical; collisions overwrite settings. No explicit defaults means behavior depends on presence in config/source data.
- **Study notes:** Validate lifecycle of event IDs and whether immutable identity is enforced across versions.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/eventsettings.kcfgc`
- **Purpose:** Codegen config for event settings class.
- **Important symbols/config:** `ClassName=EventSettings`; `Mutators=action,sound` (only these writable); `ParentInConstructor=true`.
- **Dependencies:** Export header; comments show BSD-2-Clause metadata.
- **Integration role:** Enforces partial mutability: identification/context fields read-only, execution fields writable.
- **Risks:** If upstream expects editing other fields, this config blocks it by design.
- **Study notes:** Good example of least-privilege settings API via selective mutators.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/jobsettings.kcfg`
- **Purpose:** Defines settings for job/progress notification presentation.
- **Important symbols/config:** Group `Jobs`; `InNotifications` (`Bool`, default `true`), `PermanentPopups` (`Bool`, default `true`).
- **Dependencies:** KConfigXT + `plasmanotifyrc`.
- **Integration role:** Controls whether job progress appears in notification stream and whether popups persist.
- **Risks:** Default `PermanentPopups=true` may increase visual persistence/noise if not balanced elsewhere.
- **Study notes:** Compare with timeout logic in general notification settings to understand precedence.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/jobsettings.kcfgc`
- **Purpose:** Codegen config for job settings.
- **Important symbols/config:** `ClassName=JobSettings`; full mutator/default/notifier/property generation; exported visibility.
- **Dependencies:** `notificationmanager_export.h`.
- **Integration role:** Runtime API for updating and observing job display preferences.
- **Risks:** None unique beyond common multi-writer settings race patterns.
- **Study notes:** Check whether changes are applied immediately to active jobs or only new jobs.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/notificationsettings.kcfg`
- **Purpose:** Defines global notification behavior and popup UI policy.
- **Important symbols/config:** Group `Notifications`; booleans `CriticalInDndMode`, `LowPriorityPopups`, `LowPriorityHistory`, `ShowPopupTimeout`; enum `PopupPosition` with 7 choices (`CloseToWidget`, corners, top/bottom center); `PopupTimeout` (`Int`, default `5000` ms).
- **Dependencies:** Enum choice mapping to `Settings::PopupPosition`; KConfigXT enum handling.
- **Integration role:** Main global control surface for popup filtering, placement, and timing.
- **Risks:** Enum/string mapping mismatches can break compatibility; timeout units are ms and easy to misuse in callers.
- **Study notes:** Verify how `LowPriorityPopups` and `LowPriorityHistory` combine for effective low-urgency handling.

### `sources/desktop/plasma-workspace/libnotificationmanager/kcfg/notificationsettings.kcfgc`
- **Purpose:** Codegen config for global notification settings class.
- **Important symbols/config:** `ClassName=NotificationSettings`; full mutator/default/notifier/property generation; includes `settings.h` + export header; `UseEnumTypes=false` specifically for `Settings::PopupPosition`.
- **Dependencies:** Requires enum declaration source (`settings.h`) and export macro header.
- **Integration role:** Bridges schema to generated class while controlling enum codegen behavior.
- **Risks:** `UseEnumTypes=false` means enum values may be exposed as non-strongly-typed interfaces, increasing conversion/validation burden.
- **Study notes:** Inspect generated header/impl to see exact `PopupPosition` API type and potential QML binding implications.

