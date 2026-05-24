# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/manualres/schemata

Source group: `group-030513-6c9a0c26d24d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/manualres/cpus`

- **Purpose**: Test fixture content for a `resctrl` resource group’s CPU assignment file.
- **Observed content**: `000`
- **Important symbols/config**:
  - `000` is the only value; likely intended as a CPU-list style token in this fixture.
- **Dependencies**:
  - Parsed alongside sibling fixture files (`schemata`, `tasks`) by libvirt test logic under `vircaps2xmldata`.
- **Integration role**:
  - Contributes to a synthetic/manual `resctrl` group state used to validate capability/XML conversion behavior.
- **Risks**:
  - Ambiguity/strictness risk: `000` may be interpreted differently than `0` depending on parser normalization.
  - If parser expects canonical CPU list formatting, this can trigger edge-case behavior.
- **Study notes**:
  - Verify in test harness whether CPU values are normalized, string-compared, or range-parsed.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/manualres/schemata`

- **Purpose**: Fixture for cache allocation schema in a manual `resctrl` group.
- **Observed content**: `L3:0=e0000;1=e0000`
- **Important symbols/config**:
  - `L3`: L3 cache resource domain.
  - `0=...;1=...`: two cache IDs/domains configured identically.
  - `e0000`: bitmask-like allocation value (CAT/CDP-style schemata encoding).
- **Dependencies**:
  - Consumed with `cpus`/`tasks` fixture files to emulate a full `resctrl` group.
- **Integration role**:
  - Encodes expected L3 allocation state for tests that map resctrl capabilities/state into libvirt outputs.
- **Risks**:
  - Format-sensitive parsing (`resource:id=mask;id=mask`); delimiter errors would break fixture semantics.
  - Hardware/profile assumptions: this mask width/value may represent a specific cache-way model.
- **Study notes**:
  - Cross-check expected XML output for how multiple L3 IDs and identical masks are represented.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cmt/resctrl/manualres/tasks`

- **Purpose**: Fixture for task membership of the manual `resctrl` group.
- **Observed content**: empty file.
- **Important symbols/config**:
  - No task IDs present.
- **Dependencies**:
  - Used by same test fixture set; emptiness is itself an input condition.
- **Integration role**:
  - Exercises behavior for a valid resource group with no attached tasks.
- **Risks**:
  - Some parsers conflate empty file vs missing file; test intent depends on this distinction.
- **Study notes**:
  - Confirm whether test expects “no tasks” state specifically, and whether newline/EOF handling is significant.

