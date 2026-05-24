# Research: sources/virtualization-containers/moby/daemon/server/swarmbackend/swarm.go

Source group: `group-032660-f5f100ccf13e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/server/swarmbackend/swarm.go`

### Purpose
Defines Swarm backend option/flag structs used by daemon-side APIs to pass list filters and update behavior in a typed way. It is a thin contract layer, not business logic.

### Important symbols / configuration
- `ConfigListOptions`, `NodeListOptions`, `TaskListOptions`, `SecretListOptions`
  - Each carries `Filters filters.Args` for server-side query filtering.
- `ServiceListOptions`
  - `Filters filters.Args`
  - `Status bool`: request inclusion of running/desired task counts in service listings.
- `UpdateFlags`
  - `RotateWorkerToken`, `RotateManagerToken`, `RotateManagerUnlockKey`: cluster credential/key rotation toggles.
- `ServiceUpdateOptions`
  - `EncodedRegistryAuth string`: encoded `X-Registry-Auth` payload.
  - `RegistryAuthFrom swarm.RegistryAuthSource`: fallback auth source (`spec` / `previous-spec`).
  - `Rollback string`: server-side rollback mode (`previous` / `none` / empty => none).

### Dependencies
- `github.com/moby/moby/api/types/swarm`
  - Provides typed constants/enums such as `RegistryAuthSource`.
- `github.com/moby/moby/v2/daemon/internal/filters`
  - Supplies `filters.Args`, shared filtering representation across daemon APIs.

### Integration role
Acts as shared input DTOs between API/server handlers and Swarm backend operations. These structs normalize request options before deeper orchestration/state-management layers process them.

### Risks / edge cases
- `Rollback` is a raw `string` (not enum), so invalid values can slip through unless validated downstream.
- Auth behavior can be subtle: precedence between `EncodedRegistryAuth` and `RegistryAuthFrom` must be consistently enforced.
- Token/key rotation booleans are safety-critical; accidental true values can trigger disruptive credential rotation.
- `Status` on service list may add cost/latency due to extra task-state aggregation.

### Study notes
- This file is schema-focused; behavior lives elsewhere. Follow usages of these types to find validation and execution paths.
- Good next trace points:
  - where `ServiceUpdateOptions.Rollback` is parsed/enforced,
  - where `RegistryAuthFrom` fallback is resolved,
  - where `UpdateFlags` map to Swarm control-plane operations.

