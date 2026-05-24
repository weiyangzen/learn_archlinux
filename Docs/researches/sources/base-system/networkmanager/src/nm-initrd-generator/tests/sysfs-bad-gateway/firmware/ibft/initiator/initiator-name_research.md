# Research: sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/initiator/initiator-name

Source group: `group-004111-fe94d5977c79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/nm-initrd-generator/tests/sysfs-bad-gateway/firmware/ibft/initiator/initiator-name`

### Purpose
Test fixture value for the iBFT initiator identity in the `sysfs-bad-gateway` test scenario.  
Content is a single initiator IQN-like string:

- `iqn.pjones6`

### Important symbols / configuration
- **Initiator name string**: `iqn.pjones6`
- File location under `firmware/ibft/initiator/` indicates it is meant to emulate the sysfs iBFT initiator-name node.

### Dependencies
- No code-level dependencies inside this file itself.
- Implicitly depends on the test harness/parser that reads this sysfs fixture tree.

### Integration role
- Participates as input data for `nm-initrd-generator` tests that simulate iBFT firmware-provided network boot metadata.
- In this specific fixture set (`sysfs-bad-gateway`), this value helps keep initiator identity present while other fields (gateway-related) drive the failure/edge behavior.

### Risks
- If parser validation expects stricter IQN formatting than this short value, tests may pass/fail for the wrong reason.
- Fixture fragility: changing this value could accidentally alter coverage from “bad gateway” to “bad initiator name”.

### Study notes
- Verify in related tests whether initiator-name is validated or treated as opaque.
- Compare with other fixture directories to confirm expected canonical IQN format and why this shorter token is used here.

