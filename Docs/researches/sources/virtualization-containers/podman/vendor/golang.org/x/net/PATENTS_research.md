# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/PATENTS

Source group: `group-035821-87286f86921f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/net/LICENSE`

**Purpose**
- Defines the redistribution and warranty terms for vendored `golang.org/x/net` code (BSD-3-Clause style Go Authors license text).

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Key legal conditions:
  - Must retain copyright + license/disclaimer in source redistributions.
  - Must reproduce them in binary redistribution docs/materials.
  - Cannot use `Google LLC` or contributor names for endorsement without permission.
  - Software provided “AS IS” with broad warranty/liability disclaimer.

**Dependencies**
- Legal dependency only: applies to copied/distributed vendor source and binaries.
- Typically paired with the adjacent `PATENTS` grant file in Go project components.

**Integration role**
- Compliance artifact for Podman’s vendored third-party Go module.
- Required for lawful redistribution of the bundled `x/net` code in source/binary deliverables.

**Risks**
- Packaging/compliance risk if license text is omitted from source or binary notices.
- Marketing/legal risk if endorsement clause is violated.
- Operational/legal exposure if teams assume warranties contrary to the disclaimer.

**Study notes**
- Treat as a mandatory notice file in release pipelines and SBOM/license reporting.
- Verify downstream image/package docs include this notice when shipping binaries.

---

## `sources/virtualization-containers/podman/vendor/golang.org/x/net/PATENTS`

**Purpose**
- Adds Google patent license grant terms for “this implementation” of Go-distributed code.

**Important symbols / configuration**
- No code symbols or runtime configuration.
- Key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Scope excludes claims infringed only by further modifications.
  - Patent license terminates if licensee initiates certain patent litigation alleging infringement by this implementation.

**Dependencies**
- Legal companion to the main license; relevant when consuming/distributing Go project code.
- Depends on interpretation of “this implementation” (Google-distributed Go works).

**Integration role**
- Clarifies patent-rights posture for vendored `x/net` within Podman.
- Important for corporate legal review of third-party components in container/runtime distributions.

**Risks**
- Patent grant can terminate under defined litigation triggers; potential enterprise legal risk.
- Misreading scope could lead to overestimating patent coverage for heavily modified forks.

**Study notes**
- Keep with license notices in compliance bundles.
- For policy work, flag the termination trigger and modification-scope limitation for legal counsel review.

