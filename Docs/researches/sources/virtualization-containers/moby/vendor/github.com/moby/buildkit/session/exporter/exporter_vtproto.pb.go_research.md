# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/exporter/exporter_vtproto.pb.go

Source group: `group-033602-9d596cbae421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/exporter/exporter.pb.go`
- **Purpose:** Generated protobuf message/descriptor code for `exporter.proto` (Go message structs, getters, reflection, descriptor metadata).
- **Important symbols/config:**
  - Messages: `FindExportersRequest`, `FindExportersResponse`, `ExporterRequest`.
  - Fields: `metadata map[string][]byte`, `refs []string`, `exporters []*ExporterRequest`, `Type string`, `Attrs map[string]string`.
  - Service descriptor constants embedded in raw descriptor (`Exporter.FindExporters`).
  - Version guards: `protoimpl.EnforceVersion(...)`.
- **Dependencies:** `google.golang.org/protobuf` (`protoreflect`, `protoimpl`), plus `sync`, `unsafe`, `reflect`.
- **Integration role:** Canonical wire model used by BuildKit exporter session RPC paths; other generated files (`*_grpc.pb.go`, `*_vtproto.pb.go`) build on these types.
- **Risks:**
  - Generated file; manual edits will be overwritten.
  - Uses `unsafe` for descriptor byte slicing/compression; depends on generator/runtime compatibility.
  - Map fields (`metadata`, `Attrs`) are semantically unordered.
- **Study notes:** Treat this as schema-to-Go mapping reference; behavioral logic is minimal, so focus review effort on `.proto` and runtime callers.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/exporter/exporter.proto`
- **Purpose:** Source-of-truth schema and gRPC contract for exporter discovery.
- **Important symbols/config:**
  - `package moby.exporter.v1`
  - `option go_package = "github.com/moby/buildkit/session/exporter"`
  - Service `Exporter` with unary RPC `FindExporters`.
  - Request: `metadata` (string->bytes), `refs` (repeated string).
  - Response: repeated `ExporterRequest` (`Type`, `Attrs`).
- **Dependencies:** Protobuf v3 syntax; compiled by `protoc` into Go protobuf + gRPC + vtprotobuf artifacts.
- **Integration role:** Contract boundary between exporter-capability provider and client in BuildKit session layer.
- **Risks:**
  - Field names `Type`/`Attrs` are capitalized in proto (unusual style); renaming later is wire-breaking unless carefully migrated.
  - `metadata` values are opaque bytes; interpretation must be consistent across client/server.
- **Study notes:** This file is the one to change for API evolution; regenerate all generated outputs together.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/exporter/exporter_grpc.pb.go`
- **Purpose:** Generated gRPC client/server scaffolding for `Exporter` service.
- **Important symbols/config:**
  - `Exporter_FindExporters_FullMethodName = "/moby.exporter.v1.Exporter/FindExporters"`.
  - Client API: `ExporterClient.FindExporters(...)`.
  - Server API: `ExporterServer` interface + `RegisterExporterServer`.
  - Forward-compat type: `UnimplementedExporterServer`.
  - Compatibility constant: `grpc.SupportPackageIsVersion9` (requires gRPC-Go v1.64.0+).
- **Dependencies:** `google.golang.org/grpc`, `grpc/codes`, `grpc/status`, `context`.
- **Integration role:** Connects transport layer to business implementation (`FindExporters` handler/interceptor path).
- **Risks:**
  - Server implementations should embed `UnimplementedExporterServer` **by value**; pointer embedding can panic (guarded by runtime test in registration).
  - Interceptor chain can alter behavior/latency/error mapping.
- **Study notes:** Trace actual implementation of `FindExporters` in non-generated code to understand exporter selection semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/exporter/exporter_vtproto.pb.go`
- **Purpose:** Generated high-performance protobuf helpers (vtprotobuf): clone/equality/marshal/size/unmarshal for the same message types.
- **Important symbols/config:**
  - Methods per message: `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`.
  - Uses `protohelpers` for varint encoding, skipping unknown fields, overflow/length errors.
  - Preserves `unknownFields` during clone/unmarshal.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`, `google.golang.org/protobuf/proto`, `protoimpl`, `io`, `fmt`.
- **Integration role:** Performance-oriented serialization path that can reduce allocations/CPU compared with generic protobuf reflection paths.
- **Risks:**
  - Map serialization iterates Go maps (`Metadata`, `Attrs`) in random order; byte output may be nondeterministic unless higher-level deterministic marshaling is enforced.
  - Large/untrusted payloads still depend on robust caller-side limits; unmarshal correctly checks overflow/EOF but does not enforce application-level size caps.
- **Study notes:** If debugging wire-level diffs or cache-key mismatches, check whether code path uses vtproto marshal with map fields.

