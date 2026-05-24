# Research: sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go

Source group: `group-033264-7fabff34d7be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/dbus.go`

**Purpose**
- Defines the core `Conn` type and connection lifecycle for talking to `org.freedesktop.systemd1` over D-Bus.
- Provides path escaping/unescaping helpers used to map unit names to D-Bus object paths.

**Important symbols / configuration**
- `Conn`: holds two independent D-Bus connections:
  - `sysconn/sysobj` for method calls.
  - `sigconn/sigobj` for signal consumption.
- Constructors:
  - `NewWithContext`, `NewSystemConnectionContext`, `NewUserConnectionContext`, `NewSystemdConnectionContext`.
  - Root fallback behavior: if system bus connect fails and `euid==0`, tries direct `/run/systemd/private`.
- Auth helpers:
  - `dbusAuthConnection` uses `AuthExternal(strconv.Itoa(os.Getuid()))`.
  - `dbusAuthHelloConnection` additionally performs `Hello()`.
- Path helpers:
  - `PathBusEscape`, `pathBusUnescape`, `needsEscape`.

**Dependencies**
- External: `github.com/godbus/dbus/v5`.
- Internal coupling: initializes maps and signal dispatch consumed by methods/subscription files.

**Integration role**
- Foundational entrypoint for all higher-level unit/job/property operations in this vendored `go-systemd` package.

**Risks**
- `AddMatch` setup calls in `NewConnection` ignore returned errors.
- `Close()` assumes both connections exist and are valid.
- `pathBusUnescape` tolerates malformed `_xx` sequences silently (best-effort decode).

**Study notes**
- Two-connection design avoids method-call and signal-handling contention.
- Escaping rule mirrors systemd object-path serialization (including first-char digit handling).

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/methods.go`

**Purpose**
- Implements most systemd Manager API wrappers: start/stop/reload/restart units, query properties, list units/jobs/files, unit-file enable/disable/mask flows, and newer cgroup operations.

**Important symbols / configuration**
- `Who` (`All`, `Main`, `Control`) for `KillUnitWithTarget`.
- Job flow:
  - `startJob` issues method call and registers completion channel by returned job path.
  - `jobComplete` handles `JobRemoved` signal and fan-outs result strings.
- Property access:
  - `getProperties`, `getProperty`, `GetUnit*`, `GetServiceProperty*`, `SetUnitPropertiesContext`.
- Generic conversion helpers:
  - `convertSlice[T]`, `storeSlice[T]` for D-Bus array decoding.
- Data models:
  - `UnitStatus`, `JobStatus`, `UnitFile`, `Enable/Disable/Mask/Unmask...Change`.

**Dependencies**
- External: `dbus/v5`, stdlib `context`, `path`, `strconv`, `errors`, `fmt`.
- Internal: `unitPath`, `unitName`, `PathBusEscape` from same package; signal completion from `dispatch`.

**Integration role**
- Core operational API layer used by consumers to manage systemd state and unit-file lifecycle through typed Go calls.

**Risks**
- Channel backpressure: if caller does not drain job result channel, job processing can stall (explicitly documented).
- Some legacy APIs suppress errors (`KillUnit`/`KillUnitContext` style).
- `Prop`/interface mismatches or unexpected D-Bus signatures can fail runtime conversion.
- Job ID parse may return `0` on conversion failure even if real job exists.

**Study notes**
- Most non-context methods are compatibility shims to `...Context`.
- `ListUnitsByNamesContext` behavior differs from pattern filtering (returns inactive/non-existing statuses too).

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/properties.go`

**Purpose**
- Provides builders for transient-unit and runtime property payloads (`Property`, `PropertyCollection`) used in D-Bus calls.

**Important symbols / configuration**
- `Property{Name, Value dbus.Variant}` is the fundamental key/value transport.
- `PropExecStart`, `PropRemainAfterExit`, `PropType`, `PropDescription`, dependency helpers (`PropRequires`, `PropAfter`, etc.), `PropSlice`, `PropPids`.
- Internal `execStart` struct encodes the expected `ExecStart` D-Bus payload shape.

