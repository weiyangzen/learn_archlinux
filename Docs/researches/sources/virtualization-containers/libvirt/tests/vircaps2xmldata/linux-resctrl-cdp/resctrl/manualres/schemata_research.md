# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/manualres/schemata

Source group: `group-030510-844c0eb5b981`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/manualres/cpus`
- **Purpose:** Test fixture payload for a mock `resctrl` resource group (`manualres`) CPU mask state used by `vircaps2xml` tests around Linux resctrl/CDP capability parsing.
- **Important symbols/config:** Single line `000000,00000000,00000000` appears to be a CPU bitmask string in kernel-style hex-mask CSV form (multiple mask words).
- **Dependencies:** Consumed indirectly by libvirt test logic that reads a synthetic `resctrl` filesystem tree; semantics depend on Linux `resctrl` conventions.
- **Integration role:** Helps validate how libvirt handles CPU assignment metadata for a preconfigured/manual resource control group.
- **Risks/edge cases:** Mask width/word count assumptions can be architecture-sensitive; parser bugs may appear if code expects different separators or normalized mask formatting.
- **Study notes:** Compare with sibling fixtures to confirm expected CPU topology size and whether this value is meant to represent “no CPUs” vs sparse assignment.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/manualres/schemata`
- **Purpose:** Defines cache allocation schema fixture for the same `manualres` group, specifically with CDP split between code/data ways.
- **Important symbols/config:**  
  - `L3DATA:0=c0000;1=c0000`  
  - `L3CODE:0=30000;1=30000`  
  These encode per-L3-domain masks (`0`, `1`) for data/code classes.
- **Dependencies:** Relies on Linux `resctrl` schemata format and CDP-enabled interpretation; consumed by libvirt capability/parser tests.
- **Integration role:** Core signal that this fixture represents **CDP mode** (separate `L3DATA` and `L3CODE` entries), likely driving expected XML capability output.
- **Risks/edge cases:** Incorrect parser handling of semicolon-delimited domain assignments or split-class keys (`L3DATA`/`L3CODE`) could silently misreport capabilities.
- **Study notes:** Cross-check expected test output for mask arithmetic/way counts (`c0000` + `30000`) and whether libvirt validates mask overlap/complement rules.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-cdp/resctrl/manualres/tasks`
- **Purpose:** Fixture for task membership list of `manualres`.
- **Important symbols/config:** Empty file (no PIDs/TIDs assigned).
- **Dependencies:** Standard `resctrl` group `tasks` file semantics.
- **Integration role:** Models an existing resource group with no attached tasks, useful for parser paths that must tolerate empties.
- **Risks/edge cases:** Parsers that assume at least one line may fail or mis-handle empty content; newline/EOF handling can be a subtle source of test fragility.
- **Study notes:** Verify whether tests assert absence of tasks explicitly or ignore this file for capability extraction.

