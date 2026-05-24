# Research: sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go

Source group: `group-027659-2be8f5a6f28c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/dbus.go`

- **Purpose**: Core connection/bootstrap layer for systemd D-Bus access. Defines `Conn`, connection constructors, auth flow, object path escaping helpers, and base manager property read.
- **Important symbols/config**
  - `Conn` holds two independent D-Bus connections: `sysconn/sysobj` for method calls, `sigconn/sigobj` for signals.
  - `PathBusEscape` / `pathBusUnescape` implement systemd-compatible unit-path escaping.
  - Constructors: `NewWithContext`, `NewSystemConnectionContext`, `NewUserConnectionContext`, `NewSystemdConnectionContext`, and generic `NewConnection(dialBus)`.
  - `signalBuffer = 100` sizes internal signal channel.
  - Direct systemd socket path: `unix:path=/run/systemd/private`.
- **Dependencies**
  - External: `github.com/godbus/dbus/v5`.
  - Standard: `context`, `os`, `strconv`, `strings`, `sync`, `encoding/hex`, `fmt`.
- **Integration role**
  - Entry point used by higher-level methods (`methods.go`) and subscription dispatch (`subscription.go`).
  - Initializes listener state (`jobListener`, ignore map for substate loop prevention) and installs `JobRemoved` match rule.
- **Risks**
  - `Close()` closes both conns unconditionally; caller must avoid reuse afterward.
  - `NewWithContext` fallback to direct systemd socket only when `euid==0`; behavior differs by privilege and bus availability.
  - `PathBusEscape` byte-wise escaping is not rune-aware (intended for systemd path encoding but can surprise with non-ASCII).
- **Study notes**
  - Understand why two DBus connections are used: avoids signal/method interference.
  - Auth uses EXTERNAL with UID string to avoid username lookup/libc dependency.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/methods.go`

- **Purpose**: Main API surface for systemd manager operations (unit lifecycle, properties, listing/querying, unit-file enable/disable/mask, job listing, cgroup actions).
- **Important symbols/config**
  - `Who` enum (`All`, `Main`, `Control`) for targeted `KillUnitWithTarget`.
  - `startJob` + `jobComplete` bridge async systemd jobs to caller channels.
  - `UnitStatus`, `JobStatus`, `UnitFile`, and `*UnitFileChange` structs model D-Bus results.
  - Generic helpers: `convertSlice[T]`, `storeSlice[T]` for decoding `[]any` via `dbus.Store`.
  - `unitPath` / `unitName` tie methods to escape logic in `dbus.go`.
- **Dependencies**
  - External: `github.com/godbus/dbus/v5`.
  - Internal: `Property`, `PropertyCollection`, `PathBusEscape`, `pathBusUnescape`.
- **Integration role**
  - Uses `Conn.sysobj` for manager calls and `jobListener` map populated by `startJob`; completion delivered from signal dispatch loop (`subscription.go`).
  - Provides both modern `...Context` methods and deprecated wrappers for backward compatibility.
- **Risks**
  - Channel backpressure: job completion write can block if caller-provided channel is not drained/buffered (explicitly documented).
  - Job ID parsing from object path can produce `0` when parsing fails; callers must not treat `0` as authoritative success/failure marker.
  - API/behavior compatibility depends on systemd version (`ListUnitsByNamesContext` requires v230+; Freeze/Thaw require cgroup v2).
- **Study notes**
  - Most functions are thin D-Bus wrappers; key behavioral complexity is in async job tracking and generic result decoding.
  - Review call names (`org.freedesktop.systemd1.Manager.*`) to map to `systemctl` equivalents quickly.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/properties.go`

- **Purpose**: Builder utilities for constructing transient unit property payloads (`[]Property`) for systemd D-Bus APIs.
- **Important symbols/config**
  - `Property{Name, Value dbus.Variant}` and `PropertyCollection` are core payload types.
  - `PropExecStart` encodes service `ExecStart` as `[]execStart` struct.
  - Convenience constructors for common unit/service fields: `PropDescription`, `PropType`, `PropRemainAfterExit`, `PropSlice`, `PropPids`, and many dependency props via `propDependency`.