**Dependencies**
- External: `dbus.MakeVariant`.
- Internal: consumed by `StartTransientUnit*` and `SetUnitPropertiesContext`.

**Integration role**
- Canonical encoding layer so callers don’t handcraft raw `dbus.Variant` structures for common systemd properties.

**Risks**
- `PropExecStart(command []string, ...)` indexes `command[0]`; empty input will panic.
- Helpers do not validate semantic correctness of property names/values against target unit type.

**Study notes**
- Mostly thin constructors; correctness depends on systemd’s runtime property acceptance and unit-type compatibility.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/set.go`

**Purpose**
- Minimal thread-safe string set utility used by subscription filtering.

**Important symbols / configuration**
- `set{data map[string]bool, mu sync.Mutex}`.
- Methods: `Add`, `Remove`, `Contains`, `Length`, `Values`, `newSet`.

**Dependencies**
- Stdlib `sync` only.

**Integration role**
- Backing store for `SubscriptionSet` membership checks.

**Risks**
- Uses `Mutex` (not `RWMutex`), so high read concurrency can serialize.
- `Values()` returns snapshot order as map iteration order (non-deterministic).

**Study notes**
- Intent is simplicity over performance; scope is narrow.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/subscription.go`

**Purpose**
- Implements signal subscription, dispatch loop, polling-based unit change subscription, and push-style substate/properties subscribers.

**Important symbols / configuration**
- Constants:
  - `cleanIgnoreInterval = 10s`, `ignoreInterval = 30ms`.
- `Subscribe`/`Unsubscribe` for systemd event stream.
- `dispatch()` goroutine:
  - listens on signal channel (`signalBuffer` from `dbus.go`),
  - handles `JobRemoved`, `UnitNew`, `PropertiesChanged`,
  - triggers `sendSubStateUpdate` / `sendPropertiesUpdate`.
- Polling API:
  - `SubscribeUnitsCustomContext` diffs `ListUnitsContext` snapshots each interval.
- Push APIs:
  - `SetSubStateSubscriber`, `SetPropertiesSubscriber`.

**Dependencies**
- External: `dbus/v5`.
- Internal: `ListUnitsContext`, `GetUnitPathProperties`, `unitName`, job listener machinery.

**Integration role**
- Event-distribution layer for consumers that need ongoing state updates rather than one-shot queries.

**Risks**
- Non-blocking channel writes can drop updates when consumer channels are full (error maybe also dropped).
- `dispatch` uses direct type assertions on signal body indexes/types; malformed/unexpected signals could panic.
- `Subscribe` ignores errors from `AddMatch` calls.
- Ignore-window workaround can miss very fast transient-unit transitions by design.
- Minor logging bug path: failed `info.Id` cast logs `err` variable that may not represent that failure.

**Study notes**
- Important design tradeoff: combines true signal handling with polling-diff API for unit lists.
- Ignore-map logic is a deliberate workaround for systemd signal side effects when querying unloaded units.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go`

**Purpose**
- Adds unit-name filtering on top of subscription flow via a maintained membership set.

**Important symbols / configuration**
- `SubscriptionSet{*set, conn *Conn}`.
- `SubscribeContext` delegates to `SubscribeUnitsCustomContext` with:
  - interval `time.Second`,
  - comparator `mismatchUnitStatus`,
  - filter `!set.Contains(unit)`.

**Dependencies**
- Internal: `set` helper, `Conn.SubscribeUnitsCustomContext`, `UnitStatus`.

**Integration role**
- Convenience API for “watch only these units” without requiring caller-side filtering.

**Risks**
- Polling interval fixed to 1s in this helper; not ideal for low-latency or low-overhead needs.
- Filtering is name-based membership only; aliasing/multiple unit names can still surprise consumers.

**Study notes**
- `mismatchUnitStatus` intentionally compares only name/description and state fields, not full struct fields (e.g., job metadata).

