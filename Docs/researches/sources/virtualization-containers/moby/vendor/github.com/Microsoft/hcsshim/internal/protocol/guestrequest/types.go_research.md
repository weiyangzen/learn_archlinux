# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/protocol/guestrequest/types.go

Source group: `group-032920-20770221d2b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/protocol/guestrequest/types.go`

### Purpose
Defines core request/operation types and constants used by hcsshim guest-side protocol messages (especially v2 schema modify/process-modify requests), plus a fixed set of SCSI controller GUIDs.

### Important symbols and configuration
- Type aliases:
  - `RequestType`, `ResourceType` (string-backed protocol enums)
  - `SignalValueWCOW` (Windows container signal values)
  - `ProcessModifyOperation` (process modify op selector)
  - `STDIOHandle` (which stdio handle(s) to close)
- Request constants:
  - `RequestTypeAdd`, `RequestTypeRemove`, `RequestTypePreAdd`, `RequestTypeUpdate`
- WCOW signal constants:
  - `CtrlC`, `CtrlBreak`, `CtrlClose`, `CtrlLogOff`, `CtrlShutdown`
- Request payload structs:
  - `ModificationRequest { RequestType, ResourceType, Settings interface{} }`
  - `NetworkModifyRequest { AdapterId, RequestType, Settings }`
  - `RS4NetworkModifyRequest { AdapterInstanceId, RequestType, Settings }`
- Storage-related static config:
  - `ScsiControllerGuids []string` with 4 deterministic V5 GUIDs (comment documents namespace GUID and generation pattern).
- Process-modify constants:
  - `ModifyProcessConsoleSize`, `CloseProcessHandle`
  - `STDInHandle`, `STDOutHandle`, `STDErrHandle`, `AllHandles`

### Dependencies
- No imports; pure type/constant declarations.
- JSON field tags define wire format and imply dependency on external marshaling and protocol consumers.
- Comments reference `hcsschema.ProcessModifyRequest` / `hcsschema.CloseHandle`, indicating cross-package contract coupling.

### Integration role
- Serves as a protocol contract anchor for guest request construction/serialization.
- Provides shared string literals to reduce drift across call sites.
- Bridges generic request envelope (`Settings interface{}`) with resource-specific payloads supplied elsewhere.

### Risks
- `Settings interface{}` is weakly typed: compile-time safety is low; runtime/schema mismatch risk is high.
- String-enum protocol values are typo-sensitive and version-sensitive.
- Two network request variants (`AdapterId` vs `AdapterInstanceId`) can be confused across OS/version paths.
- Hard-coded GUID list is critical; accidental edit can break SCSI controller mapping assumptions.
- `omitempty` on fields may hide missing required fields until runtime.

### Study notes
- Trace where `ModificationRequest` and network variants are instantiated to map expected concrete `Settings` shapes.
- Validate how callers choose between `NetworkModifyRequest` and `RS4NetworkModifyRequest`.
- Cross-check process-modify operation handling against `hcsschema` definitions to confirm accepted values and required payload fields.
- Treat this file as canonical literals/types for guestrequest wire compatibility.

