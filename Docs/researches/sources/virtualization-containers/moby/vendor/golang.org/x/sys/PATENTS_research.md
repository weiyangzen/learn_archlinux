# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/PATENTS

Source group: `group-034295-ca85dad1d0d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/LICENSE`

- **Purpose**: Defines the redistribution and liability terms for vendored `golang.org/x/sys` code (BSD-3-Clause style license text).
- **Important symbols/configuration**: No code symbols or runtime configuration; key legal clauses are:
  - Source/binary redistribution allowed with notice retention.
  - No endorsement using Google LLC/contributor names without permission.
  - Broad “AS IS” warranty disclaimer and liability limitation.
- **Dependencies**: Legal dependency for any distribution of this vendored code; no technical/runtime dependency.
- **Integration role**: Acts as mandatory attribution/compliance artifact in Moby’s vendored third-party tree.
- **Risks**:
  - Compliance risk if notices/disclaimers are omitted in source or binary distributions.
  - Marketing/legal risk if contributor/Google names are used for endorsement.
- **Study notes**:
  - Treat as a standard permissive license with attribution + non-endorsement requirements.
  - Ensure release packaging/docs preserve this text.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/PATENTS`

- **Purpose**: Adds a patent rights grant from Google for “this implementation” of Go-distributed works.
- **Important symbols/configuration**: No code symbols/config; key legal mechanics:
  - Perpetual, worldwide, royalty-free patent license for necessarily infringed claims.
  - Excludes claims only triggered by further modification.
  - Patent grant terminates if the licensee initiates certain patent litigation alleging infringement by this implementation.
- **Dependencies**: Legal companion to the license; relevant where Go project code is incorporated.
- **Integration role**: Clarifies patent posture for vendored Go-origin code within Moby.
- **Risks**:
  - Legal risk if downstream assumes broader patent coverage than granted.
  - Termination-trigger risk in offensive patent litigation scenarios.
- **Study notes**:
  - Read together with `LICENSE`; this file extends IP terms, not usage mechanics.
  - Important for enterprise legal review and redistribution policies.

