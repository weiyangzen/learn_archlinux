# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0

Source group: `group-028833-25f2d5933193`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/COPYING.md`

- **Purpose**
  - Repository-level license map for `filepath-securejoin`, declaring dual licensing context: `BSD-3-Clause AND MPL-2.0`.
  - Explains that **per-file header comments are authoritative** if there is any conflict.
  - Documents why this file exists: workaround for pkg.go.dev license detection limitation (Go issue `go75067`).

- **Important symbols / configuration**
  - SPDX expression: `BSD-3-Clause AND MPL-2.0`.
  - Explicit BSD-covered paths: `doc.go`, `join*.go`, `vfs.go`, `internal/consts/*.go`, selected `pathrs-lite/internal/...`.
  - Default rule: all other files are MPL-2.0 unless marked otherwise.

- **Dependencies**
  - References local license texts: `LICENSE.BSD`, `LICENSE.MPL-2.0`.
  - References external issue tracker: `https://go.dev/issue/75067`.

- **Integration role**
  - Acts as compliance metadata for vendored third-party code inside containerd.
  - Helps distro/release tooling decide which notices must ship with binaries/source.

- **Risks**
  - Misreading SPDX `AND` as a blanket requirement for all files can cause over/under-compliance; file-level headers must be checked.
  - If vendoring updates files without preserving headers, license attribution can become ambiguous.

- **Study notes**
  - Treat this as a routing document, not the final authority.
  - For audits, build a per-file license inventory from file headers first, then reconcile with this map.

---

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/LICENSE.BSD`

- **Purpose**
  - Canonical BSD-3-Clause text used by the subset of files identified in `COPYING.md`.

- **Important symbols / configuration**
  - Core BSD conditions: retain copyright/notice/disclaimer in source and binary distributions.
  - Non-endorsement clause (no contributor name usage for promotion without permission).
  - Warranty/liability disclaimer (`AS IS`).

- **Dependencies**
  - No code/runtime dependency; legal dependency for redistribution workflows.

- **Integration role**
  - Notice file consumed by packaging/legal review pipelines for vendored dependency shipment.

- **Risks**
  - Missing this notice in redistributed artifacts can violate BSD conditions.
  - Contributor-name endorsement misuse is a specific policy pitfall.

- **Study notes**
  - In this repo, BSD obligations apply only to designated files, not necessarily entire vendored tree.

---

### `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/LICENSE.MPL-2.0`

- **Purpose**
  - Full Mozilla Public License 2.0 text governing the non-BSD-marked files in this vendored project.

- **Important symbols / configuration**
  - File-level copyleft model: modifications to covered files stay under MPL-2.0 when distributed.
  - Patent grant plus patent-litigation termination clause (Section 5.2).
  - Larger Work compatibility and Secondary License handling (Section 3.3 / 10.4).
  - Notice-preservation requirement (Section 3.4).

- **Dependencies**
  - Paired with per-file MPL headers and the scope rules in `COPYING.md`.

- **Integration role**
  - Defines obligations for modifying and redistributing MPL-covered vendored files in containerd distributions.

- **Risks**
  - Failing to publish/offer source for distributed modified MPL-covered files.
  - Stripping license notices from source form.
  - Patent-claim actions can terminate granted rights.

- **Study notes**
  - Focus on MPL’s **file-scoped** reciprocity: combining with proprietary code is possible if MPL file obligations are met.
  - For compliance automation, track modified MPL files separately from unmodified vendored files.

