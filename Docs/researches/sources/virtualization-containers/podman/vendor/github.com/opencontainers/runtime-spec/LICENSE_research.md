# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-spec/LICENSE

Source group: `group-035426-ad3a60dc72f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runtime-spec/LICENSE`

### Purpose
Defines the legal terms for vendored `opencontainers/runtime-spec` content under Apache License 2.0, including rights to use/modify/distribute and required compliance conditions.

### Important Symbols / Configuration
No code symbols or runtime configuration. Key legal constructs in this file:
- Definitions (`License`, `Work`, `Derivative Works`, `Contribution`, `Contributor`)
- Copyright grant (Section 2)
- Patent grant + termination on patent litigation (Section 3)
- Redistribution conditions (Section 4: include license, mark modifications, preserve notices, handle `NOTICE`)
- Warranty disclaimer and liability limitation (Sections 7–8)

### Dependencies
- Depends on Apache 2.0 legal framework text itself.
- References optional `NOTICE` handling requirements if the upstream work includes a `NOTICE` file.

### Integration Role
Acts as compliance metadata for the vendored OCI runtime-spec package inside Podman’s source tree. It governs redistribution and modification obligations when this vendored component is shipped or altered.

### Risks
- Compliance risk if redistribution conditions are missed (license copy, change notices, retained attributions).
- Legal risk if patent-termination clause is ignored during patent disputes.
- Documentation/packaging risk if required third-party notices are omitted in downstream distributions.

### Study Notes
- Treat this as a policy artifact, not executable logic.
- For audits, cross-check:
  - presence of Apache-2.0 license text in distributions,
  - modification markers in changed vendored files,
  - preservation of copyright/patent/trademark notices,
  - inclusion of `NOTICE` content when applicable.

