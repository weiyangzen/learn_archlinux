# Research: sources/virtualization-containers/podman/pkg/bindings/artifacts/types_inspect_options.go

Source group: `group-034678-e1cdcceffeaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/add.go`
- **Purpose:** Client bindings for adding artifact blobs, either streamed (`Add`) or by local daemon-side path (`AddLocal`).
- **Important symbols/config:** `prepareParams()` sets required query keys `name` and `fileName`; `AddLocal` also sets `path`; shared transport in `helperAdd()`.
- **Dependencies:** `bindings.GetClient`, `conn.DoRequest`, `response.Process`; report types from `pkg/domain/entities` and `pkg/domain/entities/types`.
- **Integration role:** Maps high-level artifact add operations to API endpoints `POST /artifacts/add` and `POST /artifacts/local/add`.
- **Risks/study notes:** No local validation of `artifactName/blobName/path`; behavior and constraints are delegated to server/API validation.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/extract.go`
- **Purpose:** Downloads extracted artifact blobs as tar stream and writes them to filesystem target.
- **Important symbols/config:** `Extract()` auto-sets `ExcludeTitle=true` when target is not a directory; enforces single-blob extraction for file targets; `extractFile()` handles write and close error propagation.
- **Dependencies:** `archive/tar`, filesystem APIs (`os`, `filepath`, `fs`), bindings client request to `GET /artifacts/%s/extract`.
- **Integration role:** Bridge between artifact API extraction semantics and safe local file materialization.
- **Risks/study notes:** Only regular tar entries are handled; non-regular entries silently skipped. Filename sanitization forbids path separators but does not normalize other edge cases. Uses `for i := range len(filename)` (requires modern Go integer-range support).

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/inspect.go`
- **Purpose:** Fetches artifact metadata/inspection report by name or ID.
- **Important symbols/config:** `Inspect(ctx, nameOrID, _ *InspectOptions)` ignores options parameter.
- **Dependencies:** `bindings.GetClient`, `DoRequest` to `GET /artifacts/%s/json`, report type `types.ArtifactInspectReport`.
- **Integration role:** Read-only metadata path used by CLI/SDK-level inspect flows.
- **Risks/study notes:** Ignored options suggest API currently has no inspect query knobs; future option expansion would require plumbing changes.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/list.go`
- **Purpose:** Lists locally stored artifacts.
- **Important symbols/config:** `List(ctx, _ *ListOptions)` currently ignores options.
- **Dependencies:** `bindings` client and `entities.ArtifactListReport`; endpoint `GET /artifacts/json`.
- **Integration role:** Primary artifact inventory call for UI/CLI listing workflows.
- **Risks/study notes:** No client-side filtering/pagination parameters in this binding layer.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/pull.go`
- **Purpose:** Pulls artifacts from registry into local storage.
- **Important symbols/config:** `PullOptions` converted to params; explicit `params.Set("name", name)`; registry auth sent via `X-Registry-Auth`.
- **Dependencies:** `auth.MakeXRegistryAuthHeader`, `imageTypes.SystemContext` (auth file path), bindings request `POST /artifacts/pull`.
- **Integration role:** Connects registry auth + pull options to Podman artifact pull API.
- **Risks/study notes:** `ProgressWriter` exists in options model but is excluded from query (`schema:"-"`) and unused in this function.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/push.go`
- **Purpose:** Pushes local artifact to remote registry.
- **Important symbols/config:** `PushOptions` -> params; auth header generated from authfile/username/password.
- **Dependencies:** Same auth stack as pull; endpoint `POST /artifacts/%s/push`.
- **Integration role:** Outbound publication path for artifacts with retry/TLS/auth options.
- **Risks/study notes:** Client does not preflight name/options; relies on server-side validation and error reporting.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/remove.go`
- **Purpose:** Removes artifacts from local storage.
- **Important symbols/config:** Uses `RemoveOptions.ToParams()` and calls `DELETE /artifacts/remove`.
- **Dependencies:** bindings client and `entities.ArtifactRemoveReport`.
- **Integration role:** Deletion endpoint wrapper for single/multiple/all artifact removal semantics.
- **Risks/study notes:** No explicit `nil` guard for `options`; safety depends on generated `ToParams` + util behavior with nil receiver.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types.go`
- **Purpose:** Defines option structs for artifact binding operations and generation directives.
- **Important symbols/config:** `go:generate` hooks for all option types; several auth fields marked `schema:"-"` to keep them out of URL params; `ExtractOptions` documents `Title`/`Digest` conflict and `ExcludeTitle`.
- **Dependencies:** `io` for `PullOptions.ProgressWriter`; generated code depends on internal bindings util.
- **Integration role:** Canonical typed config surface consumed by all operation wrappers.
- **Risks/study notes:** Comments contain some image-centric wording (“pulling images”, “removing images”) in artifact package, indicating reuse/legacy terminology.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_add_options.go`
- **Purpose:** Generated fluent setters/getters and param conversion for `AddOptions`.
- **Important symbols/config:** `With*`, `Get*`, `Changed`, `ToParams`; supports annotations, MIME types, append/replace flags.
- **Dependencies:** `bindings/internal/util` for reflection-based change/params handling.
- **Integration role:** Standardized option mutation API used by callers before `Add`/`AddLocal`.
- **Risks/study notes:** Reflection-based param encoding means field tags/struct layout are contract-critical.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_extract_options.go`
- **Purpose:** Generated option helpers for extraction filters and behavior.
- **Important symbols/config:** `WithTitle`, `WithDigest`, `WithExcludeTitle`; `ToParams` serialization.
- **Dependencies:** `util.Changed` and `util.ToParams`.
- **Integration role:** Encodes extract selection controls into query params for `Extract`.
- **Risks/study notes:** Conflict of `Title` vs `Digest` is only documented, not enforced here; enforcement likely server-side.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_inspect_options.go`
- **Purpose:** Generated minimal helpers for empty `InspectOptions`.
- **Important symbols/config:** Only `Changed`/`ToParams`.
- **Dependencies:** `bindings/internal/util`.
- **Integration role:** Maintains API consistency even when inspect has no active options.
- **Risks/study notes:** Placeholder pattern suggests future option expansion path without API break in callers.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_list_options.go`
- **Purpose:** Generated helpers for empty `ListOptions`.
- **Important symbols/config:** `Changed`/`ToParams` only.
- **Dependencies:** `bindings/internal/util`.
- **Integration role:** Uniform option API shape across bindings package.
- **Risks/study notes:** Current list binding ignores options entirely, so this is mostly scaffolding.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_pull_options.go`
- **Purpose:** Generated fluent interface for `PullOptions`.
- **Important symbols/config:** Setter/getter coverage for auth, retry, TLS, quiet, and `ProgressWriter`; `ToParams` for serializable fields.
- **Dependencies:** `io` plus `util`.
- **Integration role:** Main caller-facing configuration surface for pull behavior.
- **Risks/study notes:** `ProgressWriter` is configurable here but excluded from URL schema and unused by `Pull`, which may surprise consumers expecting streaming progress hookup.

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_push_options.go`
- **Purpose:** Generated fluent interface for `PushOptions`.
- **Important symbols/config:** Auth, retry, TLS, quiet setters/getters and query serialization.
- **Dependencies:** `bindings/internal/util`.
- **Integration role:** Standard configuration object feeding `Push`.
- **Risks/study notes:** Same pattern as pull: auth is header-based, not query-based, so `schema:"-"` fields must be consumed manually (as `push.go` does).

### `sources/virtualization-containers/podman/pkg/bindings/artifacts/types_remove_options.go`
- **Purpose:** Generated helpers for remove operation options.
- **Important symbols/config:** `All`, `Artifacts []string`, and `Ignore` setters/getters plus `ToParams`.
- **Dependencies:** `bindings/internal/util`.
- **Integration role:** Encodes removal mode (bulk vs named set) into API query params.
- **Risks/study notes:** Behavior when both `All` and `Artifacts` are set is not defined here; caller/server contract should be checked elsewhere.

