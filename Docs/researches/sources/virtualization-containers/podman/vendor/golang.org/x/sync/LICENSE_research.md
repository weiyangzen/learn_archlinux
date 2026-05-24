# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sync/LICENSE

Source group: `group-035839-6945d65d8f00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sync/LICENSE`

**Purpose**
- Defines the copyright and redistribution terms for the vendored `golang.org/x/sync` code (Go Authors / Google BSD-style license text).

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal clauses:
  - Source redistributions must retain copyright + conditions + disclaimer.
  - Binary redistributions must reproduce same notices in docs/materials.
  - No endorsement use of Google LLC/contributor names without permission.
  - Broad “AS IS” warranty and liability disclaimer.

**Dependencies**
- Legal dependency only; applies to the vendored package contents.
- No technical/runtime dependency declarations in this file.

**Integration role**
- Compliance artifact bundled with vendored third-party source under Podman’s vendor tree.
- Supports lawful redistribution of builds/source containing `x/sync`.

**Risks**
- Packaging/compliance risk if notices are omitted in source or binary distributions.
- Branding/legal risk if endorsement restriction is violated.

**Study notes**
- Treat as BSD-3-Clause-like obligations for redistribution workflows.
- Verify release packaging includes third-party license notices for vendored deps.

---

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/sync/PATENTS`

**Purpose**
- Adds a Google patent license grant for “this implementation” (Go project-distributed works), including the vendored code context.

**Important symbols/configuration**
- No code symbols or config.
- Key legal mechanics:
  - Patent grant is perpetual, worldwide, royalty-free, non-exclusive, irrevocable (with termination condition).
  - Scope limited to claims “necessarily infringed” by the implementation itself.
  - Excludes infringement caused only by further modification.
  - Termination trigger: initiating/ordering patent litigation alleging this implementation infringes.

**Dependencies**
- Legally coupled to the Go implementation and LICENSE terms for distributed code.
- No runtime/build dependency effect.

**Integration role**
- Complements LICENSE in vendor legal bundle; clarifies patent rights posture for use/redistribution of `x/sync` code.

**Risks**
- Legal exposure if users assume broader patent coverage than granted.
- Patent-right termination risk under the litigation trigger clause.

**Study notes**
- Keep PATENTS file with LICENSE in attribution/compliance docs.
- For enterprise/legal review, highlight the narrow “necessarily infringed” scope and litigation-triggered termination.

