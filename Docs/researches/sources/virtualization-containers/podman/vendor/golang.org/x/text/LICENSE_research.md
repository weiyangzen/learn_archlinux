# Research: sources/virtualization-containers/podman/vendor/golang.org/x/text/LICENSE

Source group: `group-035878-90654bfcc1f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/LICENSE`

- **Purpose**: Defines the redistribution and liability terms for vendored `golang.org/x/text` code (BSD-3-Clause style license text from Go Authors/Google).
- **Important symbols/configuration**:
  - Source redistribution must retain copyright + conditions + disclaimer.
  - Binary redistribution must reproduce same notices in docs/materials.
  - No endorsement use of “Google LLC” or contributor names without permission.
  - Broad “AS IS” warranty disclaimer and liability exclusion.
- **Dependencies**: No code/runtime dependency; this is legal metadata attached to vendored source.
- **Integration role**: Governs compliance obligations when Podman redistributes this vendored component in source or binary form.
- **Risks**:
  - Missing notice propagation in release artifacts/docs can create license non-compliance.
  - Marketing language implying Google/contributor endorsement violates terms.
- **Study notes**:
  - Treat this as a required third-party notice artifact in packaging/release pipelines.
  - Pair with project-wide NOTICE/license-bundle generation checks.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/text/PATENTS`

- **Purpose**: Adds a patent license grant for “this implementation” of Go-distributed works, including termination conditions.
- **Important symbols/configuration**:
  - Grant is perpetual, worldwide, non-exclusive, royalty-free, irrevocable (subject to termination clause).
  - Scope is only patent claims necessarily infringed by this implementation.
  - Excludes claims triggered only by further modification.
  - Patent-litigation trigger: initiating specified infringement litigation terminates granted patent rights for this implementation.
- **Dependencies**: Legal companion to LICENSE; no runtime behavior.
- **Integration role**: Clarifies patent-right posture for vendored Go ecosystem code and downstream redistribution/use.
- **Risks**:
  - Misunderstanding scope (especially modification exclusion) can lead to over-assumed patent coverage.
  - Aggressive patent litigation posture can terminate granted rights under this file’s condition.
- **Study notes**:
  - Keep PATENTS bundled with the corresponding vendored package notices.
  - For legal review, read LICENSE + PATENTS together as one compliance unit.

