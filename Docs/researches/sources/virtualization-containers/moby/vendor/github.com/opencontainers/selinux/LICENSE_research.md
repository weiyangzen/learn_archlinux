# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/LICENSE

Source group: `group-033871-d3d689a47633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/selinux/LICENSE`

**Purpose**
- Provides the full Apache License 2.0 terms governing the vendored `opencontainers/selinux` source in this repository subtree.
- Defines rights to use, modify, redistribute, and contribute, plus liability/warranty limits.

**Important Symbols / Configuration**
- Legal definitions section (`License`, `Licensor`, `Contributor`, `Work`, `Derivative Works`, etc.) sets interpretation boundaries.
- Core operational clauses:
  - Copyright grant (Section 2)
  - Patent grant + patent-termination trigger on litigation (Section 3)
  - Redistribution obligations including NOTICE handling (Section 4)
  - Contribution default licensing (Section 5)
  - Trademark exclusion (Section 6)
  - Warranty disclaimer and liability limitation (Sections 7–8)

**Dependencies**
- No code/runtime dependencies; this is a legal/compliance artifact.
- Indirect dependency on packaging/distribution workflows to ensure license/notice propagation.

**Integration Role**
- Supports third-party license compliance for vendored Moby/OCI SELinux-related code.
- Must remain included when redistributing source/object forms that contain this component, alongside required notices.

**Risks**
- Compliance risk if redistributions omit license text, modification notices, or required attribution/NOTICE content.
- Legal risk if teams assume trademark rights are granted (they are explicitly not).
- Patent-license termination risk if initiating qualifying patent litigation.

**Study Notes**
- For repo-wide audits, pair this file with any nearby `NOTICE` files and top-level third-party attribution manifests.
- Track this as “Apache-2.0 (vendored)” in SBOM/license inventory and verify redistribution pipeline preserves required texts.

