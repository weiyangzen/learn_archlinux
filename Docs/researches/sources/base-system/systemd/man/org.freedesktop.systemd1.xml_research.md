# Research: sources/base-system/systemd/man/org.freedesktop.systemd1.xml

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/man/org.freedesktop.systemd1.xml`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/man/org.freedesktop.systemd1.xml/chunk-9ed7a87590d2-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/man/org.freedesktop.systemd1.xml/chunk-9ed7a87590d2-00002-of-00003_research.md` |
| 3 | 524288-592073 | `Docs/researches/chunks/sources/base-system/systemd/man/org.freedesktop.systemd1.xml/chunk-9ed7a87590d2-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9ed7a87590d2-00001-of-00003`

## `sources/base-system/systemd/man/org.freedesktop.systemd1.xml` (chunk `00001/00003`)

### Purpose
This chunk is the front half of the `org.freedesktop.systemd1(5)` DocBook manpage, defining the D-Bus API contract exposed by systemd’s manager (`PID 1`) and unit objects. It mixes introspection-style interface listings with explanatory semantics and security policy notes.

### Important Symbols / Configuration
- Core interfaces shown:
  - `org.freedesktop.systemd1.Manager` on `/org/freedesktop/systemd1`
  - `org.freedesktop.systemd1.Unit`
  - `org.freedesktop.systemd1.Service`
  - Start of `org.freedesktop.systemd1.Socket` (truncated in this chunk)
- High-value Manager methods:
  - Unit/job lifecycle (`StartUnit*`, `StopUnit`, `Reload*`, `EnqueueUnitJob`, `CancelJob`, `ClearJobs`)
  - Unit file enablement (`EnableUnitFiles*`, `DisableUnitFiles*`, `Preset*`, `Mask/Unmask`, `SetDefaultTarget`)
  - Environment mutation (`SetEnvironment`, `UnsetEnvironment`, `UnsetAndSetEnvironment`)
  - System actions (`Reboot`, `PowerOff`, `KExec`, `SoftReboot`, `SwitchRoot`, `Reexecute`)
- Security-relevant annotations:
  - `@org.freedesktop.systemd1.Privileged("true")` on sensitive methods/properties
  - Polkit action mapping in “Security” sections (`manage-units`, `manage-unit-files`, `set-environment`, `reload-daemon`)
- Time/value conventions:
  - Bus time properties are generally in microseconds (`…USec`)
  - Extensive `EmitsChangedSignal` metadata (`const`, `false`, `invalidates`) affects subscription/update logic
- Notable maintenance signal:
  - Many inline comments like `<!--method/property ... is not documented!-->` indicate known doc gaps vs exposed API surface.
- Generated doc plumbing:
  - Large auto-generated `<variablelist ... generated="True" extra-ref="..."/>` cross-reference blocks.

### Dependencies
- Doc format/tooling: DocBook XML v4.5 + XInclude (`xmlns:xi`)
- Included aux docs: `version-info.xml`, `unit-states.xml`
- External conceptual dependencies:
  - D-Bus standard interfaces (`Peer`, `Introspectable`, `Properties`)
  - polkit authorization model
  - Linux primitives/manpages referenced (`pidfd_open(2)`, `sigqueue(3)`, etc.)
  - systemd companion APIs/docs (`org.freedesktop.login1`, `systemd.exec(5)`, `systemd.resource-control(5)`)

### Integration Role
This file is a canonical API reference tying:
- D-Bus signatures (types, object paths, signals, properties),
- runtime behavior semantics (job tracking, state transitions, marker normalization),
- and authorization requirements
into one contract for CLI tools, UIs, orchestration agents, and library bindings that drive systemd over D-Bus.

