# Research: sources/virtualization-containers/podman/pkg/bindings/images/types_history_options.go

Source group: `group-034682-c28126e39c66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/build.go`
- **Purpose:** Implements remote/local image build bindings, including option serialization, build-context packaging, request execution, and streamed result parsing.
- **Important symbols/config:**
  - `prepareParams(types.BuildOptions)`: massive mapping from client build options to HTTP query params.
  - `prepareContainerFiles`, `prepareSecrets`, `nTar`: normalize Dockerfile/Containerfile/secrets and produce gzipped tar streams.
  - `prepareRemoteRequestBody` vs `prepareLocalRequestBody`: remote upload (`/build`) vs server-side filesystem build (`/local/build`).
  - `isSupportedVersion(ctx,"5.6.0")`: gates multipart additional-context protocol.
  - `processBuildResponse`: parses JSON stream, extracts image ID via `iidRegex`.
- **Dependencies:** `bindings` HTTP client/service version; Buildah/image/podman types; auth header helpers; dockerignore parser; archive/fileutils/ioutils; semver; json streaming types.
- **Integration role:** Core client-side orchestration for `podman-remote` build workflows, bridging CLI/domain options to Podman API contracts.
- **Risks:**
  - Very large parameter surface; easy for drift vs server API fields.
  - Stream parsing assumes specific message shapes; unknown messages become hard errors.
  - `options.ToParams` alternatives aren’t used here; manual mapping increases maintenance cost.
  - Context tar logic + symlink/hardlink handling is subtle; regression risk around path normalization and excludes.
- **Study notes:** Focus on `build()` call graph (`prepareParams` → auth → context prep → request body prep → `executeBuildRequest` → `processBuildResponse`) and version-dependent additional-context behavior.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/build_test.go`
- **Purpose:** Unit tests for IID regex behavior and Windows-path conversion in additional build contexts.
- **Important symbols/config:** `TestBuildMatchIID`, `TestBuildNotMatchStatusMessage`, `TestConvertAdditionalBuildContexts`.
- **Dependencies:** `testify/assert`, Buildah `define.AdditionalBuildContext`.
- **Integration role:** Guards two fragile utility behaviors used by build streaming and cross-platform context handling.
- **Risks:** Limited coverage; no tests for multipart body creation, secrets flow, or full build-stream parsing.
- **Study notes:** Regex test clarifies intended semantics: match leading 12+ hex IDs, not arbitrary status lines.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/build_unix.go`
- **Purpose:** Unix implementation of hardlink detection for tar creation.
- **Important symbols/config:** `checkHardLink(fi)` extracts `(dev, ino)` from `syscall.Stat_t`; returns `st.Nlink > 1`.
- **Dependencies:** `syscall.Stat_t`, `os.FileInfo`.
- **Integration role:** Enables `nTar` to encode repeated hardlinked files as tar hardlinks instead of duplicate payloads.
- **Risks:** Assumes `fi.Sys()` is `*syscall.Stat_t`; platform-specific type coupling.
- **Study notes:** Read together with `build_windows.go` and `nTar`’s `seen map[devino]string`.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/build_windows.go`
- **Purpose:** Windows stub for hardlink detection.
- **Important symbols/config:** `checkHardLink` always returns `(devino{}, false)`.
- **Dependencies:** only `os.FileInfo`.
- **Integration role:** Keeps tar logic portable where Unix inode semantics aren’t used.
- **Risks:** No hardlink dedup on Windows; potential larger archives.
- **Study notes:** Behavior difference is intentional portability tradeoff.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/diff.go`
- **Purpose:** Binding for image layer diff endpoint.
- **Important symbols/config:** `Diff(ctx, nameOrID, options)` calls `GET /images/%s/changes`.
- **Dependencies:** `bindings` client, storage `archive.Change`.
- **Integration role:** Thin API wrapper returning parsed change records.
- **Risks:** `options` currently ignored (`_ = options`), so `DiffOptions` fields are not transmitted.
- **Study notes:** Check whether this is intentional API limitation or missing params plumbing.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/images.go`
- **Purpose:** Main CRUD/search/transfer image bindings (`Exists`, `List`, `GetImage`, `Tree`, `History`, `Load`, `Export`, `Prune`, `Tag`, `Untag`, `Import`, `Search`, `Scp`).
- **Important symbols/config:**
  - Uses `options.ToParams()` for most endpoints.
  - Registry auth via `auth.MakeXRegistryAuthHeader`.
  - Special TLS inversion logic in `Search` (`tlsVerify = !SkipTLSVerify`).
- **Dependencies:** `bindings`, auth helpers, domain/report types, image system context types.
- **Integration role:** Primary client-side adapter from typed options to REST endpoints and decoded reports.
- **Risks:**
  - Inconsistent option use (`History`/`Tag`/`Untag` ignore options bodies beyond nil-check).
  - Manual special-case TLS and auth handling repeated across files.
- **Study notes:** Good map of endpoint patterns and response handling conventions used across bindings packages.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/pull.go`
- **Purpose:** Streaming image pull binding with progress/error aggregation.
- **Important symbols/config:** `Pull(...)` posts `/images/pull`, decodes `types.ImagePullReport` stream, writes progress to `ProgressWriter`/stderr unless quiet.
- **Dependencies:** auth header helper, `bindings` client, `errorhandling.JoinErrors`.
- **Integration role:** Handles long-running pull streams and returns final image list plus combined errors.
- **Risks:**
  - Stream protocol assumptions; unexpected objects fail operation.
  - Mixed success/error events can produce partial image list with joined errors.
