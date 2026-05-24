# Research: sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/LICENSE

Source group: `group-033433-b88895fbc14d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/google/go-containerregistry/LICENSE`

**Purpose**
- Provides the full Apache License 2.0 text governing use, modification, and redistribution of vendored `go-containerregistry` source in this repository subtree.

**Important symbols / configuration**
- Legal definitions section (`License`, `Licensor`, `Legal Entity`, `Contribution`, etc.) establishes interpretation scope.
- Core grant clauses:
  - Section 2: copyright license grant.
  - Section 3: patent license grant, with patent-litigation termination trigger.
- Redistribution conditions (Section 4) require:
  - shipping the license text,
  - marking modified files,
  - retaining copyright/patent/trademark notices,
  - carrying forward `NOTICE` attributions when applicable.
- Warranty/liability posture:
  - Section 7: “AS IS” disclaimer.
  - Section 8: limitation of liability.

**Dependencies**
- No runtime/build dependency; this is a legal/compliance artifact.
- Operationally depends on downstream packaging/release processes correctly preserving license and notice obligations.

**Integration role**
- Part of vendored third-party code compliance for Moby’s inclusion of `github.com/google/go-containerregistry`.
- Should be included in source distributions and considered in binary distribution attribution workflows.

**Risks**
- Compliance risk if redistribution conditions are missed (especially NOTICE propagation and modified-file marking).
- Patent-license termination risk if patent litigation is initiated as described in Section 3.
- Potential internal process drift if license scanning/packaging automation does not track vendored-license requirements.

**Study notes**
- Treat this as authoritative license text for this vendored component; do not edit locally except when syncing upstream vendor content.
- Verify whether a corresponding `NOTICE` file exists in the same vendor package and ensure release artifacts include required attributions.

