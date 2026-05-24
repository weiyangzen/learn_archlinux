# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/PATENTS

Source group: `group-037171-dee316b9d582`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/LICENSE`

- **Purpose**: Defines the BSD-3-Clause-style copyright and redistribution terms for the vendored `google.golang.org/protobuf` code.
- **Important clauses (treated as “symbols” for legal text)**:
  - Source redistribution must keep copyright notice, conditions, and disclaimer.
  - Binary redistribution must reproduce the same notices in docs/materials.
  - “Google Inc.” / contributor names cannot be used for endorsement without permission.
  - Strong “AS IS” warranty disclaimer and liability limitation.
- **Dependencies**: No runtime/code dependencies; this is a legal dependency tied to distributing the vendored protobuf source/binaries.
- **Integration role**: Governs how this vendored subtree can be reused and redistributed as part of `runc` packaging or downstream distribution.
- **Risks**:
  - Compliance risk if notices are stripped from source or binary distributions.
  - Marketing/legal risk if product messaging implies Google endorsement.
  - Liability expectations must align with the provided warranty disclaimer.
- **Study notes**:
  - Track this as third-party license metadata for release/compliance docs.
  - Ensure packaging pipelines include license text in binary artifacts.

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/PATENTS`

- **Purpose**: Adds an explicit Google patent grant for the covered Go implementation artifacts, with a retaliation-based termination condition.
- **Important clauses**:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims in this implementation.
  - Scope excludes claims triggered only by further modifications.
  - Patent license terminates if recipient initiates/joins patent litigation alleging infringement by this implementation.
- **Dependencies**: Legally depends on use/distribution of this specific implementation; no code/runtime dependency.
- **Integration role**: Complements `LICENSE` by clarifying patent rights for vendored protobuf code in `runc` distribution chains.
- **Risks**:
  - Patent rights are narrower than broad “any modification” assumptions.
  - Retaliation clause can terminate rights in litigation scenarios.
- **Study notes**:
  - Keep PATENTS file shipped with vendored source where applicable.
  - Flag for legal review in organizations with active patent enforcement posture.

