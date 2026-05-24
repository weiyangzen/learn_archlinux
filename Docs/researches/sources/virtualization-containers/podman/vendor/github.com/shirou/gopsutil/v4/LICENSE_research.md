# Research: sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/LICENSE

Source group: `group-035470-8fd4e9510fe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/shirou/gopsutil/v4/LICENSE`

- **Purpose**
  - Defines redistribution and liability terms for vendored `gopsutil` code included in the Podman source tree.
  - Records an additional upstream attribution: `internal/common/binary.go` is copied/modified from Go’s `encoding/binary` source.

- **Important symbols / configuration**
  - No code symbols or runtime configuration.
  - Legally important clauses:
    - Preserve copyright notice + license text in source redistributions.
    - Reproduce notice/license in binary redistribution docs/materials.
    - No endorsement use of author/contributor names without permission.
    - Broad “AS IS” warranty disclaimer and limitation of liability.
  - Includes **two BSD-style notices**:
    - `gopsutil` (WAKAYAMA Shirou, 2014)
    - Go Authors notice for derived `binary.go` code.

- **Dependencies**
  - Not a technical dependency; it is a **compliance dependency** for packaging and redistribution workflows.
  - Ties this vendored subtree to upstream licensing obligations from both `gopsutil` and Go project code.

- **Integration role in repository**
  - Serves as legal metadata for the vendored module under `podman/vendor/...`.
  - Should be carried into release artifacts/source bundles where required by distribution policy.

- **Risks**
  - License omission in source/binary distributions can create compliance exposure.
  - Missing dual attribution (gopsutil + Go-derived file notice) is a specific audit risk.
  - Accidental use of upstream names in product endorsement language could violate terms.

- **Study notes**
  - Treat this file as authoritative for this vendored package’s redistribution conditions.
  - When updating/removing vendor content, re-check whether license text and attributions changed upstream.
  - For SBOM/license scans, mark as BSD-style with embedded third-party attribution notice.