### Risks / Footguns
- API/doc drift risk is explicit (many “not documented” markers despite listed symbols).
- Very large mutable surface: clients can over-assume stability of low-level/debug outputs (`Dump*` explicitly unstable).
- Signal usage is easy to get wrong: clients must call `Subscribe()` and handle async job completion race-free.
- Unit mismatch risk: config docs often use seconds, bus uses microseconds.
- High-impact methods (`Reboot`, `PowerOff`, `SwitchRoot`, `SetEnvironment`) are exposed in same interface; callers must strictly gate privilege and intent.

### Study Notes
- Treat this chunk as schema + semantics baseline; chunk is incomplete (Socket section truncates mid-property list).
- For deeper analysis next pass, map:
  - Manager methods to Unit/Service method twins (round-trip optimization pattern),
  - `EmitsChangedSignal` modes to watcher behavior,
  - undocumented-listed symbols to later textual explanations (if present in later chunks).

### Chunk 2: `chunk-9ed7a87590d2-00002-of-00003`

## CHUNK Notes — `sources/base-system/systemd/man/org.freedesktop.systemd1.xml` (`chunk-9ed7a87590d2-00002-of-00003`)

### Purpose
This chunk documents a large middle section of the `org.freedesktop.systemd1` D-Bus API reference, focused on type-specific unit object interfaces (`Socket`, `Target`, `Device`, `Mount`, `Automount`, `Timer`, `Swap`, `Path`, `Slice`) and their exposed methods/properties.

### Important symbols/configuration
- Common D-Bus interface structure is repeated:
  - `org.freedesktop.systemd1.<UnitType>`
  - `org.freedesktop.systemd1.Unit` (shared base)
  - `org.freedesktop.DBus.{Peer,Introspectable,Properties}`
- Recurrent process-control methods on some unit types:
  - `GetProcesses(out a(sus))`
  - `AttachProcesses(in s subcgroup, in au pids)`
  - `RemoveSubgroup(in s subcgroup, in t flags)`
- Heavy reuse of execution-context and sandbox/resource properties across unit types (limits, namespace restrictions, credentials, capability bounds, filesystem protections, logging, cgroup metrics).
- `@...EmitsChangedSignal("const"|"false"|"invalidates")` is important API behavior metadata:
  - `const`: static after load
  - `false`: property changes do not emit standard change signal
  - `invalidates`: clients should re-fetch value
- Unit-type-specific highlights in this chunk:
  - `Device`: `SysFSPath`
  - `Mount`: `Where`, `What`, `Type`, `ExecMount/ExecUnmount/ExecRemount`, `Result`
  - `Automount`: `Where`, `ExtraOptions`, `TimeoutIdleUSec`
  - `Timer`: `Unit`, `TimersMonotonic`, `TimersCalendar`, next/last elapse fields
  - `Swap`: `What`, `Priority`, `ExecActivate/ExecDeactivate`, `Result`
  - `Path`: `Paths`, `TriggerLimitIntervalUSec`, `TriggerLimitBurst`
  - `Slice`: `ConcurrencyHardMax`, `ConcurrencySoftMax`, `NCurrentlyActive`

### Dependencies
- Depends on systemd’s D-Bus object model and shared `Unit` property set.
- Mentions external executables/commands as operational backing for some unit types:
  - `/usr/bin/mount`, `/usr/bin/umount`
  - `swapon(8)`, `swapoff(8)`
- Documentation build pipeline dependency is visible via autogenerated cross-reference blocks (`systemd.directives`).

### Integration role
- This file is a contract document for D-Bus clients (e.g., tooling using introspection/bus APIs) and for mapping unit-file directives to runtime API fields.
- The repeated “maps directly to unit file settings” language indicates it serves as canonical linkage between declarative unit config and observable runtime state.

### Risks / gaps
- Many explicit comments: `property ... is not documented` / `method ... is not documented`; indicates incomplete narrative docs despite interface exposure.
- Large duplicated property inventories across unit types increase maintenance burden and risk of drift.
- Autogenerated cross-reference sections may become stale/noisy if generation and manual edits diverge.
- Signal semantics (`false`/`invalidates`) can be easy for client authors to misuse, causing stale cache bugs.