- **Dependencies**
  - External: `github.com/godbus/dbus/v5` (`dbus.MakeVariant`).
- **Integration role**
  - Consumed by methods like `StartTransientUnitContext` / `StartTransientUnitAux` and `SetUnitPropertiesContext`.
- **Risks**
  - `PropExecStart` assumes `command[0]` exists; empty input would panic.
  - These helpers do not validate semantic correctness against unit type or systemd version; invalid combos fail at runtime via D-Bus.
- **Study notes**
  - Treat this as a typed facade over raw variants; correctness relies on caller providing systemd-valid property names/types.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/set.go`

- **Purpose**: Minimal mutex-protected string set implementation used for subscription filtering.
- **Important symbols/config**
  - `set{data map[string]bool, mu sync.Mutex}` with `Add`, `Remove`, `Contains`, `Length`, `Values`, `newSet`.
- **Dependencies**
  - Standard: `sync`.
- **Integration role**
  - Embedded in `SubscriptionSet` (`subscription_set.go`) to track interesting unit names.
- **Risks**
  - Uses `Mutex` (not `RWMutex`), so heavy concurrent reads serialize.
  - `Values()` returns iteration-order-dependent slice (map order nondeterministic).
- **Study notes**
  - Simple, intentionally internal utility; no advanced set semantics.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/subscription.go`

- **Purpose**: Signal subscription and event dispatch layer for unit-state/property updates and polling-based unit-diff subscriptions.
- **Important symbols/config**
  - Constants: `cleanIgnoreInterval` (10s), `ignoreInterval` (30ms) for loop-avoidance cache cleanup/TTL.
  - `Subscribe` adds D-Bus match rules (`UnitNew`, `PropertiesChanged`) and calls manager `Subscribe`.
  - `dispatch` goroutine reads signal channel (`signalBuffer` from `dbus.go`), handles `JobRemoved`, substate updates, and property updates.
  - Subscriber APIs:
    - `SubscribeUnitsCustomContext` (polling `ListUnitsContext` + diffing).
    - `SetSubStateSubscriber` / `SetPropertiesSubscriber` (event push with non-blocking channel writes).
  - Types: `SubStateUpdate`, `PropertiesUpdate`.
- **Dependencies**
  - External: `github.com/godbus/dbus/v5`.
  - Internal: `Conn` fields, `GetUnitPathProperties`, `unitName`, `jobComplete`.
- **Integration role**
  - Central async path connecting low-level DBus signals to:
    - job completion notifications (`methods.go` async APIs),
    - realtime-ish state/property streams for callers.
- **Risks**
  - Non-blocking sends may drop updates when channels are full; only best-effort error reporting.
  - Substate workaround intentionally ignores some signals for unloaded units; can miss rapid transient transitions.
  - `SubscribeUnitsCustomContext` uses periodic polling (`time.After(interval)`), not pure evented behavior.
  - Potential type assertion panics if unexpected signal payload shape appears (assumes systemd contract).
- **Study notes**
  - Distinguish two subscription modes: event-driven callbacks vs polling diffs.
  - The ignore-cache logic is key to preventing UnitNew/UnitRemoved feedback loops.

---

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go`

- **Purpose**: Adds unit-name filtering on top of subscription stream APIs.
- **Important symbols/config**
  - `SubscriptionSet{*set, conn *Conn}`.
  - `SubscribeContext` delegates to `SubscribeUnitsCustomContext` with:
    - fixed interval `time.Second`,
    - comparator `mismatchUnitStatus`,
    - filter that only passes units present in the set.
  - `mismatchUnitStatus` compares only name/description/load+active+sub states.
- **Dependencies**
  - Internal: `set` utility (`set.go`), `Conn.SubscribeUnitsCustomContext`, `UnitStatus`.
  - Standard: `context`, `time`.
- **Integration role**
  - Convenience layer for consumers wanting targeted monitoring without processing all unit churn.
- **Risks**
  - Coarse polling interval (1s) may delay visibility.
  - Comparator ignores some `UnitStatus` fields (`JobId`, `JobType`, paths), so those changes alone won’t trigger updates.
- **Study notes**
  - Good for scoped monitoring, but not a full fidelity event stream. For full property transitions, use properties subscriber path.

