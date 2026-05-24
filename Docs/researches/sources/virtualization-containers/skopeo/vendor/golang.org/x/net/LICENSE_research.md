# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/net/LICENSE

Source group: `group-037610-f23818225d4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/LICENSE`

**Purpose**
- Defines the BSD-3-Clause-style license terms for vendored `golang.org/x/net` code in this repo.

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Preserve copyright + license/disclaimer in source redistributions.
  - Reproduce same notices in binary redistributions/docs.
  - No endorsement use of Google LLC or contributor names without permission.
  - Broad warranty/liability disclaimer (“AS IS”).

**Dependencies**
- Legal companion to vendored source distribution; pairs with `PATENTS` for IP scope.
- No build/runtime dependency impact.

**Integration role**
- Enables lawful redistribution of Skopeo with vendored `x/net` sources/binaries.
- Must be retained in vendor tree and downstream packaging artifacts.

**Risks**
- Compliance risk if notices are stripped from source/binary packages.
- Marketing/legal risk if project implies Google endorsement.
- Warranty expectations must not contradict upstream disclaimer in redistribution materials.

**Study notes**
- Treat as required attribution/compliance artifact, not executable content.
- Verify release packaging pipelines retain this file and include license text in notices.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/net/PATENTS`

**Purpose**
- Grants additional patent rights from Google for Go implementation code, including this vendored component context.

**Important symbols/configuration**
- No code symbols or config.
- Core legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims triggered only by further modifications.
  - Termination trigger: if licensee initiates/joins patent litigation alleging infringement by this implementation.

**Dependencies**
- Works alongside `LICENSE`; together define copyright + patent permission envelope.
- No technical/runtime dependencies.

**Integration role**
- Reduces patent uncertainty for use/redistribution of vendored Go project code.
- Important for legal due diligence in enterprise/container distribution of Skopeo.

**Risks**
- Patent grant can terminate upon certain offensive patent actions by the licensee.
- Misreading scope: does not cover all possible modified derivatives, only necessarily infringed claims tied to this implementation.

**Study notes**
- Keep with vendored source in compliance bundles.
- For legal review, evaluate whether organizational patent-litigation posture could affect continued grant coverage.