### Study notes
- Treat this as API-surface reference first, explanatory prose second.
- Focus learning on:
  1. Shared `Unit` property families vs truly type-specific fields.
  2. `Result` enum meanings per unit type (mostly aligned with service semantics, but narrower on some types).
  3. Timer tuple layouts (`a(stt)`, `a(sst)`) and monotonic vs realtime timing model.
  4. Change-notification semantics (`const`, `false`, `invalidates`) for robust D-Bus client design.

### Chunk 3: `chunk-9ed7a87590d2-00003-of-00003`

## Chunk `chunk-9ed7a87590d2-00003-of-00003`  
**Source:** `sources/base-system/systemd/man/org.freedesktop.systemd1.xml` (partial tail chunk)

- **Purpose**
  - This chunk covers the end of the `org.freedesktop.systemd1` D-Bus manpage: scope/slice property references, full `Scope` and `Job` interface introspection examples, usage examples (`gdbus`, `busctl`), and a large per-object **History** changelog by systemd version.
  - It acts as API contract documentation plus version-tracking metadata for downstream clients.

- **Important symbols / configuration surfaced here**
  - `org.freedesktop.systemd1.Scope` methods/signals: `Abandon()`, `GetProcesses()`, `AttachProcesses()`, `RemoveSubgroup()`, `RequestStop()`.
  - `Scope` control semantics: `Controller` property + `RequestStop()` cooperative shutdown path (vs direct `SIGTERM` fallback).
  - Resource-control heavy property set exposed on scope/slice objects: CPU/memory/IO limits, pressure-watch knobs (`*PressureWatch`, `*PressureThresholdUSec`), OOM controls (`ManagedOOM*`, `OOMRules`, counters), networking filters (`IPAddressAllow/Deny`, `NFTSet`, bind restrictions), delegation/cgroup knobs.
  - `ManagedOOMMemoryPressureDurationUSec` is explicitly documented as the D-Bus-side destination for unit setting `ManagedOOMMemoryPressureDurationSec=` (unit conversion note: microseconds).
  - `org.freedesktop.systemd1.Job`: `Cancel()`, `GetAfter()`, `GetBefore()`, properties `Id`, `Unit`, `JobType`, `State`, `ActivationDetails`.

- **Dependencies and references**
  - Depends on systemd D-Bus interfaces (`Manager`, `Unit`, `Scope`, `Job`) and DocBook/autogenerated directive cross-reference machinery (`generated="True"`, “do not edit” blocks).
  - Normative linkage to `systemd.resource-control(5)` for resource/OOM settings and to systemd tooling (`gdbus`, `busctl`) for inspection.
  - Includes external versioning fragment via `<xi:include href="org.freedesktop.locale1.xml" xpointer="versioning"/>`.

- **Integration role**
  - Serves as the bridge between unit file configuration and runtime D-Bus introspection for orchestration tools, desktop/session managers, container supervisors, and observability consumers.
  - History section is crucial for feature-gating by systemd version (251–261 additions, deprecations, removals).

- **Risks / caveats in this chunk**
  - Many `<!-- ... is not documented! -->` markers indicate incomplete prose despite listed properties/methods; consumers may over-rely on introspection signatures without behavioral guarantees.
  - Version drift risk: features added/removed across releases (e.g., `StartAuxiliaryScope()` added/deprecated/removed) require strict runtime capability checks.
  - Naming inconsistency appears in history (`RemoveSubGroup()` vs `RemoveSubgroup()` elsewhere), suggesting possible doc typo or alias ambiguity.
  - Some history lines show minor formatting irregularities (missing separators), reducing parse reliability for automated doc scrapers.

- **Study notes**
  - Treat introspection listings as schema hints; validate behavior against actual daemon version and related manpages.
  - For client compatibility layers, build a per-version capability map from this history section.
  - Prioritize deeper follow-up on undocumented-but-exposed properties (`OOMRules`, pressure watches, network bind filters, BPF/NFT fields) before depending on them in production logic.
