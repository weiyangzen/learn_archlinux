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
