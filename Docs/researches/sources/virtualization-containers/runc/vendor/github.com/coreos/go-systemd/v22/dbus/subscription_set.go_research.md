# Research: sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go

Source group: `group-037091-4dd5a07ca46c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/dbus.go`
- **Purpose:** Core connection/bootstrap layer for systemd D-Bus access, including path escaping helpers and authenticated connection setup.
- **Important symbols/configuration:** `Conn` (separate `sysconn` for method calls and `sigconn` for signals), `PathBusEscape`/`pathBusUnescape`, `signalBuffer=100`, constructors (`NewWithContext`, `NewSystemConnectionContext`, `NewUserConnectionContext`, `NewSystemdConnectionContext`), auth helpers (`dbusAuthConnection`, `dbusAuthHelloConnection`).
- **Dependencies:** `github.com/godbus/dbus/v5`, plus stdlib `context`, `os`, `strconv`, `strings`, `sync`, `encoding/hex`, `fmt`.
- **Integration role:** Foundational object used by all method wrappers and subscription/event handling in sibling files.
- **Risks:** `AddMatch` setup call result is not checked; `pathBusUnescape` decodes `_xx` sequences opportunistically; `NewConnection` requires `dialBus` to return independent connections; fixed signal buffer can become pressure point under high signal rate.
- **Study notes:** Direct `/run/systemd/private` mode skips `Hello`; EXTERNAL auth uses numeric UID explicitly to avoid username lookup behavior.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/methods.go`
- **Purpose:** High-level API surface for systemd manager operations (unit lifecycle, properties, listing, unit-file enablement/masking, jobs, cgroup actions).
- **Important symbols/configuration:** `Who` (`All`, `Main`, `Control`), `startJob`/`jobComplete`, unit/property helpers (`unitPath`, `unitName`, `getProperties`, `getProperty`), conversion helpers (`convertSlice[T]`, `storeSlice[T]`), data structs (`UnitStatus`, `UnitFile`, `JobStatus`, `EnableUnitFileChange`, etc.).
- **Dependencies:** `github.com/godbus/dbus/v5`, stdlib `context`, `path`, `strconv`, `fmt`, `errors`.
- **Integration role:** Main operational entrypoints used by callers; also used by subscription polling (`ListUnitsContext`) and substate lookups (`GetUnitPathProperties`).
- **Risks:** `startJob` holds `jobListener` lock across remote call when channel is provided; caller must drain job result channel or dispatch path can stall; many methods are stringly-typed D-Bus interface/method names and depend on systemd method availability/version.
- **Study notes:** Many non-`Context` methods are deprecated wrappers; generic `storeSlice` pattern is central to decoding D-Bus array returns safely.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/properties.go`
- **Purpose:** Builders for transient-unit/property payloads encoded as D-Bus variants.
- **Important symbols/configuration:** `Property`, `PropertyCollection`, `execStart`, helpers like `PropExecStart`, `PropType`, `PropDescription`, and many dependency helpers (`PropRequires`, `PropAfter`, `PropWants`, etc.), plus `PropSlice`/`PropPids`.
- **Dependencies:** `github.com/godbus/dbus/v5`.
- **Integration role:** Input constructors for APIs like `StartTransientUnit*` and `SetUnitProperties*` in `methods.go`.
- **Risks:** `PropExecStart` assumes `command[0]` exists (panic on empty slice); property names/values are validated by systemd at runtime, so invalid combinations fail late.
- **Study notes:** These helpers map closely to systemd unit-file semantics but are transported as D-Bus variants.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/set.go`
- **Purpose:** Minimal mutex-protected string set utility.
- **Important symbols/configuration:** `set{data map[string]bool, mu sync.Mutex}` with `Add`, `Remove`, `Contains`, `Length`, `Values`, `newSet`.
- **Dependencies:** stdlib `sync`.
- **Integration role:** Backing collection for `SubscriptionSet` filtering.
- **Risks:** `Values()` order is nondeterministic (map iteration); uses `Mutex` not `RWMutex` (simple but coarser contention profile).
- **Study notes:** Straightforward helper; no package-external complexity.

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/subscription.go`
- **Purpose:** Event subscription/polling mechanisms for unit status and property changes.
- **Important symbols/configuration:** `Subscribe`/`Unsubscribe`, `dispatch` goroutine, `SubscribeUnitsCustomContext` diff loop, `SubStateUpdate`, `PropertiesUpdate`, ignore-window logic (`ignoreInterval=30ms`, `cleanIgnoreInterval=10s`) to suppress systemd signal feedback loops.
- **Dependencies:** `github.com/godbus/dbus/v5`, stdlib `context`, `time`, `errors`, `log`.
- **Integration role:** Connects D-Bus signals to user channels; relies on `methods.go` calls (`ListUnitsContext`, `GetUnitPathProperties`) for snapshots/details.
- **Risks:** Several unchecked type assertions on `signal.Body` can panic if signal shape is unexpected; non-blocking channel writes intentionally drop updates when buffers are full; `AddMatch` call errors are ignored; substate path is explicitly best-effort (can miss transitions).
- **Study notes:** Two models coexist: polling diffs (`SubscribeUnits*`) and signal-driven pushes (`SetSubStateSubscriber`/`SetPropertiesSubscriber`).

### FILE: `sources/virtualization-containers/runc/vendor/github.com/coreos/go-systemd/v22/dbus/subscription_set.go`
- **Purpose:** Filtered subscription wrapper that emits updates only for a maintained set of unit names.
- **Important symbols/configuration:** `SubscriptionSet` (embeds `*set` + `conn`), `SubscribeContext` (polls every `1s` via `SubscribeUnitsCustomContext`), `mismatchUnitStatus` comparator (checks name/description/load/active/substate only).
- **Dependencies:** stdlib `context`, `time`; internal dependency on `set` and `Conn`.
- **Integration role:** Convenience layer for scoped monitoring without consuming all unit updates.
- **Risks:** Comparator ignores job/follow fields, so some meaningful changes are intentionally filtered out; still polling-based (TODO notes not fully evented).
- **Study notes:** Filtering function semantics are inverted (`true` means “skip unit”); membership checks are thread-safe via underlying `set`.

