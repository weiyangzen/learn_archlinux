# Research: sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go

Source group: `group-028830-e2fe4799389a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/dbus.go`
- **Purpose**: Core connection/bootstrap layer for systemd D-Bus access. Creates authenticated connections, holds shared connection state, and provides path escaping utilities used by unit/object path translation.
- **Important symbols/config**:
  - `Conn` with dual connections: `sysconn/sysobj` for method calls, `sigconn/sigobj` for signal stream.
  - `NewWithContext`, `NewSystemConnectionContext`, `NewUserConnectionContext`, `NewSystemdConnectionContext`, `NewConnection`.
  - `PathBusEscape` / `pathBusUnescape` and `needsEscape` for systemd object-path encoding.
  - `signalBuffer = 100` for signal channel buffering.
  - `dbusAuthConnection` uses `AuthExternal(uid)` explicitly to avoid username lookup.
- **Dependencies**:
  - `github.com/godbus/dbus/v5`
  - stdlib: `context`, `os`, `strconv`, `strings`, `sync`, etc.
- **Integration role**:
  - Entry point used by higher-level unit/job/property APIs in sibling files.
  - Registers D-Bus match rule for `JobRemoved` and starts async `dispatch()`.
- **Risks**:
  - `Close()` assumes non-nil connections.
  - New connection fallback behavior depends on `os.Geteuid()==0` and `/run/systemd/private` availability.
  - Path unescape decodes `_xx`; malformed escapes silently pass through partially.
- **Study notes**:
  - Two independent bus connections are intentional to avoid interference between call and signal paths.
  - Direct systemd connection skips `Hello` by design.

---

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/methods.go`
- **Purpose**: Main API surface for invoking systemd manager operations: unit lifecycle, property access, listing/querying units/jobs/files, enable/disable/mask flows, and newer actions like freeze/thaw/attach processes.
- **Important symbols/config**:
  - Job flow: `startJob`, `jobComplete`, channel-based completion keyed by job object path.
  - Unit ops: `StartUnitContext`, `StopUnitContext`, `Restart...`, `StartTransientUnit...`, `KillUnitWithTarget`.
  - Query ops: `ListUnits...`, `ListUnitFiles...`, `ListJobsContext`, `GetUnitByPID`, `GetUnitNameByPID`.
  - Property ops: `getProperties`, `getProperty`, `SetUnitPropertiesContext`.
  - Conversion helpers: generic `convertSlice[T]`, `storeSlice[T]`.
  - Types: `Who`, `UnitStatus`, `UnitFile`, `JobStatus`, `EnableUnitFileChange` and related change structs.
- **Dependencies**:
  - Uses `Conn` from `dbus.go` and property types from `properties.go`.
  - D-Bus method names are hardcoded to `org.freedesktop.systemd1.Manager.*`.
- **Integration role**:
  - Functional adapter from Go calls to systemd D-Bus RPCs; this is what containerd-side callers typically consume.
  - Deprecation wrappers keep backward compatibility while pushing `Context` variants.
- **Risks**:
  - Completion channels can block dispatch if caller does not drain (`startJob` docs call this out).
  - Some APIs require specific systemd versions (`ListUnitsByNames` >= v230, freeze/thaw require cgroup v2).
  - `jobID` parsing can return `0` even on success if object path parsing fails.
- **Study notes**:
  - `unitPath()` + `PathBusEscape()` are central for reliable per-unit property lookups.
  - Generic slice conversion significantly reduces repetitive D-Bus decoding code.

---

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/properties.go`
- **Purpose**: Defines typed property payload helpers for transient units and runtime property mutation.
- **Important symbols/config**:
  - `Property{Name, Value dbus.Variant}`
  - `PropertyCollection` for auxiliary transient units.
  - Helpers like `PropExecStart`, `PropDescription`, `PropType`, `PropSlice`, `PropPids`, plus many dependency setters (`PropRequires`, `PropAfter`, etc.).
  - Internal `execStart` struct matches systemd’s `ExecStart` D-Bus tuple layout.
- **Dependencies**:
  - `github.com/godbus/dbus/v5` for variant encoding.
- **Integration role**:
  - Used directly by `StartTransientUnit...` and `SetUnitPropertiesContext` in `methods.go`.
- **Risks**:
  - `PropExecStart(command []string, ...)` assumes `command[0]` exists; empty input will panic.
  - No validation of property names/values against systemd version or unit type.
- **Study notes**:
  - This file is mostly ergonomic wrappers; correctness still depends on systemd-side property compatibility.

---

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/set.go`
- **Purpose**: Small mutex-protected string set utility.
- **Important symbols/config**:
  - `set{data map[string]bool, mu sync.Mutex}`
  - Methods: `Add`, `Remove`, `Contains`, `Length`, `Values`, `newSet`.
- **Dependencies**:
  - stdlib `sync` only.
- **Integration role**:
  - Backing store for `SubscriptionSet` filtering in `subscription_set.go`.
- **Risks**:
  - `Values()` iteration order is map-randomized (non-deterministic).
- **Study notes**:
  - Simple coarse lock is sufficient for low-cardinality subscription filters.

---

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/subscription.go`
- **Purpose**: Signal subscription and event dispatch system for unit/substate/property change tracking.
- **Important symbols/config**:
  - `Subscribe`/`Unsubscribe` and `dispatch()` goroutine over `signalBuffer` channel.
  - Polling API: `SubscribeUnitsCustomContext` diffing `ListUnitsContext` snapshots on interval.
  - Push APIs: `SetSubStateSubscriber`, `SetPropertiesSubscriber`.
  - Ignore workaround knobs: `ignoreInterval = 30ms`, `cleanIgnoreInterval = 10s`.
  - Update structs: `SubStateUpdate`, `PropertiesUpdate`.
- **Dependencies**:
  - D-Bus signal handling via `godbus`.
  - Uses `GetUnitPathProperties`, `unitName`, and Conn subscriber fields.
- **Integration role**:
  - Bridges low-level D-Bus signals to consumer-facing Go channels for reactive unit monitoring.
- **Risks**:
  - Non-blocking channel sends can drop updates/errors when buffers fill.
  - Known race/wart handling (`shouldIgnore`) intentionally suppresses some near-immediate transitions.
  - Some type assertions on signal bodies are unchecked and could panic if signal schema differs unexpectedly.
- **Study notes**:
  - There are two monitoring models: interval-diff polling and signal-driven updates; each has different fidelity/overhead tradeoffs.

---

### `sources/virtualization-containers/containerd/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go`
- **Purpose**: Filtered subscription wrapper for tracking only selected units.
- **Important symbols/config**:
  - `SubscriptionSet{*set, conn *Conn}`
  - `SubscribeContext` delegates to `SubscribeUnitsCustomContext` with `time.Second` interval and `mismatchUnitStatus`.
  - `mismatchUnitStatus` compares only identity/description and state fields.
- **Dependencies**:
  - Depends on `set.go` and `subscription.go` APIs.
- **Integration role**:
  - Convenience layer for callers that want focused monitoring without full-unit stream noise.
- **Risks**:
  - Filtering is polling-based (`TODO` notes not fully evented), so rapid transitions between polls can be missed.
  - Equality excludes some `UnitStatus` fields (`Followed`, job fields), so changes there are not surfaced.
- **Study notes**:
  - Good default for targeted observers; not suitable when full transition fidelity is required.

