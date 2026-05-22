# Research: sources/arch-packaging/archinstall/docs/flowcharts/DiskSelectionProcess.drawio

## Purpose
- Source-authoring file for the disk/block-device selection flowchart used in Archinstall docs.
- Encodes editable diagram logic that is exported into the sibling SVG (`BlockDeviceSelection.svg`).

## Important Symbols And Config
- Container format: Draw.io `mxfile` with one `diagram` (`id="C5RBs43oDa-KdzZeNtuy"`, `name="Page-1"`).
- Provenance metadata in header:
- `host="Electron"`, `version="14.5.1"`, modified timestamp `2021-05-02T19:57:46.193Z`.
- Diagram payload format:
- Base64 + raw deflate compressed graph XML (`mxGraphModel`) embedded inside `<diagram>...</diagram>`.
- Key nodes recovered from decoded `mxGraphModel`:
- Process boxes: `Select BlockDevices`, `Select /boot, / and optional mounts`, `Select Root FIlesystem`, `Encrypt Root`, `Mount Partitions`, `Install on /mnt`.
- Decision diamonds: `Empty Selection`, `Multiple BD's`, `Contains Partitions`, `Old /boot has content`, `Wipe /Boot`, `Clear old<br>systemd-boot files`.
- Edge labels: `Yes`, `No`, `Yes / No`; edges use orthogonal routing with shared style palette (`strokeColor=#788AA3`, `fillColor=#B2C9AB`, text `#46495D`).

## Dependencies
- Depends on diagrams.net/draw.io tooling to edit reliably.
- Depends on decompression/parsing support in draw.io ecosystem for round-trip editing.
- Documentation build pipeline depends on exported artifacts (not this raw `.drawio`) for normal viewing.

## Integration Role
- Authoritative editable source for flowchart logic in `docs/flowcharts`.
- Serves as maintenance anchor; SVG appears to be generated from this model and should be regenerated after edits.
- Provides design-time traceability for installer storage decisions without embedding logic in code.

## Risks And Maintenance Notes
- Version skew risk: older draw.io format (`14.5.1`) may be auto-migrated by newer editors, creating noisy diffs.
- Hidden complexity risk: compressed inline diagram data is not human-diff-friendly; semantic changes are hard to review in raw form.
- Drift risk: if only SVG is edited/committed, `.drawio` and exported artifact can diverge.
- Label consistency risk: typos and casing issues (`FIlesystem`) present here can propagate into all exports.

## Study Notes
- This file confirms same decision model as SVG, so repo likely follows source-first workflow: edit `.drawio`, export SVG, commit both.
- Encoded graph explicitly shows routing back/forward among partition checks and boot cleanup, indicating safety-oriented handling of reused disks.
- Dashed relation between `Mount Partitions` and `Install on /mnt` marks contextual phase linkage rather than hard dependency edge.
