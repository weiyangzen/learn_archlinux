# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/PATENTS

Source group: `group-034476-cf84d6e01d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/LICENSE`

- **Purpose**
  - Defines redistribution and liability terms for the vendored `google.golang.org/protobuf` code (Go Authors copyright, 2018).
  - This is a permissive BSD-3-Clause-style license text.

- **Important symbols/configuration**
  - No code symbols or runtime configuration.
  - Key legal conditions:
    - Retain copyright + conditions + disclaimer in source.
    - Reproduce them in binary distribution docs/materials.
    - No endorsement use of Google/contributor names without permission.

- **Dependencies**
  - Not a technical dependency file; it is a legal artifact attached to the vendored dependency.

- **Integration role**
  - Supports license compliance for Moby’s vendored protobuf package.
  - Relevant to distribution workflows (source and binary releases).

- **Risks**
  - Compliance risk if notices/disclaimers are omitted in redistributed artifacts.
  - Marketing/legal risk if protected names are used as endorsements.
  - Warranty/liability disclaimer means no upstream guarantees.

- **Study notes**
  - Treat as mandatory attribution text for this vendored subtree.
  - Verify release packaging preserves required notice content.

---

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/PATENTS`

- **Purpose**
  - Adds an explicit Google patent license grant for this implementation (Go project code) and defines termination conditions.

- **Important symbols/configuration**
  - No code symbols or runtime configuration.
  - Key legal mechanics:
    - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
    - Excludes claims only triggered by further modification.
    - Patent license terminates if licensee initiates certain patent litigation alleging infringement by this implementation.

- **Dependencies**
  - Legal companion to the license terms for the same vendored code; not a build/runtime dependency.

- **Integration role**
  - Clarifies patent posture for using/distributing vendored protobuf implementation in Moby.
  - Important for legal due diligence in enterprise/commercial distribution.

- **Risks**
  - Patent-rights termination risk if organization pursues covered patent claims.
  - Misreading scope risk: grant is limited to necessarily infringed claims of this implementation.

- **Study notes**
  - Review together with `LICENSE`; they operate as a pair for compliance and risk assessment.
  - Escalate to legal review when distribution policy or patent strategy is sensitive.

