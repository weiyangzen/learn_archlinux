# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go

Source group: `group-037478-a78f00735df7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go`

### Purpose
Utility helpers to derive Docker image policy lookup keys from parsed references:
- `DockerReferenceIdentity`: canonical identity string for exact policy matching.
- `DockerReferenceNamespaces`: fallback namespace search chain for hierarchical/wildcard policy resolution.

### Important symbols / behavior
- `DockerReferenceIdentity(ref reference.Named) (string, error)`
  - Starts from `ref.Name()` (fully expanded name).
  - Detects interfaces:
    - `reference.NamedTagged` (tag form)
    - `reference.Canonical` (digest form)
  - Valid states:
    - tagged-only => `name:tag`
    - digested-only => `name@digest`
  - Explicitly errors on:
    - both tag and digest present
    - neither tag nor digest present
    - impossible default branch (defensive consistency check)
- `DockerReferenceNamespaces(ref reference.Named) []string`
  - Builds descending path matches by repeatedly trimming at last `/`:
    - e.g. `docker.io/library/busybox` -> `docker.io/library/busybox`, `docker.io/library`, `docker.io`
  - Then strips port from final host token (if present) before wildcard expansion.
  - Adds wildcard domain fallbacks by removing leading label iteratively:
    - `example.com` -> `*.com`
    - multi-label domains yield `*.sub.tld`, `*.tld`, etc.

### Dependencies
- Standard library: `errors`, `fmt`, `strings`.
- External: `go.podman.io/image/v5/docker/reference` for Docker reference typing/parsing and display (`FamiliarString`).

### Integration role
These functions are backend pieces for policy resolution (`ImageReference.PolicyConfigurationIdentity` comments indicate call path). They encode both:
- exact identity lookup (strict tag/digest semantics),
- broader namespace search strategy (repo parents + wildcarded registries).

### Risks / edge cases
- Code assumes caller guarantees `!reference.IsNameOnly()`. If violated, identity returns an internal inconsistency error.
- References containing both tag and digest are treated as unexpected and rejected (even though comment notes they can exist).
- Port stripping only affects wildcard phase; explicit namespace entries may still include `host:port`.
- Wildcard expansion is purely dot-based; unusual host formats (non-DNS-like names) may reduce fallback coverage.

### Study notes
- `ref.Name()` is fully normalized/expanded, so policy matching is against canonical registry/repo naming, not user shorthand.
- Namespace ordering matters: most specific first, then broader parents, then wildcard domains.
- The returned list can be read as a deterministic policy search precedence chain.

