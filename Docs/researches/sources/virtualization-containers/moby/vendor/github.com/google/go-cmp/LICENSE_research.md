# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/LICENSE

Source group: `group-033426-726f349846d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/go-cmp/LICENSE`

**Purpose**
- Defines the redistribution and liability terms for vendored `google/go-cmp` code in this repository.
- It is a permissive 3-clause BSD-style license text (copyright by The Go Authors, 2017).

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Key legal clauses:
  - Must retain copyright + license text in source redistributions.
  - Must reproduce copyright + license text in binary redistributions/docs.
  - Cannot use Google/contributor names for endorsement without permission.
  - Provided “AS IS” with broad warranty and liability disclaimer.

**Dependencies**
- No technical dependencies.
- Legal dependency: downstream distribution/compliance processes must preserve this notice.

**Integration Role**
- Supports legal compliance for the vendored `go-cmp` package under `moby/vendor/...`.
- Relevant to packaging, SBOM/license scanning, and release artifact documentation.

**Risks**
- Compliance risk if license text is omitted from redistributed source/binaries.
- Branding/legal risk if contributor names are used in marketing/endorsement language.

**Study Notes**
- Treat as a standard BSD-3-Clause family license during audits.
- Verify build/release pipelines include third-party notices for vendored components.

