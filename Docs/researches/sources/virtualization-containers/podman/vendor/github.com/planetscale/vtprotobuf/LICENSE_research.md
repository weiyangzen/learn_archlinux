# Research: sources/virtualization-containers/podman/vendor/github.com/planetscale/vtprotobuf/LICENSE

Source group: `group-035448-6358d522975b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/planetscale/vtprotobuf/LICENSE`

### Purpose
This file defines the redistribution and liability terms for vendored `vtprotobuf` code inside Podman’s dependency tree. It is a permissive BSD-3-Clause-style license text.

### Important Symbols / Configuration
No code symbols or runtime configuration.  
Key legal clauses:
- Source redistributions must retain copyright + conditions + disclaimer.
- Binary redistributions must include the same notices in docs/materials.
- Contributor names (explicitly including Google Inc.) cannot be used for endorsement without permission.
- Software is provided “AS IS” with broad warranty/liability disclaimer.

### Dependencies
No technical/runtime dependencies.  
Legal dependency: downstream distributions must carry forward license notices to remain compliant.

### Integration Role
As a `vendor/.../LICENSE` artifact, this supports third-party license compliance for packaged/source distributions of the repository and any derived binaries.

### Risks
- Compliance risk if this license text is omitted from redistributed source/binary artifacts.
- Attribution/marketing risk if contributor names are used in promotional claims.
- Governance risk if automated license collection pipelines fail to include vendored licenses.

### Study Notes
- Treat this as a legal metadata file, not executable logic.
- For audits, map it to the `github.com/planetscale/vtprotobuf` vendored module and verify inclusion in NOTICE/license bundles during release.

