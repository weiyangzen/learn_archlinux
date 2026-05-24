# Research: sources/virtualization-containers/moby/daemon/libnetwork/ipams/remote/api/api.go

Source group: `group-032580-ee3809cecca9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/libnetwork/ipams/remote/api/api.go`

**Purpose**
Defines wire-format request/response structs for libnetwork ↔ remote IPAM plugin communication, plus minimal helpers for success/error handling and capability conversion.

**Important symbols / configuration**
- `Response`
  - Base response envelope with `Error string`.
  - `IsSuccess()` checks `Error == ""`.
  - `GetError()` returns raw error string.
- `GetCapabilityResponse`
  - Extends `Response`.
  - Capability flags: `RequiresMACAddress`, `RequiresRequestReplay`.
  - `ToCapability()` maps to internal `ipamapi.Capability`.
- `GetAddressSpacesResponse`
  - Returns `LocalDefaultAddressSpace` and `GlobalDefaultAddressSpace`.
- Pool lifecycle messages:
  - `RequestPoolRequest`: `AddressSpace`, `Pool`, `SubPool`, `Options`, `V6`.
  - `RequestPoolResponse`: `PoolID`, `Pool` (CIDR), `Data`.
  - `ReleasePoolRequest` / `ReleasePoolResponse`.
- Address lifecycle messages:
  - `RequestAddressRequest`: `PoolID`, optional `Address`, `Options`.
  - `RequestAddressResponse`: `Address` (CIDR), `Data`.
  - `ReleaseAddressRequest` / `ReleaseAddressResponse`.

**Dependencies**
- Imports only `github.com/moby/moby/v2/daemon/libnetwork/ipamapi` for `ipamapi.Capability` conversion.
- No direct transport/serialization code here; pure type definitions and small adapters.

**Integration role**
- Acts as a contract boundary between core libnetwork IPAM logic and external IPAM plugins.
- Embedding `Response` normalizes error signaling across all endpoint responses.
- `ToCapability()` bridges external plugin response shape to internal driver capability type.

**Risks / caveats**
- Error model is string-only (`Error`), so no structured error typing/codes.
- Success detection depends on exact empty-string convention; inconsistent plugin behavior could break handling.
- Several fields are loosely typed maps (`Options`, `Data`), which can cause schema drift between plugin and caller.
- CIDR expectations are documented in comments but not validated in this file.

**Study notes**
- This file is protocol-schema focused; behavior/validation likely lives in caller or transport layers.
- Good next read: remote IPAM client/server handlers to see how these structs are marshaled, validated, and retried (especially `RequiresRequestReplay`).

