# Research: sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go

Source group: `group-035188-aeb90056f1c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/dbus.go`
- **Purpose:** Core connection/bootstrap layer for systemd D-Bus access; owns bus dialing/auth/hello, object-path escaping helpers, and shared `Conn` state used by method + subscription code.
- **Important symbols/config:** `Conn` (dual connections: `sysconn` for RPC, `sigconn` for signals), `PathBusEscape` / `pathBusUnescape`, `NewWithContext` (system bus first, root fallback to `/run/systemd/private`), `signalBuffer=100`, `dbusAuthConnection` (EXTERNAL auth via numeric UID).
- **Dependencies:** `github.com/godbus/dbus/v5`, `context`, `os`, `strconv`, `sync`, `encoding/hex`.
- **Integration role:** Foundation for all later unit/job/property operations; `NewConnection` installs `JobRemoved` match and starts `dispatch()`, so higher-level APIs depend on this setup for async job completion.
- **Risks:** `pathBusUnescape` consumes `_xx` patterns even if malformed (can drop bytes silently); `Close()` blindly closes both connections (callers should avoid reuse); `AddMatch` call errors are not checked here.
- **Study notes:** The dual-connection design avoids contention between synchronous method calls and async signal handling; escape rules match systemd object-path encoding and are reused by unit-path helpers in `methods.go`.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/methods.go`
- **Purpose:** Main systemd Manager API surface: start/stop/reload/restart units, transient units, properties, listing units/jobs/files, enable/disable/mask/link ops, freeze/thaw/attach processes.
- **Important symbols/config:** `startJob` + `jobComplete` (job tracking via object-path keyed listener map), `Who` (`all/main/control`) for targeted kill, `UnitStatus`/`JobStatus`/`UnitFile` structs, generic `convertSlice` + `storeSlice` for D-Bus array decoding, `unitPath`/`unitName`.
- **Dependencies:** `dbus.Conn.CallWithContext`, `dbus.Store`, `dbus.Variant`; local helpers from `dbus.go` (`PathBusEscape`, `pathBusUnescape`) and types from `properties.go`.
- **Integration role:** This is the operational API consumed by callers (including Podman-side integrations) to drive systemd unit lifecycle and inspect state, with context-aware versions plus deprecated compatibility wrappers.
- **Risks:** `jobComplete` writes directly to user channels and can block dispatch if channels are unconsumed; many wrappers ignore returned errors by design in deprecated void methods (`KillUnitContext` path); `GetUnitTypePropertiesContext` can fail with “Unknown interface” if type mismatches actual unit.
- **Study notes:** `startJob` lock scope intentionally covers call+registration to reduce race with `JobRemoved`; returned job ID can be `0` even on success (documented), so callers should treat it as best-effort metadata.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/properties.go`
- **Purpose:** Builders for `StartTransientUnit`/property APIs, wrapping unit/service settings into `Property{Name, dbus.Variant}`.
- **Important symbols/config:** `Property`, `PropertyCollection`, `PropExecStart`, many dependency helpers (`PropRequires`, `PropAfter`, etc.), `PropSlice`, `PropPids`.
- **Dependencies:** `github.com/godbus/dbus/v5` for `MakeVariant`; consumed by methods like `StartTransientUnitAux` and `SetUnitPropertiesContext`.
- **Integration role:** Typed convenience layer preventing manual variant construction when composing transient units or runtime unit property updates.
- **Risks:** `PropExecStart` indexes `command[0]` with no guard (panic on empty slice); helpers do not validate semantic correctness of passed unit names/property values.
- **Study notes:** Dependency helpers funnel through `propDependency`, so extending to new dependency property names is trivial and consistent.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/set.go`
- **Purpose:** Small mutex-protected string set abstraction used by subscription filtering.
- **Important symbols/config:** `set{data map[string]bool, mu sync.Mutex}` with `Add/Remove/Contains/Length/Values`, constructor `newSet()`.
- **Dependencies:** `sync`.
- **Integration role:** Embedded by `SubscriptionSet` to manage tracked unit names safely across goroutines.
- **Risks:** Coarse lock for all operations; `Values()` returns map iteration order (non-deterministic).
- **Study notes:** Minimal implementation intentionally favors simplicity over performance/features (no RWMutex, no copy-on-read optimization).

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/subscription.go`
- **Purpose:** Signal subscription + event fanout for unit substate/property changes, plus polling-based unit-diff subscriptions.
- **Important symbols/config:** `Subscribe`/`Unsubscribe`; `dispatch()` goroutine on buffered signal channel (`signalBuffer` from `dbus.go`); `SubStateUpdate`, `PropertiesUpdate`; ignore-window constants `ignoreInterval=30ms`, `cleanIgnoreInterval=10s`; `SubscribeUnitsCustomContext` polling loop.
- **Dependencies:** D-Bus signals via `godbus`, local methods (`GetUnitPathProperties`, `ListUnitsContext`, `unitName`), `time`, `context`, `log`.
- **Integration role:** Bridges low-level systemd signals and higher-level consumer channels; supports both precise property-change stream and periodic “changed units” snapshots.
- **Risks:** Non-blocking sends can drop updates when channels are full (only best-effort error reporting); `Subscribe()` ignores `AddMatch` call errors; polling mode trades correctness/latency for simplicity; ignore-map workaround can miss rapid transient state flips.
- **Study notes:** Important documented caveat: substate stream is for current-view convergence, not guaranteed full transition history due to systemd D-Bus behavior/races.

### `sources/virtualization-containers/podman/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go`
- **Purpose:** Filtered subscription helper limited to an explicit set of unit names.
- **Important symbols/config:** `SubscriptionSet{*set, conn *Conn}`, `SubscribeContext` delegates to `SubscribeUnitsCustomContext` with `time.Second` interval and `mismatchUnitStatus` comparator.
- **Dependencies:** local `set` type (`set.go`), subscription machinery (`subscription.go`), `context`, `time`.
- **Integration role:** Convenience API for consumers that only care about selected units, reducing event noise without reimplementing filter/comparison logic.
- **Risks:** Still polling-based (TODO notes evented future), so update granularity is 1s and rapid transitions may be coalesced/missed.
- **Study notes:** `mismatchUnitStatus` compares only identity/description/load/active/substate fields; job metadata/path changes alone won’t trigger “changed” notifications.