- **Study notes:** Decoder loop includes explicit protection against repeated decode failure loops (issue reference in comment).

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/push.go`
- **Purpose:** Streaming image push binding with digest capture.
- **Important symbols/config:** `Push(...)` posts `/images/{source}/push`; updates `options.ManifestDigest` when stream reports digest.
- **Dependencies:** auth helpers, `bindings`, `types.ImagePushStream`.
- **Integration role:** Client-side push orchestration with progress display and final digest side-channel.
- **Risks:**
  - Mutates caller-provided options (`ManifestDigest`), which is convenient but side-effectful.
  - Unexpected stream message shape causes hard failure.
- **Study notes:** Mirrors pull pattern but assumes at most one terminal error.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/rm.go`
- **Purpose:** Removes images and converts backend error strings into `[]error`.
- **Important symbols/config:** `Remove(ctx, images, options)` calls `DELETE /images/remove`.
- **Dependencies:** `bindings`, handler report type, `errorhandling.StringsToErrors`.
- **Integration role:** Batch remove wrapper returning both structured report and per-image errors.
- **Risks:** On `options.ToParams()` error it returns `(nil, nil)` instead of propagating error; likely bug/footgun.
- **Study notes:** Compare with other bindings that return errors on param serialization failure.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types.go`
- **Purpose:** Declares option structs for image endpoints; many tagged for code generation.
- **Important symbols/config:**
  - `//go:generate ... generator.go` drives fluent helpers/param conversion files.
  - `schema:"-"` tags exclude sensitive/non-query fields (e.g., password, writers, skipTLS toggles) from generic param serialization.
  - `type BuildOptions = types.BuildOptions` aliases domain build options.
