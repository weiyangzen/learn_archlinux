# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema1/schema1.go

Source group: `group-032908-dd4d9385b295`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/schema1/schema1.go`

### Purpose
Defines **HCS schema v1 data contracts** for Windows container/utility VM operations in `hcsshim`: container/process create inputs, query filters, property query types, stats/process/property outputs, and modify-system request envelopes. It is a pure type-definition layer (no logic), used for JSON serialization to/from Host Compute Service.

### Important symbols and configuration
- Build scope: `//go:build windows` (Windows-only compilation).
- Core request models:
  - `ProcessConfig` (process launch fields; includes LCOW-specific fields like `CommandArgs`, `CreateInUtilityVm`, `OCISpecification`).
  - `ContainerConfig` (create-system payload; CPU/memory/storage limits, layers, networking, Hyper-V/LCOW fields, mapped dirs/pipes/disks, device assignment).
  - `ResourceModificationRequestResponse` + enums `RequestType`/`ResourceType` (`Add`/`Remove`, `Network`) for modify operations.
- Query models:
  - `ComputeSystemQuery` (IDs/types/names/owners filters).
  - `PropertyQuery` + `PropertyType` constants (`Statistics`, `ProcessList`, `MappedVirtualDisk`, `GuestConnection`).
- Response/property models:
  - `ContainerProperties`, `Statistics`, `ProcessListItem`, `GuestConnectionInfo`, `MappedVirtualDiskController`, capability structs.
- Version/support signaling is documented inline (e.g., RS4/RS5 notes, V1 vs V2 support differences).
- Extensive `json:",omitempty"` tags control sparse wire payloads.

### Dependencies
- Stdlib: `encoding/json` (`json.RawMessage`), `time`.
- External/internal:
  - `github.com/Microsoft/go-winio/pkg/guid` (`RuntimeID`).
  - `github.com/Microsoft/hcsshim/internal/hcs/schema2` aliased as `hcsschema` (reused `Version` type in guest connection info).

### Integration role
Acts as a **compatibility boundary** between Moby’s vendored `hcsshim` and Windows HCS v1 API payload shapes. Higher-level runtime code builds these structs, marshals to JSON, sends to HCS, then unmarshals HCS responses into these types.

### Risks and sharp edges
- Stringly typed enums/fields (`SystemType`, `ContainerType`, `Cache`, `BootSource`) are easy to mis-set without compile-time validation.
- Schema drift risk: comments indicate OS-version-gated fields (RS4/RS5, V1/V2 differences); unsupported fields may silently no-op or fail at runtime.
- `omitempty` on numeric/bool fields can blur “explicit zero/false” vs “unset” semantics in API behavior.
- Mixed field naming/JSON keys (`InterfaceClassGuid`, `ResourceType`/`Settings`) requires exact wire compatibility.
- `Data interface{}` in modification requests reduces type safety.

### Study notes
- Treat this file as a **wire schema reference**, not business logic.
- When tracing runtime behavior, pair each struct with its caller path where marshal/unmarshal occurs and with HCS API version checks.
- Pay attention to LCOW vs Windows container paths (`CreateInUtilityVM`, OCI spec blob, `ContainerType: "Linux"`).

