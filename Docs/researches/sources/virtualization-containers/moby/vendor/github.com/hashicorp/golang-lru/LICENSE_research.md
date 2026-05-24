# Research: sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/LICENSE

Source group: `group-033489-c5b572848970`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/hashicorp/golang-lru/LICENSE`

- **Purpose**
  - Declares licensing terms for vendored `github.com/hashicorp/golang-lru` code: **Mozilla Public License 2.0 (MPL-2.0)**.
  - Establishes copyright attribution to HashiCorp (2014).

- **Important symbols / configuration**
  - Not code symbols; key legal constructs are defined terms: `Covered Software`, `Modifications`, `Larger Work`, `Contributor`, `Patent Claims`, `Secondary License`, `Incompatible With Secondary Licenses`.
  - Operational obligations appear in sections 3.x (source/executable redistribution, notices).
  - Patent and compliance triggers appear in sections 2.1(b), 2.3, 5.2.

- **Dependencies**
  - No runtime/build dependency.
  - Legal dependency on MPL-2.0 compliance for distribution of the covered vendored files.
  - References secondary-license compatibility rules (GPL/LGPL/AGPL paths) when applicable.

- **Integration role in repo**
  - Provides the required upstream license text inside the vendored dependency tree.
  - Supports license scanning, redistribution correctness, and downstream packaging/legal review for the Moby vendor bundle.

- **Risks**
  - Removing or altering required notices can violate section 3.4.
  - Distributing binaries without corresponding source-availability path can violate section 3.2.
  - Patent litigation by distributor may terminate granted rights (section 5.2).
  - Mixing/modifying vendored files without tracking MPL obligations can create release/compliance risk.

- **Study notes**
  - MPL-2.0 is **file-level copyleft**: modifications to covered files stay under MPL; larger combined works may use different terms if MPL conditions are met.
  - Keep this license file and notices intact in vendor updates.
  - If legal posture is important, map actual modified vendored files to MPL notice requirements during release prep.

