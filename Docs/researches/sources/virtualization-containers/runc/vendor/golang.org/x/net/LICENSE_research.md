# Research: sources/virtualization-containers/runc/vendor/golang.org/x/net/LICENSE

Source group: `group-037138-079d5b55896f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/net/LICENSE`

**Purpose**
- Defines the permissive 3-clause BSD-style license terms for vendored `golang.org/x/net` code in this repo.

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Key legal clauses:
  - Preserve copyright + license text in source/binary redistributions.
  - No endorsement use of `Google LLC` or contributors’ names without permission.
  - Broad “AS IS” warranty and liability disclaimer.

**Dependencies**
- Legal dependency only: applies to the vendored `x/net` source and redistributed artifacts that include it.

**Integration role**
- Governs how this repository can ship, modify, and redistribute the vendored networking package as part of `runc`.
- Must remain present in source distributions and be reflected in binary distribution docs/materials.

**Risks**
- Compliance risk if notices are removed from source or omitted from binary documentation.
- Branding/legal risk if project marketing implies Google/contributor endorsement.

**Study notes**
- Treat as a standard BSD-3-Clause-like license baseline for Go vendored code.
- For release workflows, verify license-file retention and third-party notice aggregation.


## FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/net/PATENTS`

**Purpose**
- Adds a Google patent grant specific to Go project implementations, supplementing the base copyright license.

**Important symbols/configuration**
- No code symbols or runtime configuration.
- Core terms:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims triggered only by further modifications.
  - Patent retaliation: license terminates if recipient initiates certain patent litigation over this implementation.

**Dependencies**
- Legal dependency on usage/distribution of this specific Go implementation content.

**Integration role**
- Reduces patent uncertainty for normal use/modification/distribution of vendored `x/net` as shipped with `runc`.
- Important for enterprise/legal review of container runtime supply chain components.

**Risks**
- Termination risk if organization files qualifying patent claims related to this implementation.
- Misinterpretation risk: coverage is narrow to “necessarily infringed” claims, not all possible derivative modifications.

**Study notes**
- Read together with `LICENSE`; this file is an additional IP grant, not a standalone permissive license.
- Compliance reviews should flag the retaliation clause for legal/policy teams.

