# Research: sources/virtualization-containers/podman/vendor/github.com/google/go-cmp/LICENSE

Source group: `group-035264-d30e6a67d082`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/google/go-cmp/LICENSE`

### Purpose
Defines the redistribution and liability terms for vendored `github.com/google/go-cmp` code (BSD-3-Clause style license from The Go Authors).

### Important Symbols / Configuration
- No code symbols or runtime configuration.
- Key legal clauses:
  - Must retain copyright + license text in source redistributions.
  - Must reproduce notice/disclaimer in binary redistributions/docs.
  - No endorsement use of Google/contributor names without permission.
  - Broad warranty and liability disclaimer (“AS IS”).

### Dependencies
- No technical dependencies.
- Legal dependency: downstream packaging/distribution process must preserve required notices.

### Integration Role
- Serves as compliance metadata for vendored third-party code in Podman’s dependency tree.
- Enables lawful redistribution of builds that include `go-cmp`.

### Risks
- Compliance risk if license text is removed from source or omitted from binary attribution materials.
- Branding/legal risk if project messaging implies Google/contributor endorsement.

### Study Notes
- Treat as a standard permissive 3-clause BSD license.
- Verify SBOM/NOTICE packaging includes this file when producing distributable artifacts.

