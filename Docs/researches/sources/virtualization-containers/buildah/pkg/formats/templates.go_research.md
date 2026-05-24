# Research: sources/virtualization-containers/buildah/pkg/formats/templates.go

Source group: `group-027293-8c0110f354ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/pkg/formats/doc.go`
- **Purpose**: Declares this package as a **compatibility shim** around `github.com/containers/common/pkg/formats`, not a primary implementation surface.
- **Important symbols/config**: Only package-level doc comment + `package formats`; no executable logic.
- **Dependencies**: Conceptual dependency on upstream common formats package.
- **Integration role**: Signals to maintainers and callers that this namespace exists to preserve API compatibility (legacy import path continuity).
- **Risks**:
  - Documentation drift: comment references `github.com/containers/common/...`, while code imports `go.podman.io/common/...` elsewhere.
  - Encourages accidental continued use of shim rather than direct upstream package.
- **Study notes**: Treat as migration guidance metadata; useful for identifying deprecation/move intent during refactors.

### `sources/virtualization-containers/buildah/pkg/formats/formats.go`
- **Purpose**: Re-exports constants/types from `go.podman.io/common/pkg/formats` so existing Buildah-side imports keep working.
- **Important symbols/config**:
  - Constants: `JSONString`, `IDString` (aliased from upstream).
  - Type aliases: `Writer`, `JSONStructArray`, `StdoutTemplateArray`, `JSONStruct`, `StdoutTemplate`, `YAMLStruct`.
  - Uses Go type aliasing (`type X = upstream.X`), so identities are exactly upstream types.
- **Dependencies**: Hard dependency on `go.podman.io/common/pkg/formats`.
- **Integration role**: Thin ABI/API bridge minimizing local code while keeping compatibility for template/structured-output code paths in consumers.
- **Risks**:
  - Upstream API changes/removals immediately impact this wrapper.
  - Dual import paths across codebase can create maintenance confusion.
  - Alias-only layer can obscure where behavior actually lives during debugging.
- **Study notes**: Refactor targets should import upstream package directly when feasible; this file is primarily a transition anchor.

### `sources/virtualization-containers/buildah/pkg/formats/templates.go`
- **Purpose**: Wrapper functions for template parsing that forward to upstream `formats` helpers.
- **Important symbols/config**:
  - `Parse(format string) (*template.Template, error)`
  - `NewParse(tag, format string) (*template.Template, error)`
  - Both delegate directly to upstream implementations.
- **Dependencies**:
  - Standard library: `text/template`
  - Upstream: `go.podman.io/common/pkg/formats`
- **Integration role**: Preserves historical call sites while centralizing actual parsing/function-map behavior in upstream package.
- **Risks**:
  - Template behavior/security/function-map changes are fully inherited from upstream.
  - Limited local control for bug fixes unless upstream is patched.
- **Study notes**: When tracing template behavior, skip local package quickly and inspect upstream `pkg/formats` implementation.

