# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/PATENTS

Source group: `group-029119-6260d90e9478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/LICENSE`

**Purpose**
- Defines the redistribution and liability terms for vendored `golang.org/x/net` code (BSD-3-Clause style Go project license text).

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license/disclaimer in source redistributions.
  - Reproduce notice/disclaimer in binary redistributions/docs.
  - Do not use Google LLC or contributor names for endorsement without permission.
  - Broad “AS IS” warranty and liability disclaimer.

**Dependencies**
- No technical dependencies; legal dependency for compliant reuse/distribution.

**Integration Role**
- Serves as the governing license document for this vendored subtree under `containerd/vendor/golang.org/x/net`.
- Supports downstream compliance when containerd is redistributed in source or binary form.

**Risks**
- Compliance risk if notices are stripped from source/binary packaging.
- Marketing/legal risk if project branding implies Google/contributor endorsement.
- Standard warranty/liability disclaimer means maintainers/users assume operational risk.

**Study Notes**
- Treat as a required artifact in SBOM/license scans and release packaging.
- Aligns with common Go ecosystem vendoring practice; keep intact during vendor updates.

---

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/net/PATENTS`

**Purpose**
- Adds an explicit Google patent grant for “this implementation” of Go-distributed works, including this vendored component lineage.

**Important Symbols / Configuration**
- No code symbols or runtime configuration.
- Core legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims infringed only by further modification.
  - Termination trigger if licensee initiates/causes patent litigation alleging this implementation infringes patents.

**Dependencies**
- Legal companion to `LICENSE`; together define copyright + patent posture.

**Integration Role**
- Reduces patent uncertainty for using/distributing unmodified or ordinarily modified Go implementation code in containerd’s vendored dependency.
- Important for enterprise/legal review of third-party components.

**Risks**
- Patent grant can terminate upon certain litigation actions, creating legal exposure for litigating parties.
- Misreading scope (“necessarily infringed” vs. broader patent coverage) can lead to over-assumed rights.

**Study Notes**
- Keep paired with LICENSE in compliance bundles.
- When doing legal due diligence, highlight litigation-termination clause and modification-scope limitation.

