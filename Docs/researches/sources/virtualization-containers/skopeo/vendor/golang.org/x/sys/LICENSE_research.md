# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/LICENSE

Source group: `group-037625-e6a42559f952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/LICENSE`

- **Purpose**: Defines the upstream `golang.org/x/sys` code license terms (BSD-3-Clause style) for redistribution in Skopeo’s vendored tree.
- **Important symbols/configuration**:
  - Core conditions:
    1. Retain copyright + license text in source.
    2. Reproduce notices in binary distributions/docs.
    3. No endorsement using Google LLC/contributor names without permission.
  - Warranty/liability disclaimer: software provided “AS IS”, broad exclusion of damages.
- **Dependencies**: No runtime/code dependency; legal dependency for compliant packaging and redistribution.
- **Integration role**: Acts as mandatory legal metadata accompanying vendored `x/sys` sources; should be preserved in source tarballs and downstream binary/documentation artifacts.
- **Risks**:
  - Compliance risk if notices are omitted from redistributed binaries/docs.
  - Branding/legal risk if names are used in promotion contrary to clause 3.
- **Study notes**:
  - Treat as third-party license provenance file.
  - Map this to SBOM/license reporting as BSD-3-Clause-equivalent with explicit non-endorsement clause.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/PATENTS`

- **Purpose**: Adds Google’s patent grant terms for Go implementation code included in the vendored package.
- **Important symbols/configuration**:
  - Grant scope: perpetual, worldwide, royalty-free, non-exclusive patent license for necessarily infringed claims.
  - Limitation: excludes claims infringed only بسبب further modifications.
  - Termination trigger: patent litigation asserting this Go implementation infringes causes patent license termination for the implementation.
- **Dependencies**: Legal companion to the license; no build/runtime effect.
- **Integration role**: Complements `LICENSE` by clarifying patent rights for distributed Go-origin code in vendor.
- **Risks**:
  - Legal exposure if downstreams ignore patent-termination condition.
  - Misinterpretation risk around what counts as “further modification” and “necessarily infringed” claims.
- **Study notes**:
  - Track alongside SPDX/license docs as patent-notice material.
  - For policy review, flag as a separate patent grant with retaliation clause, not a standalone software license.

