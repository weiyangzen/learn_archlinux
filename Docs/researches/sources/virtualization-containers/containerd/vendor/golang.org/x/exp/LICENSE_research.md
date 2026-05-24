# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/exp/LICENSE

Source group: `group-029115-80b9d5ab0fce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/exp/LICENSE`

**Purpose**
- Defines the OSS license terms for vendored `golang.org/x/exp` code (BSD-3-Clause style).

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal clauses:
  - Source/binary redistribution allowed with notice retention.
  - No endorsement using Google/contributor names without permission.
  - Broad “AS IS” warranty/liability disclaimer.

**Dependencies**
- No technical dependencies; this is a legal artifact tied to vendored source distribution.

**Integration role**
- Governs how this vendored dependency can be redistributed within containerd and downstream builds/artifacts.
- Must be preserved in source and accompanying binary documentation/materials.

**Risks**
- Compliance risk if copyright/license text is omitted from source or binary redistributions.
- Branding/legal risk if project marketing implies endorsement by Google or contributors.
- No warranty coverage from upstream authors.

**Study notes**
- Treat as mandatory distribution metadata, not executable behavior.
- For audits/SBOM/legal review, map this file to `golang.org/x/exp` package inclusion paths.

---

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/exp/PATENTS`

**Purpose**
- Adds an explicit patent grant from Google for the Go implementation code distributed as part of the project.

**Important symbols/configuration**
- No code symbols or runtime config.
- Key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope limited to this implementation (not arbitrary downstream modifications).
  - Patent license termination trigger if recipient initiates certain patent litigation.

**Dependencies**
- Legally coupled to the corresponding Go implementation code in the vendored dependency.

**Integration role**
- Reduces patent uncertainty for normal use/redistribution of included Go project code.
- Important for enterprise/legal review of vendored third-party components.

**Risks**
- Patent grant can terminate upon specified offensive patent actions.
- Misreading scope could lead to over-assuming coverage for heavily modified derivatives.

**Study notes**
- Keep this file with the associated vendored code during redistribution/compliance packaging.
- In legal due diligence, evaluate litigation-trigger clause impact on organizational patent strategy.

