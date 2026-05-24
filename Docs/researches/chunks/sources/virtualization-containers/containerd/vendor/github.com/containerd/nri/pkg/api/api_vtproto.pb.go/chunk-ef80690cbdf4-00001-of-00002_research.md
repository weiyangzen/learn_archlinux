### CHUNK Notes — `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_vtproto.pb.go` (bytes 0–262144)

**Purpose**
- Generated protobuf fast-path codec file (`protoc-gen-go-plugin v0.1.0`, `protoc v3.20.1`) for NRI API messages from `pkg/api/api.proto`.
- Implements custom `VT` marshal/size/unmarshal paths for many request/response and model structs used around pod/container lifecycle and resource adjustments.

**Important symbols / configuration**
- Version guards: `protoimpl.EnforceVersion(...)` ensure runtime/codegen compatibility.
- Per-message methods follow a pattern:
  - `MarshalVT`, `MarshalToVT`, `MarshalToSizedBufferVT`
  - `SizeVT`
  - `UnmarshalVT`
- Core helpers:
  - `encodeVarint`, `sov`, `soz`
  - unknown field preservation via `m.unknownFields`
- Message families visible in this chunk include:
  - Plugin/config/sync flow: `RegisterPluginRequest`, `ConfigureRequest/Response`, `SynchronizeRequest/Response`
  - Pod/container hooks: `Run/Update/Stop/Remove*`, `Create/Start/Update/Stop/RemoveContainer*`
  - Resource/config models: `PodSandbox`, `Container`, `LinuxResources`, `LinuxCPU`, `LinuxMemory`, `LinuxSeccomp`, `LinuxRdt`, `ContainerAdjustment`, `FieldOwners`, etc.

**Dependencies**
- Standard libs: `fmt`, `io`, `math/bits`.
- Protobuf runtime: `google.golang.org/protobuf/runtime/protoimpl`.
- Strong internal dependency graph across message types via nested `MarshalToSizedBufferVT` / `UnmarshalVT` calls.

**Integration role**
- Acts as wire-format boundary for NRI API objects in vendored containerd code.
- Enables faster protobuf encoding/decoding than reflection-heavy default paths, including explicit sizing and reverse-buffer writes.

**Risks / caveats**
- Generated file: manual edits are brittle and will be overwritten.
- Map marshaling uses Go map iteration (`for k := range ...`), so wire byte order for map entries is non-deterministic (semantically valid protobuf, but can affect byte-level golden tests/signatures).
- Unmarshal on untrusted large payloads can drive allocations (`append` for repeated fields/maps) despite overflow/EOF guards.
- This chunk ends mid-`Container.UnmarshalVT` (truncated), so full-file behavior (later helpers/errors/types) is not fully visible here.

**Study notes**
- To understand behavior changes, review `pkg/api/api.proto` first; this file is mechanical output.
- For debugging wire issues, inspect one message’s `SizeVT` + `MarshalToSizedBufferVT` + `UnmarshalVT` triplet together.
- Treat `unknownFields` handling as forward-compat mechanism; preserve unless intentionally stripping unknowns.
