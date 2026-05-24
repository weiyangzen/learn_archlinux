# Research: sources/virtualization-containers/qemu/linux-headers/COPYING

Source group: `group-036470-a7db4fd39740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/linux-headers/COPYING`

- **Purpose**
  - Declares licensing terms for the imported Linux kernel headers in this subtree.
  - Establishes contribution/license governance for material treated as Linux kernel-derived.

- **Important symbols/configuration**
  - `SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note`
  - References canonical license texts:
    - `LICENSES/preferred/GPL-2.0`
    - `LICENSES/exceptions/Linux-syscall-note`
  - Points to `Documentation/process/license-rules.rst` for additional license applicability.

- **Dependencies**
  - Conceptual/legal dependency on Linux kernel licensing structure and SPDX conventions.
  - No runtime/build dependency; this is compliance metadata.

- **Integration role**
  - Serves as the legal anchor for distributing and consuming the imported kernel headers used by QEMU.
  - Signals that syscall-exception semantics apply, which matters for users including these headers in mixed-license projects.

- **Risks**
  - Misinterpreting “GPL-2.0 only + Linux syscall note” can cause downstream compliance mistakes.
  - Header-level exceptions do not imply blanket exception coverage for non-header kernel code.

- **Study notes**
  - Treat this as authoritative for this imported header set.
  - If redistributing or modifying headers, verify obligations against referenced Linux license docs.

## FILE: `sources/virtualization-containers/qemu/linux-headers/README`

- **Purpose**
  - States provenance/process: headers are auto-imported from Linux and must be updated only via a specific script.

- **Important symbols/configuration**
  - Required update path: `scripts/update-linux-headers.sh`.

- **Dependencies**
  - Process dependency on the update script (outside this snippet) for consistent synchronization/import behavior.

- **Integration role**
  - Enforces a controlled maintenance workflow for kernel header snapshots inside QEMU.
  - Helps avoid manual drift and accidental local edits that break reproducibility.

- **Risks**
  - Manual edits or ad-hoc updates can desynchronize generated/imported content from upstream Linux.
  - Bypassing the script may skip normalization/patching steps expected by the repository.

- **Study notes**
  - Before touching files under `linux-headers/`, inspect `scripts/update-linux-headers.sh` to understand regeneration rules.
  - Expect this directory to be treated as generated/vendor-imported content rather than hand-maintained source.

