# Research: sources/virtualization-containers/skopeo/vendor/github.com/pmezard/go-difflib/LICENSE

Source group: `group-037382-b2276914d2b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/pmezard/go-difflib/LICENSE`

**Purpose**
- Defines the legal terms for the vendored `go-difflib` dependency (copyright Patrick Mezard, 2013).
- It is a permissive **BSD-3-Clause-style** license governing redistribution/use in source and binary forms.

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Key legal clauses:
  - Must retain copyright + license text in source redistributions.
  - Must reproduce copyright + license text in binary redistribution docs/materials.
  - Contributor names cannot be used for endorsement without prior written permission.
  - Standard “AS IS” warranty disclaimer and liability limitation.

**Dependencies**
- No technical/runtime dependencies.
- Serves as a legal dependency for the corresponding vendored package under `vendor/github.com/pmezard/go-difflib`.

**Integration role**
- Part of repository compliance metadata for third-party code in the Skopeo vendor tree.
- Needed to satisfy redistribution obligations when shipping source, binaries, or container artifacts containing this vendored component.

**Risks**
- Compliance risk if this license text is omitted from redistributed source/binary documentation.
- Branding/legal risk if contributor names are used in marketing/endorsement language.
- Operational risk is legal/process-oriented, not functional.

**Study notes**
- Treat as a required notice file for packaging/release pipelines.
- Verify OSS attribution bundles include this exact license text.
- Classify internally as permissive (BSD-3-Clause family) for license policy checks.

