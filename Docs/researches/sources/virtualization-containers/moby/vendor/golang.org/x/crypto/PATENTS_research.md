# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/PATENTS

Source group: `group-034233-bb70b1375e05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/LICENSE`

- **Purpose**
  - Defines the redistribution terms for vendored `golang.org/x/crypto` code (BSD-3-Clause style license text).

- **Important symbols / configuration**
  - No code symbols or runtime configuration.
  - Key legal conditions:
    - Must retain copyright + license text in source redistributions.
    - Must reproduce copyright + license text in binary redistributions/docs.
    - Cannot use Google LLC or contributor names for endorsement without permission.
  - Standard “AS IS” warranty and liability disclaimer.

- **Dependencies**
  - Not a technical dependency; this is a legal/compliance dependency tied to distributing the vendored package.

- **Integration role**
  - Governs how Moby can ship and redistribute this vendored crypto code in source and binary artifacts.
  - Must be preserved in packaging and third-party notices workflows.

- **Risks**
  - Compliance risk if notices are dropped in binary distributions.
  - Branding/endorsement risk if names are used in marketing improperly.

- **Study notes**
  - Treat as BSD-3-Clause-equivalent obligations in SBOM/license audits.
  - Verify release tooling carries third-party license texts for vendored deps.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/PATENTS`

- **Purpose**
  - Adds a patent rights grant from Google for “this implementation” (Go project-distributed copyrightable works).

- **Important symbols / configuration**
  - No code symbols or runtime configuration.
  - Key legal mechanics:
    - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
    - Scope excludes claims triggered only by further modification.
    - Patent grant terminates if licensee initiates certain patent litigation alleging infringement by this implementation.

- **Dependencies**
  - Legal companion to LICENSE for Go-project code; relevant to users/distributors of vendored `x/crypto`.

- **Integration role**
  - Reduces patent uncertainty for using/distributing unmodified implementation.
  - Must remain available with vendored legal materials.

- **Risks**
  - Patent protection scope narrows for modified derivatives.
  - Termination trigger creates legal exposure if organization engages in covered patent suits.

- **Study notes**
  - Capture this in legal review as “additional patent grant with litigation-termination condition.”
  - When assessing custom forks/patches, confirm whether modifications move usage outside the grant’s core scope.

