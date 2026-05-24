# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go

Source group: `group-035668-da7f23ab0ab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/docker/policyconfiguration/naming.go`

### Purpose
Implements Docker image-reference normalization helpers used for policy lookup:
- `DockerReferenceIdentity`: builds a single concrete identity key (`name:tag` or `name@digest`).
- `DockerReferenceNamespaces`: builds fallback namespace keys from most specific repo path to broader scopes, including wildcard domains.

### Important Symbols / Logic
- `DockerReferenceIdentity(ref reference.Named) (string, error)`
  - Starts from `ref.Name()`.
  - Type-asserts to:
    - `reference.NamedTagged` (`:tag`)
    - `reference.Canonical` (`@digest`)
  - Enforces exactly one of tag/digest.
  - Errors on:
    - both present (explicitly noted as possible),
    - neither present (caller contract violation),
    - impossible default branch.
- `DockerReferenceNamespaces(ref reference.Named) []string`
  - Appends progressively shorter slash-trimmed namespaces from `ref.Name()` (repo -> parent namespace -> registry host).
  - Strips registry port from host before wildcard generation.
  - Appends wildcard domains by dropping leftmost label repeatedly: `*.example.com`, `*.com`.

### Dependencies
- Stdlib: `errors`, `fmt`, `strings`.
- External: `go.podman.io/image/v5/docker/reference` for Docker reference interfaces and formatting (`FamiliarString`).

### Integration Role
Backend utility for policy resolution (comment references `ImageReference.PolicyConfigurationIdentity`):
- Identity function provides exact-match key.
- Namespace function provides hierarchical fallback search order for policy matching.

### Risks / Edge Cases
- Caller must ensure non-name-only refs (`!reference.IsNameOnly()`); otherwise identity returns internal-inconsistency error.
- Tagged+digested refs are rejected even though parser can produce them; policy code relying on combined refs will fail here.
- Port-stripping only affects wildcard phase; direct namespace entries may still include `host:port`.
- Wildcard generation is purely dot-based; unusual hostnames may yield limited wildcard coverage.

### Study Notes
- Matching strategy is intentionally conservative: exact reference first, then namespace parents, then wildcard registry scopes.
- Commented behavior emphasizes expanded canonical names (e.g., `docker.io/library/...`) rather than user-short forms.
- This file is policy-key shaping logic, not reference parsing/validation logic.

