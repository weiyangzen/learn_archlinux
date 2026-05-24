# Research: sources/virtualization-containers/moby/integration/internal/build/build.go

Source group: `group-032720-f489053bcb52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/internal/build/build.go`

### Purpose
Test helper utilities for Moby integration tests that run image builds, extract the resulting image ID from streamed build output, and register cleanup to remove the image after test completion.

### Important Symbols / Behavior
- `Do(...) string`
  - Calls `apiClient.ImageBuild(...)` with a tar stream from `fakecontext.Fake`.
  - Parses build output via `GetImageIDFromBody`.
  - Registers `t.Cleanup` to force-remove the built image (`ImageRemoveOptions{Force: true}`).
- `GetImageIDFromBody(t, body) string`
  - Streams JSON messages (`jsonstream.Message`) from build response.
  - Delegates BuildKit-specific aux handling to `processBuildkitAux`.
  - Logs human-readable output via `jsonmessage.Display`.
  - Tries to decode `jm.Aux` into `build.Result` and capture `Result.ID`.
  - Fails test if no image ID is found.
- `processBuildkitAux(t, jm, id) bool`
  - Handles `jm.ID == "moby.buildkit.trace"`:
    - Decodes aux payload as JSON-encoded bytes, then protobuf `controlapi.StatusResponse`.
    - Logs vertexes/statuses/logs/warnings for diagnostics.
  - Handles `jm.ID == "moby.image.id"`:
    - Decodes `build.Result` and sets image ID directly.

### Dependencies
- Moby client/types:
  - `client.APIClient`, `ImageBuild`, `ImageRemove`
  - `api/types/build.Result`, `api/types/jsonstream.Message`
  - `client/pkg/jsonmessage.Display`
- Test/context:
  - `testing`, `gotest.tools/v3/assert`
  - `internal/testutil/fakecontext`
- BuildKit trace decode:
  - `controlapi.StatusResponse` (BuildKit control API)
  - `containerd/protobuf/proto.Unmarshal`

### Integration Role
This file is a shared integration-test utility layer bridging:
1. fake build contexts (`fakecontext`)  
2. Docker/Moby build streaming API responses  
3. BuildKit aux/trace metadata parsing  
It standardizes “build image + get ID + cleanup” across tests.

### Risks / Edge Cases
- Assumes `jm.Aux` is present for certain IDs; malformed/missing aux yields logs but may still fail later on missing ID.
- `jm.Error` handling is minimal (`assert jm.Error == ""` when non-nil), which may not preserve richer error context.
- Build output format coupling: relies on specific message IDs (`moby.buildkit.trace`, `moby.image.id`) and `build.Result` schema.
- Uses force removal in cleanup; can hide lifecycle issues in tests that rely on explicit cleanup behavior.
- On decode issues in trace path, errors are logged (not fatal), potentially masking BuildKit telemetry parse regressions.

### Study Notes
- Key learning path: follow `client.ImageBuild` response schema and `jsonstream.Message` structure to understand how image IDs surface in classic vs BuildKit flows.
- `processBuildkitAux` demonstrates dual decoding pattern: JSON wrapper -> raw bytes -> protobuf status object.
- Useful reference for writing robust stream parsers in tests: consume full body, parse incrementally, keep diagnostic logs, assert final invariant (`id != ""`).

