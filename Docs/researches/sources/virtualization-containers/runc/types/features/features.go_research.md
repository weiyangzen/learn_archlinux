# Research: sources/virtualization-containers/runc/types/features/features.go

Source group: `group-037067-88936f745f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/types/features/features.go`

**Purpose**
- Defines canonical annotation key constants used by runc for OCI runtime feature reporting (specifically for `specs-go/features` annotations map).
- Acts as a shared, typed source of truth to avoid hardcoded annotation strings across the codebase.

**Important symbols / configuration**
- `AnnotationRuncVersion = "org.opencontainers.runc.version"`
  - Intended for runc version compatibility signaling; comments discourage consumers from parsing the value format.
- `AnnotationRuncCommit = "org.opencontainers.runc.commit"`
  - Encodes runc git-describe style build identity; explicitly not recommended for third-party runtimes.
- `AnnotationRuncCheckpointEnabled = "org.opencontainers.runc.checkpoint.enabled"`
  - Runc-specific CRIU checkpoint capability flag, documented as always `"true"` in current runc.
- `AnnotationLibseccompVersion = "io.github.seccomp.libseccomp.version"`
  - Reports libseccomp version when available; absence does not necessarily imply seccomp unsupported.

**Dependencies**
- No runtime imports in this file.
- Documentation references OCI `runtime-spec/specs-go/features` semantics; this package is a constants layer for that integration point.

**Integration role**
- Upstream/adjacent code that emits OCI features annotations should import this package and use these constants as keys.
- Supports interoperability by preserving stable annotation namespaces (`org.opencontainers.runc.*`, `io.github.seccomp.*`).

**Risks / caveats**
- Consumers may incorrectly parse version/commit values despite explicit discouragement, creating brittle integrations.
- `AnnotationRuncCheckpointEnabled` being “always true” in comments can drift from behavior if implementation changes without comment updates.
- Third-party runtime reuse of runc-branded annotations may blur provenance unless clearly documented.

**Study notes**
- Treat these as contract keys, not feature logic.
- Investigate where these constants are populated into the features object to confirm actual value sources and when keys are omitted.
- Cross-check with OCI features schema to distinguish standardized vs runtime-specific annotations.

