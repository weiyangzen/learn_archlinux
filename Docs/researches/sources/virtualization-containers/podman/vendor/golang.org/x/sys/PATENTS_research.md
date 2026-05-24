# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/PATENTS

Source group: `group-035842-c0591bee0224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/LICENSE`

- **Purpose**: BSD-3-Clause-style license text governing use/redistribution of vendored `golang.org/x/sys` code.
- **Important symbols/configuration**: No code symbols; key legal conditions are:
  - retain copyright/conditions/disclaimer in source distributions,
  - reproduce them in binary distribution docs/materials,
  - no endorsement using Google LLC/contributor names without permission.
- **Dependencies**: Legal companion to vendored source files; pairs with `PATENTS` for IP scope.
- **Integration role**: Enables Podman’s vendored dependency redistribution while defining attribution and disclaimer obligations for downstream packaging.
- **Risks**:
  - Missing attribution text in source/binary redistribution can create license non-compliance.
  - Marketing language implying endorsement by Google/contributors can violate terms.
- **Study notes**:
  - Treat this as compliance metadata, not runtime logic.
  - Verify distro packaging pipelines include license files in appropriate locations.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/PATENTS`

- **Purpose**: Additional patent grant for “this implementation” of Go code distributed by Google.
- **Important symbols/configuration**: No code symbols; core legal mechanics:
  - broad royalty-free patent license for necessarily infringed claims,
  - excludes claims triggered only by further modifications,
  - termination on initiating certain patent litigation alleging infringement by this implementation.
- **Dependencies**: Works alongside `LICENSE`; applies to Go-project-distributed implementation scope.
- **Integration role**: Reduces patent uncertainty for consumers of vendored `x/sys` while setting litigation-triggered termination conditions.
- **Risks**:
  - Misreading scope: grant is limited to necessarily infringed claims in this implementation.
  - Patent-assertion actions can terminate granted rights for this implementation.
- **Study notes**:
  - Keep `PATENTS` with vendored code during redistribution.
  - For legal/security review, evaluate modifications separately since grant narrows around upstream implementation boundaries.

