# Research: sources/virtualization-containers/podman/pkg/api/handlers/decoder.go

Source group: `group-034663-b2e7a8947b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/api/handlers/decoder.go`

**Purpose**
Creates Gorilla Schema decoders for API query/form decoding, with Podman-specific converters and a Docker-compat variant.

**Important symbols / configuration**
- `NewAPIDecoder()`: base decoder config.
  - `IgnoreUnknownKeys(true)`: silently ignores unknown request keys.
  - Registers converters for:
    - `map[string][]string` via `convertURLValuesString`
    - `time.Time` via `convertTimeString`
    - `define.ContainerStatus` via `convertContainerStatusString`
    - `map[string]string` via `convertStringMap`
    - `syscall.Signal` via `convertSignal`
    - `types.OptionalBool` via `convertOptionalBool`
- `NewCompatAPIDecoder()`: overrides boolean parsing to mimic Docker behavior.
  - Truthy if not empty and not one of `0/no/false/none`.
  - Optional bool: empty => `Undefined`, non-falsy => `True`, otherwise `False`.

**Dependencies**
- External: `github.com/gorilla/schema`, `github.com/sirupsen/logrus`.
- Podman/image libs: `go.podman.io/podman/v6/libpod/define`, `go.podman.io/podman/v6/pkg/util`, `go.podman.io/image/v5/types`.
- Stdlib: `encoding/json`, `reflect`, `strconv`, `strings`, `syscall`, `time`.

**Integration role**
Centralizes request-decoding semantics for handlers package; compat decoder supports Docker API expectations while base decoder follows stricter Go parsing defaults.

**Risks / edge cases**
- Unknown keys are ignored, which can hide client mistakes.
- `convertContainerStatusString` returns `reflect.ValueOf(nil)` on parse failure; this is intentional for decoder error signaling but can be subtle.
- JSON map converters log and return empty maps on unmarshal failure (soft-fail behavior).
- `convertTimeString` tries many formats; failure returns zero `time.Time` (caller must detect `IsZero()`).
- `convertOptionalBool` uses `strconv.ParseBool` but ignores parse error; invalid strings become `False`.
- `convertSignal` logs parse error but still returns value from `ParseSignal` (likely default/zero on failure).

**Study notes**
- Compare base vs compat bool semantics when debugging API behavior mismatches.
- Track where handlers validate zero-time / nil-status outcomes after decode.
- Build tag `//go:build !remote` means this file is excluded from remote build variant.

---

### `sources/virtualization-containers/podman/pkg/api/handlers/types.go`

**Purpose**
Defines API-facing wrapper/compat types for handlers, mostly by embedding Docker/Moby and Podman entity structs, with selective field overrides and legacy compatibility models.

**Important symbols / configuration**
- Wrapper/extension types:
  - `ImageInspect`, `ContainerConfig`, `Info`, `Container`, `CreateContainerConfig`, `UpdateEntities`.
- Report payload types:
  - `LibpodImagesPullReport`, `LibpodImagesRemoveReport`, `LibpodImagesResolveReport`,
  - `ContainersPruneReportLibpod`, `LibpodContainersRmReport`, prune reports for volumes/images/buildcache/network.
- Legacy compatibility (`Deprecated` comments, API `< v1.52`):
  - `LegacyDiskUsage`, `LegacyJSONMessage`, `LegacyAddress`, `LegacyNetworkSettings`, `LegacyImageInspect`, `LegacyImageSummary`.
- Exec/wait/top helper payloads:
  - `ExecCreateConfig`, `ExecStartConfig`, `ExecRemoveConfig`, `ContainerWaitOKBody`, `ContainerTopOKBody`, `PodTopOKBody`.
- Swagger-oriented shaping:
  - comments and struct composition used to expose/hide fields without modifying embedded upstream types.

**Dependencies**
- Heavy use of Moby API types (`build`, `container`, `image`, `network`, `registry`, `swarm`, `system`, `volume`, `jsonstream`).
- OCI specs: `opencontainers/image-spec`, `opencontainers/runtime-spec`.
- Podman: `define`, `entities`.

**Integration role**
Acts as the type boundary between Podman internals and HTTP API contracts, preserving Docker-compatible wire formats while adding Podman-specific fields and legacy response shapes.

**Risks / edge cases**
- Embedded struct field shadowing can cause subtle JSON/schema differences if upstream fields change.
- Long-lived deprecated models increase maintenance burden and risk inconsistent behavior across API versions.
- Mixed pointer/value fields (e.g., configs) can alter omission/null behavior in JSON responses.
- Compatibility structs tied to upstream Moby types may break if upstream tags/field semantics evolve.

**Study notes**
- Map each type to endpoint usage before refactoring; many exist purely for compatibility contracts.
- Pay attention to deprecation boundaries (`< v1.52`) when validating client behavior.
- Verify JSON tags like `json:"Id"`/`json:"Err,omitempty"` and custom fields against expected Docker-compatible payloads.

