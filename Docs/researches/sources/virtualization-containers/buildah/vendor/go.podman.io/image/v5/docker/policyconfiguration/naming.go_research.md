# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go

Source group: `group-027947-5763e6519498`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go`

**Purpose**
- Provides Docker-reference-to-policy-key translation helpers used by policy lookup backends.
- Encodes both:
  - A precise identity key (`DockerReferenceIdentity`)
  - A fallback namespace search chain (`DockerReferenceNamespaces`)

**Important symbols / behavior**
- `DockerReferenceIdentity(ref reference.Named) (string, error)`
  - Starts from `ref.Name()` (normalized `domain/path`).
  - Requires non-name-only references (caller contract).
  - Accepts either:
    - tagged (`name:tag`) via `reference.NamedTagged`
    - digested (`name@sha256:...`) via `reference.Canonical`
  - Explicitly errors if both tag+digest are present, or neither is present.
  - Includes defensive default-branch error for exhaustiveness.
- `DockerReferenceNamespaces(ref reference.Named) []string`
  - Builds descending namespace candidates by repeatedly trimming trailing path components:
    - e.g. `docker.io/library/busybox` → `docker.io/library/busybox`, `docker.io/library`, `docker.io`
  - Then strips port from final host segment for wildcard generation.
  - Appends wildcard domain candidates:
    - e.g. `docker.io` → `*.io`
    - with port host, wildcard is based on host without port.

**Dependencies**
- Standard library: `errors`, `fmt`, `strings`
- External: `go.podman.io/image/v5/docker/reference` for typed Docker reference interfaces and display formatting (`FamiliarString`).

**Integration role**
- Backend utility for `ImageReference.PolicyConfigurationIdentity` logic (as noted in comments).
- Ensures policy matching can do exact reference matching first, then hierarchical namespace/domain fallback.

**Risks / edge cases**
- Contract-sensitive: if caller passes `reference.IsNameOnly()==true`, identity function returns inconsistency error.
- Tagged+digested references are treated as invalid for identity here, even though such references can exist.
- Wildcard generation only proceeds on dotted domains; single-label hosts won’t produce `*.` entries.
- Port handling impacts compatibility semantics; comments indicate behavior is compatibility-driven, not purely canonical.

**Study notes**
- The fallback order is significant for policy precedence: most specific repo → parent namespaces → host → wildcard domains.
- `ref.Name()` normalization is central; short names are expected to be expanded before this stage.

