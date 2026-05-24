# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/PATENTS

Source group: `group-035790-e704f08ef4e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/LICENSE`

- **Purpose**: Defines the redistribution and warranty terms for vendored `golang.org/x/crypto` code (BSD-3-Clause style license text from Go Authors/Google).
- **Important symbols/configuration**: No code symbols or runtime configuration; key legal clauses are:
  - retain copyright + license text in source redistributions,
  - reproduce notices in binary redistributions/docs,
  - no endorsement using Google/contributor names without permission.
- **Dependencies**: None at code/runtime level; legal dependency for compliant packaging/distribution.
- **Integration role**: Governs how Podman (via vendored `x/crypto`) can be redistributed in source/binary forms.
- **Risks**:
  - compliance risk if notices are omitted in source/binary artifacts,
  - branding/legal risk if names are used for endorsement,
  - explicit “AS IS” disclaimer means no upstream warranty/liability coverage.
- **Study notes**: Treat as a mandatory third-party attribution artifact in release/legal review workflows.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/PATENTS`

- **Purpose**: Adds a patent grant for Google’s Go implementation contributions included in this vendored code.
- **Important symbols/configuration**: No technical symbols/config; core legal mechanics:
  - broad royalty-free patent license for necessarily infringed claims,
  - excludes claims triggered only by further modifications,
  - includes patent-retaliation termination if licensee initiates certain patent litigation.
- **Dependencies**: No runtime dependency; legal dependency linked to use/redistribution of this implementation.
- **Integration role**: Complements `LICENSE` by clarifying patent rights around included Go project code.
- **Risks**:
  - loss of granted patent rights upon triggering litigation clause,
  - ambiguity risk when modifications move beyond “this implementation” scope.
- **Study notes**: Review together with `LICENSE` during legal due diligence; especially relevant for organizations with active patent enforcement programs.

