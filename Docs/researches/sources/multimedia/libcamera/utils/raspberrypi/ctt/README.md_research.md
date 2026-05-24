# Research: sources/multimedia/libcamera/utils/raspberrypi/ctt/README.md

Source group: `group-025504-530a9ffa8870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/utils/raspberrypi/ctt/README.md`

### Purpose
This README is a relocation notice: it states that Raspberry Pi CTT content is no longer maintained in this in-tree location and has moved to an external GitHub repository.

### Important symbols / configuration
- `SPDX-License-Identifier: BSD-2-Clause` header indicates licensing metadata for this file.
- No code symbols, runtime flags, or configuration keys are defined here.
- Canonical upstream pointers:
  - GitHub: `https://github.com/raspberrypi/ctt`
  - PyPI package: `https://pypi.org/project/rpi-ctt/`

### Dependencies
- Conceptual dependency on external distribution channels:
  - GitHub for source of truth.
  - PyPI for installable Python package (`rpi-ctt`).
- No direct build/runtime dependency declarations in this file itself.

### Integration role
- Acts as a deprecation/migration marker inside `libcamera` tree.
- Guides developers and tooling away from stale in-repo path toward maintained upstream and packaged install path.

### Risks
- Link rot or upstream repo/package changes could make this pointer stale.
- Users expecting local CTT sources may misread this as functional in-tree support.
- Version skew risk: external `rpi-ctt` may evolve independently from any expectations in this repo.

### Study notes
- Treat this directory as informational, not authoritative implementation.
- For source research, continue in upstream `raspberrypi/ctt` repo and PyPI metadata/releases.
- If reproducibility matters, pin exact `rpi-ctt` versions instead of relying on latest package state.