- **Dependencies:** domain `types`, `io.Writer`.
- **Integration role:** Contract layer between higher-level callers and binding HTTP serialization.
- **Risks:** Generated/manual split can drift; fields with `schema:"-"` require manual handling in API functions.
- **Study notes:** Central reference for which options are auto-serialized vs explicitly handled.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_diff_options.go`
- **Purpose:** Generated helpers for `DiffOptions`.
- **Important symbols/config:** `Changed`, `ToParams`, `WithParent`, `WithDiffType`, getters.
- **Dependencies:** `bindings/internal/util` reflection-based helpers.
- **Integration role:** Builder-style API + param serialization for diff calls.
- **Risks:** Currently underused since `diff.go` ignores params.
- **Study notes:** Demonstrates generated pattern shared across option files.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_exists_options.go`
- **Purpose:** Generated `ExistsOptions` helpers.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** API consistency even for empty option structs.
- **Risks:** Minimal; mostly boilerplate.
- **Study notes:** Existence of empty options keeps function signatures uniform.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_export_options.go`
- **Purpose:** Generated fluent/getter/param helpers for `ExportOptions`.
- **Important symbols/config:** `WithCompress`, `WithFormat`, `WithOciAcceptUncompressedLayers`.
- **Dependencies:** internal `util`.
- **Integration role:** Converts export options to query params for `/images/export`.
- **Risks:** None beyond generic reflection serialization assumptions.
- **Study notes:** Useful for discovering supported export flags without reading endpoint code.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_get_options.go`
- **Purpose:** Generated helpers for image inspect options.
- **Important symbols/config:** `WithSize`/`GetSize`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Enables optional size computation flag in inspect request.
- **Risks:** Low.
- **Study notes:** Simple exemplar of pointer-backed optional bool.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_history_options.go`
- **Purpose:** Generated helpers for empty `HistoryOptions`.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Signature consistency with other operations.
- **Risks:** In `images.go`, history options are ignored anyway.
- **Study notes:** Candidate cleanup point if options remain unused.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_import_options.go`
- **Purpose:** Generated builder/getter/serialization helpers for `ImportOptions`.
- **Important symbols/config:** setters/getters for `Changes`, `Message`, `Reference`, `URL`, platform fields.
- **Dependencies:** internal `util`.
- **Integration role:** Query parameter generation for `/images/import`.
- **Risks:** Caller must still respect `Import` runtime constraint: URL and reader cannot both be set.
- **Study notes:** API-level validation is in `Import`, not in generated option helpers.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_list_options.go`
- **Purpose:** Generated helpers for listing filters.
- **Important symbols/config:** `WithAll`, `WithFilters`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Serializes list toggles/filter map for `/images/json`.
- **Risks:** Filter-key correctness depends on backend expectations; no compile-time enforcement.
- **Study notes:** Map-based filters are flexible but weakly typed.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_load_options.go`
- **Purpose:** Generated helpers for load options.
- **Important symbols/config:** `WithReference`, `GetReference`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Supports optional target reference when loading image archives.
- **Risks:** `Load()` path currently takes only reader and no options; helper mainly useful for other call paths.
- **Study notes:** Compare `Load` vs `LoadLocal` behavior in `images.go`.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_prune_options.go`
- **Purpose:** Generated helpers for prune settings and filters.
- **Important symbols/config:** `WithAll`, `WithExternal`, `WithBuildCache`, `WithFilters`.
- **Dependencies:** internal `util`.
- **Integration role:** Param serialization for `/images/prune`.
- **Risks:** Filter semantics backend-defined; no client validation.
- **Study notes:** `BuildCache` support indicates prune endpoint handles build cache scope too.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_pull_options.go`
- **Purpose:** Generated helpers for pull configuration.
- **Important symbols/config:** includes auth/platform/policy/retry plus `ProgressWriter`, `SkipTLSVerify` (excluded from generic schema).
- **Dependencies:** `io`, internal `util`.
- **Integration role:** Most fields auto-serialized; excluded fields are handled manually in `pull.go`.
- **Risks:** Manual + generated split can cause omissions when adding new special fields.
- **Study notes:** Check `schema:"-"` fields whenever debugging “option not applied” issues.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_push_options.go`
- **Purpose:** Generated helpers for push configuration and result digest field.
- **Important symbols/config:** compression knobs, auth/TLS, progress writer, retry, `ManifestDigest`.
- **Dependencies:** `io`, internal `util`.
- **Integration role:** Input serialization plus mutable output carrier (`ManifestDigest`) used by `push.go`.
- **Risks:** `ManifestDigest` behaves as output field but is in options struct; may surprise users.
- **Study notes:** Quiet/progress interplay depends on endpoint stream behavior and manual handling in `push.go`.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_remove_options.go`
- **Purpose:** Generated helpers for remove flags.
- **Important symbols/config:** `WithAll`, `WithForce`, `WithIgnore`, `WithLookupManifest`, `WithNoPrune`.
- **Dependencies:** internal `util`.
- **Integration role:** Serializes delete behavior modifiers for `/images/remove`.
- **Risks:** Underlying `Remove` function has error-path inconsistency unrelated to this generated file.
- **Study notes:** Option coverage is broader than simple `force`/`all`, including manifest-aware semantics.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_scp_options.go`
- **Purpose:** Manual serializer wrapper for `ScpOptions`.
- **Important symbols/config:** only `ToParams()`, no generated fluent methods.
- **Dependencies:** internal `util`.
- **Integration role:** Supports `/images/scp/{source}` param encoding.
- **Risks:** No `Changed`/builder helpers; API ergonomics differ from generated options.
- **Study notes:** This is an outlier in option tooling style.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_search_options.go`
- **Purpose:** Generated helpers for registry search options.
- **Important symbols/config:** auth, filters, limit, tag listing, TLS skip fields.
- **Dependencies:** internal `util`.
- **Integration role:** Base param serialization for `/images/search`; TLS/auth finalized manually in `images.go`.
- **Risks:** Same manual/special-field drift risk as pull/push.
- **Study notes:** `ListTags` can materially alter endpoint response volume/shape.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_tag_options.go`
- **Purpose:** Generated boilerplate for empty `TagOptions`.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Maintains common option signature for `Tag`.
- **Risks:** `Tag` currently ignores options anyway.
- **Study notes:** Placeholder for forward-compatible option growth.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_tree_options.go`
- **Purpose:** Generated helpers for image tree query options.
- **Important symbols/config:** `WithWhatRequires`, getter, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Encodes optional reverse-dependency view behavior for `/images/{id}/tree`.
- **Risks:** Low; bool option only.
- **Study notes:** Handy toggle when analyzing image dependency impact.

## FILE: `sources/virtualization-containers/podman/pkg/bindings/images/types_untag_options.go`
- **Purpose:** Generated boilerplate for empty `UntagOptions`.
- **Important symbols/config:** `Changed`, `ToParams`.
- **Dependencies:** internal `util`.
- **Integration role:** Uniform API pattern for untag operation.
- **Risks:** `Untag` currently does not consume options beyond nil handling.
- **Study notes:** Another placeholder type for future endpoint params.

