# Research: sources/desktop/plasma-desktop/kcms/recentFiles/common/dbus/org.kde.ActivityManager.ResourceScoring.xml

Source group: `group-011900-6c3c6427e43a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `common.h` (`sources/desktop/plasma-desktop/kcms/recentFiles/common/dbus/common.h`)

**Purpose**
Defines shared D-Bus string constants (service + object paths) for Activity Manager APIs used by recent-files/activity-related code.

**Important symbols/config**
- `KAMD_DBUS_SERVICE`: `"org.kde.ActivityManager"`
- `KAMD_DBUS_ACTIVITYMANAGER_PATH`: `"/ActivityManager"`
- `KAMD_DBUS_FEATURES_PATH`: `"/ActivityManager/Features"`
- `KAMD_DBUS_RESOURCES_PATH`: `"/ActivityManager/Resources"`
- `KAMD_DBUS_RESOURCES_SCORING_PATH`: `"/ActivityManager/Resources/Scoring"`

**Dependencies**
- No code-level includes here; compile-time macro dependency only.
- Contract dependency on remote D-Bus service/interface stability.

**Integration role**
Acts as a single source of truth for bus name/path literals, reducing string duplication across callers and helping generated/manual DBus client code stay aligned.

**Risks**
- Macro-based constants are untyped and globally visible; name collisions are possible.
- Any upstream path rename breaks runtime behavior silently until DBus call fails.
- No interface names here; consumers must still pair paths with correct XML interface names.

**Study notes**
- Track where each macro is consumed to map full call graph.
- Verify that interface XML names and these paths are consistently paired in proxy/adaptor generation.

---

## `org.kde.ActivityManager.Features.xml` (`sources/desktop/plasma-desktop/kcms/recentFiles/common/dbus/org.kde.ActivityManager.Features.xml`)

**Purpose**
D-Bus introspection spec for feature discovery/config in Activity Manager (`org.kde.ActivityManager.Features`).

**Important symbols/config**
- Interface: `org.kde.ActivityManager.Features`
- Methods:
  - `IsFeatureOperational(feature: s) -> b`
  - `ListFeatures(module: s) -> as`
  - `GetValue(property: s) -> v`
  - `SetValue(property: s, value: v)`

**Dependencies**
- Depends on freedesktop D-Bus introspection format.
- `variant` (`v`) usage implies client-side type handling/marshalling requirements.

**Integration role**
Likely used to generate DBus bindings and/or as authoritative contract for runtime feature gating and dynamic settings access from KCM/recent-files components.

**Risks**
- `GetValue/SetValue` with `variant` can cause runtime type mismatch if caller/server expectations diverge.
- `module` and `property` are free-form strings; poor validation can lead to fragile or implicit contracts.
- No explicit error schema in XML; behavior relies on DBus error replies and caller handling.

**Study notes**
- Identify concrete feature/property keys used by callers.
- Check whether callers gate behavior using `IsFeatureOperational` before invoking dependent APIs.

---

## `org.kde.ActivityManager.ResourceScoring.xml` (`sources/desktop/plasma-desktop/kcms/recentFiles/common/dbus/org.kde.ActivityManager.ResourceScoring.xml`)

**Purpose**
D-Bus introspection spec for resource scoring lifecycle: score updates and stats deletion operations.

**Important symbols/config**
- Interface: `org.kde.ActivityManager.ResourcesScoring`
- Signals:
  - `ResourceScoreUpdated(activity, client, resource, score:d, lastUpdate:u, firstUpdate:u)`
  - `ResourceScoreDeleted(activity, client, resource)`
  - `RecentStatsDeleted(activity, count:i, what)`
  - `EarlierStatsDeleted(activity, months:i)`
- Methods:
  - `DeleteStatsForResource(activity, client, resource)`
  - `DeleteRecentStats(activity, count, what)`
  - `DeleteEarlierStats(activity, months)`

**Dependencies**
- D-Bus signal/method consumers must subscribe and parse typed payloads correctly.
- Timestamp/update fields are unsigned ints (`u`), implying fixed-width constraints and interpretation conventions external to this file.

**Integration role**
Defines the contract for “recent files / usage score” maintenance and reactive UI/cache updates via emitted signals after scoring/stat changes.

**Risks**
- Interface/path naming mismatch risk: file name is `ResourceScoring.xml`, interface string is `ResourcesScoring` (plural); callers must match exact interface text.
- Temporal fields (`lastUpdate`, `firstUpdate`) lack unit/epoch documentation here; interpretation inconsistency is possible.
- Deletion methods are destructive; accidental broad deletes (`DeleteRecentStats`, `DeleteEarlierStats`) can impact user history relevance.

**Study notes**
- Confirm object path used with this interface (expected from `KAMD_DBUS_RESOURCES_SCORING_PATH`).
- Locate handlers for each signal to understand cache invalidation and UI refresh behavior.
- Check whether destructive methods are permission-gated or UX-confirmed upstream.

