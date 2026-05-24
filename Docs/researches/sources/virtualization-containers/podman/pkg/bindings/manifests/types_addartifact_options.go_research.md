# Research: sources/virtualization-containers/podman/pkg/bindings/manifests/types_addartifact_options.go

Source group: `group-034685-e10a01c0f568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [manifests.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/manifests.go)
- Purpose: high-level bindings client for manifest lifecycle (`Create`, `Exists`, `Inspect`, `Add`, `Remove`, `Delete`, `Push`, `Modify`, `Annotate`) against Podman API endpoints.
- Important symbols/configuration: `Modify` is the core mutator; `Add`/`AddArtifact`/`Remove`/`Annotate` are adapters that shape `ModifyOptions`. `SkipTLSVerify` is inverted into `tlsVerify` query param in multiple calls.
- Dependencies: `bindings.GetClient` + `conn.DoRequest`, auth header creation via `auth.MakeXRegistryAuthHeader`, report/error models in `entities/types` and `errorhandling`, JSON via stdlib + `jsoniter`.
- Integration role: this file is the transport boundary from caller-facing options structs to REST routes like `/manifests/%s`, `/json`, `/registry/%s`.
- Risks: `Annotate` will panic if called with `options == nil` (calls `options.WithOperation` directly); push stream decoder assumes continuous valid JSON objects; multipart artifact upload uses goroutine/pipe and can fail late after request dispatch.
- Study notes: inspect `Modify` first (it contains auth, params, TLS handling, multipart artifacts, response decode semantics), then map thin wrappers around it.

## [types.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types.go)
- Purpose: source-of-truth option schemas for manifest bindings; `go:generate` directives drive generated builders/param serializers.
- Important symbols/configuration: pointer fields encode “unset vs set”; `schema:"-"` excludes fields from query serialization; JSON tags shape request body keys (`index_annotations`, `artifact_*`).
- Dependencies: `io` for `ModifyOptions.Body`; generator at `../generator/generator.go`; runtime serializer logic in `bindings/internal/util`.
- Integration role: all public API methods consume these types, then generated helpers (`WithX`, `GetX`, `ToParams`) convert to request inputs.
- Risks: `Type **string` and `ArtifactType **string` are subtle tri-state representations; easy to misuse if caller expects plain `*string`.
- Study notes: treat `ModifyOptions` as the superset contract; other option structs are narrower convenience surfaces.

## [types_add_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_add_options.go)
- Purpose: generated fluent API + param conversion for `AddOptions`.
- Important symbols/configuration: `Changed`, `ToParams`, `WithX`/`GetX` for all add-related fields.
- Dependencies: `bindings/internal/util` reflection helpers.
- Integration role: used by callers to build `AddOptions`; then `Add` maps these into `ModifyOptions`.
- Risks: getters return zero values when unset, so callers must use `Changed` if unset/set-false distinction matters.
- Study notes: generated; edits should be made in `types.go` + regenerate, not hand-edited here.

## [types_addartifact_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_addartifact_options.go)
- Purpose: generated fluent API for artifact-specific add flow.
- Important symbols/configuration: `WithType(value *string)` stores `**string`; `WithFiles` provides artifact payload file list.
- Dependencies: same `util` generation/runtime path.
- Integration role: feeds `AddArtifact`, which remaps into `ModifyOptions` and triggers multipart behavior if files exist.
- Risks: pointer indirection for `Type` can confuse callers; incorrect assumptions about file path handling (server receives basenames after remap in `Modify`).
- Study notes: verify how nil vs non-nil `Type` is intended before changing artifact defaults.

## [types_create_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_create_options.go)
- Purpose: generated helpers for manifest creation options.
- Important symbols/configuration: `All`, `Amend`, and per-index `Annotation`.
- Dependencies: `util.ToParams` for query encoding.
- Integration role: consumed by `Create`, then additional `images` query params are appended manually in code.
- Risks: unset/set-false ambiguity via getters; annotations serialization correctness depends on shared util schema handling.
- Study notes: behavior is simple; most create complexity is server-side, not here.

## [types_exists_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_exists_options.go)
- Purpose: generated boilerplate for empty `ExistsOptions`.
- Important symbols/configuration: only `Changed` and `ToParams`.
- Dependencies: shared `util`.
- Integration role: keeps API signature consistent even when no options are currently needed.
- Risks: minimal; future fields must be added in `types.go` and regenerated.
- Study notes: low-priority file for deep review.

## [types_inspect_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_inspect_options.go)
- Purpose: generated helpers for inspect-time auth/TLS options.
- Important symbols/configuration: `Authfile`, `SkipTLSVerify`; runtime code later rewrites TLS key/value (`SkipTLSVerify` -> `tlsVerify` inverted).
- Dependencies: shared `util`.
- Integration role: used by both `Inspect` and `InspectListData`.
- Risks: confusion from inversion logic can cause accidental insecure/secure behavior if callers assume direct mapping.
- Study notes: follow end-to-end path in `manifests.go` to understand effective TLS behavior.

## [types_modify_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_modify_options.go)
- Purpose: generated fluent API for the largest option surface (`ModifyOptions`).
- Important symbols/configuration: `WithOperation` gate (`update`/`remove`/`annotate`), image/platform fields, artifact fields, and `WithBody(io.Reader)` for extra payload stream.
- Dependencies: `io`, `net/url`, shared `util`.
- Integration role: central request contract for `Modify`; also target format for adapters (`Add`, `AddArtifact`, `Remove`, `Annotate`).
- Risks: large mutable struct encourages partial/contradictory combinations; zero-value getters hide whether caller intentionally set false/empty.
- Study notes: learn `Operation` + `Images` + artifact fields as the core behavioral axes.

## [types_remove_options.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/pkg/bindings/manifests/types_remove_options.go)
- Purpose: generated boilerplate for empty remove options.
- Important symbols/configuration: only `Changed`/`ToParams`.
- Dependencies: shared `util`.
- Integration role: keeps remove API extensible without breaking signature.
- Risks: none currently beyond generator drift.
- Study notes: most remove logic lives in `Remove` wrapper and underlying `Modify` call.

