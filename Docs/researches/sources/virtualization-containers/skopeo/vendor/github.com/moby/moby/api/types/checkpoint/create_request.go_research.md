# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/checkpoint/create_request.go

Source group: `group-037342-6deb73b97199`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/checkpoint/create_request.go`

**Purpose**
Defines the API payload type used to request creation of a container checkpoint in Moby/Docker API flows.

**Important symbols / configuration**
- `type CreateRequest struct`
  - `CheckpointID string`: logical name/identifier for the checkpoint.
  - `CheckpointDir string`: optional/custom directory path where checkpoint data should be stored.
  - `Exit bool`: whether the container should be stopped after checkpoint creation.

**Dependencies**
- No imports; pure data model.
- Depends implicitly on JSON encoding conventions used elsewhere in the API stack (field names map by exported Go field names unless tags are added in other versions).

**Integration role**
- Acts as a contract object between API client and daemon endpoint handling checkpoint creation.
- Likely passed through HTTP API layers, then consumed by runtime/checkpoint backend logic (e.g., CRIU-related implementation paths).

**Risks**
- No struct tags means wire compatibility relies on default Go JSON field naming; any rename is breaking.
- `CheckpointDir` can introduce path-handling/security concerns if not validated server-side.
- `Exit` behavior can surprise callers if default false/zero-value assumptions are not explicit in clients.

**Study notes**
- Confirm corresponding daemon endpoint validation and defaults for empty `CheckpointID`/`CheckpointDir`.
- Check whether API versioning introduces tags or additional fields in upstream Moby versions.


### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/checkpoint/list.go`

**Purpose**
Defines the minimal summary type returned when listing checkpoints.

**Important symbols / configuration**
- `type Summary struct`
  - `Name string`: checkpoint name exposed to API consumers.

**Dependencies**
- No imports; standalone response DTO.

**Integration role**
- Used as list-item model in checkpoint listing endpoints (likely arrays/slices of `Summary` in higher-level responses).
- Provides a stable lightweight view for UI/CLI/client listing operations.

**Risks**
- Very sparse schema: only `Name`; consumers needing metadata (timestamp, size, path) must query elsewhere or cannot get it.
- Field rename would be API-breaking due to default serialization behavior.

**Study notes**
- Locate the parent list response type to see pagination/shape expectations.
- Compare with newer Moby API types for potential schema drift (extra fields may exist upstream).

