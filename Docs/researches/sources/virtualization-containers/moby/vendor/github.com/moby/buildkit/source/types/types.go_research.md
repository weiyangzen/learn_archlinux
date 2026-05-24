# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/types/types.go

Source group: `group-033637-f65cd0fc688f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/source/types/types.go`

**Purpose**
Defines canonical source-type scheme string constants used by BuildKit source handling. This file is a shared vocabulary layer.

**Important symbols / configuration**
- `DockerImageScheme = "docker-image"`
- `DockerImageBlobScheme = "docker-image+blob"`
- `GitScheme = "git"`
- `LocalScheme = "local"`
- `HTTPScheme = "http"`
- `HTTPSScheme = "https"`
- `OCIScheme = "oci-layout"`
- `OCIBlobScheme = "oci-layout+blob"`

These constants likely map to resolver/handler selection for fetching build sources.

**Dependencies**
- No imports; pure constant declarations.
- Implicit dependency: other BuildKit/Moby packages that compare or switch on these exact scheme strings.

**Integration role**
Acts as a central contract for source scheme identifiers across parsing, dispatch, and validation paths. Using constants reduces string drift across call sites.

**Risks**
- String-value changes would be breaking for any persisted references or cross-package comparisons.
- Adding new schemes requires consistent downstream handler support; constants alone do not enforce implementation completeness.
- Similar names (`oci-layout` vs `oci-layout+blob`, `docker-image` vs `docker-image+blob`) can cause subtle routing bugs if mismatched.

**Study notes**
- Track usages of each constant to identify the full source resolution pipeline.
- Verify where `http`/`https` are allowed vs restricted (security/policy implications likely outside this file).
- Confirm blob variants’ semantics (`+blob`) in resolver code to understand digest/content-addressed behavior.

