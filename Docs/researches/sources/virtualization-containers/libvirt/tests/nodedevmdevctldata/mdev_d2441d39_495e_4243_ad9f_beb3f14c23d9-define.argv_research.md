# Research: sources/virtualization-containers/libvirt/tests/nodedevmdevctldata/mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9-define.argv

Source group: `group-029734-ceb21e8edbaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `mdev_c60cc60c_c60c_c60c_c60c_c60cc60cc60c_update.xml`
- **Purpose:** Expected libvirt node-device XML after an mdev update on a CCW parent device.
- **Important symbols/config:** `driver=name(vfio_ccw_mdev)`, capability `type='mdev'`, mdev type `vfio_ccw-io`, UUID `c60c...`, `parent_addr=0.0.0052`, attrs `add_attr_1/2`, `iommuGroup=4`.
- **Dependencies:** libvirt node device XML formatter/parser; Linux sysfs mdev layout for s390 CCW (`/sys/devices/css0/...`).
- **Integration role:** Golden output fixture to verify mdevctl->libvirt translation includes attrs and parent naming (`css_0_0_0052`).
- **Risks:** Hard-coded `iommuGroup=4` and path shape may be host/topology-specific if reused outside controlled tests.
- **Study notes:** Good reference for how CCW mdev names are normalized (`-` to `_` in `<name>`).

### `mdev_cc000052_9b13_9b13_9b13_cc23009b1326-create.argv`
- **Purpose:** Captures CLI invocation for creating/starting a specific mdev instance.
- **Important symbols/config:** `mdevctl start`, explicit `--parent=0.0.0052`, stdin JSON, fixed UUID.
- **Dependencies:** `mdevctl` binary behavior for `start` with JSON.
- **Integration role:** Command fixture likely replayed by test harness when validating command construction.
- **Risks:** Tight coupling to exact argument order/format if tests do strict string compare.
- **Study notes:** Uses `start` (live creation), not `define` (persistent config only).

### `mdev_cc000052_9b13_9b13_9b13_cc23009b1326-create.json`
- **Purpose:** Input payload for the above `start` operation.
- **Important symbols/config:** `mdev_type=vfio_ccw-io`, `start=manual`.
- **Dependencies:** mdevctl JSON schema for device creation.
- **Integration role:** Verifies libvirt emits minimal valid JSON for CCW mdev creation.
- **Risks:** No attrs; may not cover attribute-handling path.
- **Study notes:** Manual start policy can still be passed during create.

### `mdev_cc000052_9b13_9b13_9b13_cc23009b1326-define.argv`
- **Purpose:** Captures persistent-definition command for same CCW mdev UUID.
- **Important symbols/config:** `mdevctl define`, same parent/uuid/jsonfile pattern.
- **Dependencies:** mdevctl define semantics.
- **Integration role:** Ensures libvirt distinguishes define vs start lifecycle action.
- **Risks:** Same arg-format brittleness as other `.argv` fixtures.
- **Study notes:** Parallel fixture pair (`create`/`define`) is useful for lifecycle comparison.

### `mdev_cc000052_9b13_9b13_9b13_cc23009b1326-define.json`
- **Purpose:** JSON payload for persistent definition of CCW mdev.
- **Important symbols/config:** same as create payload (`vfio_ccw-io`, `manual`).
- **Dependencies:** mdevctl JSON schema.
- **Integration role:** Confirms identical payload can back both define and start commands.
- **Risks:** No persistence-specific fields tested.
- **Study notes:** Highlights that operation mode is in CLI verb, not JSON.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-create.argv`
- **Purpose:** Command fixture for creating Intel GVT-g mdev on PCI GPU parent.
- **Important symbols/config:** `--parent=0000:00:02.0`, explicit UUID, stdin JSON.
- **Dependencies:** mdevctl; host supporting i915 GVT-g type names.
- **Integration role:** Covers PCI parent-address flow vs CCW flow.
- **Risks:** GVT-g naming is legacy-sensitive across kernel/driver generations.
- **Study notes:** Useful contrast with CCW/AP matrix parent encodings elsewhere.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-create.json`
- **Purpose:** Creation payload for the d069... device.
- **Important symbols/config:** `mdev_type=i915-GVTg_V5_8`, `start=manual`.
- **Dependencies:** mdevctl accepts i915 type string.
- **Integration role:** Baseline GPU mdev JSON fixture.
- **Risks:** Assumes type exists; environment mismatch could break live execution tests.
- **Study notes:** Minimal payload, no attrs.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-define.argv`
- **Purpose:** Persistent define command for same GPU mdev.
- **Important symbols/config:** `mdevctl define`, parent + uuid + stdin json.
- **Dependencies:** mdevctl define command.
- **Integration role:** Lifecycle coverage for defined-vs-live states.
- **Risks:** Same fixture strictness issues on whitespace/line continuation.
- **Study notes:** Mirrors create command except verb.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-define.json`
- **Purpose:** Definition payload for GPU mdev.
- **Important symbols/config:** `i915-GVTg_V5_8`, `manual`.
- **Dependencies:** mdevctl JSON parser.
- **Integration role:** Expected stdin body for `define`.
- **Risks:** No attrs/advanced keys exercised.
- **Study notes:** Redundant-by-design with create payload.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-start.argv`
- **Purpose:** Start existing mdev by UUID only.
- **Important symbols/config:** `mdevctl start --uuid=...` (no parent/jsonfile).
- **Dependencies:** Existing defined device state in mdevctl DB.
- **Integration role:** Tests start-from-definition path.
- **Risks:** Implicit precondition (device defined) can cause ordering-dependent failures.
- **Study notes:** Distinct from create/start-with-json path.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-stop.argv`
- **Purpose:** Stop running mdev instance.
- **Important symbols/config:** `mdevctl stop --uuid=...`.
- **Dependencies:** Running instance with matching UUID.
- **Integration role:** Completes lifecycle command coverage.
- **Risks:** State-sensitive; stopping non-running devices may differ by mdevctl version.
- **Study notes:** Pairs naturally with `start.argv`.

### `mdev_d069d019_36ea_4111_8f0a_8c9a70e21366-undefine.argv`
- **Purpose:** Remove persistent definition.
- **Important symbols/config:** `mdevctl undefine --uuid=...`.
- **Dependencies:** mdevctl definition store.
- **Integration role:** Validates cleanup/deletion command generation.
- **Risks:** Behavior may differ if instance still live.
- **Study notes:** Often final step in lifecycle teardown tests.

### `mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9-create.argv`
- **Purpose:** Create/start mdev without explicit UUID (auto-generated case).
- **Important symbols/config:** `mdevctl start`, parent + stdin JSON, **no `--uuid`**.
- **Dependencies:** mdevctl auto-UUID assignment behavior.
- **Integration role:** Tests libvirt support for creation where UUID comes from tool output/state.
- **Risks:** Requires harness logic to capture generated UUID deterministically.
- **Study notes:** Important edge path for API callers omitting UUID.

### `mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9-create.json`
- **Purpose:** Payload for auto-UUID create with multiple attrs.
- **Important symbols/config:** `mdev_type=i915-GVTg_V5_8`, `start=manual`, attrs list with two key/value objects.
- **Dependencies:** mdevctl attr array parsing and pass-through.
- **Integration role:** Exercises multi-attribute serialization path.
- **Risks:** Attribute names are synthetic; not validating real vendor attribute vocab.
- **Study notes:** Demonstrates attrs represented as array of one-key maps.

### `mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9-define.argv`
- **Purpose:** Define persistent mdev without explicit UUID.
- **Important symbols/config:** `mdevctl define` with parent/jsonfile only.
- **Dependencies:** mdevctl behavior for implicit UUID on define.
- **Integration role:** Complements create-no-uuid path for persistent definitions.
- **Risks:** UUID generation/lookup can complicate expected-output matching.
- **Study notes:** Useful for testing returned metadata extraction.

### `mdev_d2441d39_495e_4243_ad9f_beb3f14c23d9-define.json`
- **Purpose:** JSON payload for no-UUID define case.
- **Important symbols/config:** Same multi-attr payload as create.
- **Dependencies:** mdevctl schema.
- **Integration role:** Ensures consistent JSON body across verbs.
- **Risks:** Same synthetic-attr caveat.
- **Study notes:** Reinforces that attrs are test-data-focused, not device-realistic.

### `mdev_fedc4916_1ca8_49ac_b176_871d16c13076-create.argv`
- **Purpose:** Create/start mdev without UUID, single-attr variant.
- **Important symbols/config:** `start`, parent, stdin JSON, no uuid.
- **Dependencies:** mdevctl auto UUID + attr parsing.
- **Integration role:** Additional fixture for one-attribute path.
- **Risks:** Overlaps with d244 fixture; potential maintenance duplication.
- **Study notes:** Likely validates cardinality handling (one attr vs many).

### `mdev_fedc4916_1ca8_49ac_b176_871d16c13076-create.json`
- **Purpose:** One-attr create payload.
- **Important symbols/config:** `i915-GVTg_V5_8`, `manual`, attrs `[{"example-attribute":"attribute-value"}]`.
- **Dependencies:** mdevctl JSON attr handling.
- **Integration role:** Tests single attribute serialization.
- **Risks:** Synthetic attribute key/value, not hardware-validated.
- **Study notes:** Minimal attr-bearing payload.

### `mdev_fedc4916_1ca8_49ac_b176_871d16c13076-define.argv`
- **Purpose:** Define no-UUID, one-attr mdev.
- **Important symbols/config:** `mdevctl define --parent ... --jsonfile=/dev/stdin`.
- **Dependencies:** mdevctl persistent define flow.
- **Integration role:** Persistent analogue to prior create fixture.
- **Risks:** Same implicit-UUID complexity.
- **Study notes:** Reuses same payload schema as create.

### `mdev_fedc4916_1ca8_49ac_b176_871d16c13076-define.json`
- **Purpose:** Definition payload with one attr.
- **Important symbols/config:** `mdev_type`, `start`, one attr map.
- **Dependencies:** mdevctl JSON parser.
- **Integration role:** Confirms define accepts same attr format.
- **Risks:** Limited semantic validation of attr contents.
- **Study notes:** Good compact fixture for attr-presence checks.

### `mdevctl-autostart.argv`
- **Purpose:** Sequence to toggle autostart mode for a defined mdev.
- **Important symbols/config:** `mdevctl modify --uuid ... --auto` then `--manual`.
- **Dependencies:** mdevctl modify semantics and stored definition.
- **Integration role:** Tests state transition and command generation for start policy changes.
- **Risks:** Ordering-sensitive; second command assumes first succeeded.
- **Study notes:** Multi-command fixture (not single invocation) indicates scenario testing.

### `mdevctl-list-defined.argv`
- **Purpose:** Command fixture for enumerating defined mdevs in JSON.
- **Important symbols/config:** `mdevctl list --dumpjson --defined`.
- **Dependencies:** mdevctl list output format.
- **Integration role:** Input command for parser tests transforming mdevctl JSON to libvirt XML devices.
- **Risks:** Output schema drift in mdevctl would directly impact parser tests.
- **Study notes:** Central entrypoint for list-conversion fixtures.

### `mdevctl-list-empty-array.json`
- **Purpose:** Simulated `list --dumpjson --defined` output with no devices (`[]`).
- **Important symbols/config:** JSON empty array.
- **Dependencies:** libvirt list-output parser.
- **Integration role:** Verifies parser handles valid-but-empty dataset.
- **Risks:** Distinct from empty string case; both must be handled separately.
- **Study notes:** Represents clean “no definitions” condition.

### `mdevctl-list-empty-array.out.xml`
- **Purpose:** Expected XML output corresponding to empty-array JSON input.
- **Important symbols/config:** empty file (no `<device>` entries).
- **Dependencies:** comparison harness for expected output.
- **Integration role:** Golden output for no-device scenario.
- **Risks:** Empty-file vs newline handling can cause false diffs in strict tests.
- **Study notes:** Confirms parser should emit nothing, not wrapper tags.

### `mdevctl-list-empty.json`
- **Purpose:** Simulated completely empty command output.
- **Important symbols/config:** empty content (not `[]`).
- **Dependencies:** parser robustness to blank stdout.
- **Integration role:** Negative/edge test input distinct from syntactically valid empty JSON.
- **Risks:** Could be interpreted as parse error or no-op depending on implementation.
- **Study notes:** Important for error-handling path coverage.

### `mdevctl-list-empty.out.xml`
- **Purpose:** Expected XML output for empty-input case.
- **Important symbols/config:** empty file.
- **Dependencies:** harness expectations for empty/invalid-ish input handling.
- **Integration role:** Defines current behavior contract (likely “produce no devices”).
- **Risks:** If parser behavior changes to explicit error, this fixture must be updated.
- **Study notes:** Compare against empty-array case to infer intended tolerance.

### `mdevctl-list-multiple.json`
- **Purpose:** Rich simulated list output with multiple parents and device types.
- **Important symbols/config:** parents `0000:00:02.0`, `matrix`, `0.0.0052`; mixed mdev types (`i915`, `vfio_ap-passthrough`, `vfio_ccw-io`); varied `start`; attrs present/empty.
- **Dependencies:** mdevctl JSON nested structure parser.
- **Integration role:** Primary fixture for multi-device, multi-bus translation logic.
- **Risks:** Complex nested schema increases parser fragility; attr ordering may matter in strict compares.
- **Study notes:** Excellent reference for cross-architecture parent addressing and repeated attr keys.

### `mdevctl-list-multiple.out.xml`
- **Purpose:** Expected libvirt XML expansion of the multi-device JSON list.
- **Important symbols/config:** one `<device>` per mdev; normalized names/parents (`pci_...`, `ap_matrix`, `css_...`); `<attr>` emission; default `iommuGroup number='0'`.
- **Dependencies:** libvirt formatting conventions for node device names and parent aliases.
- **Integration role:** Golden output validating full JSON->XML conversion behavior.
- **Risks:** Assumes deterministic device ordering and default IOMMU group behavior.
- **Study notes:** Captures key normalization rules: UUID/parent transformed into canonical `<name>` tokens.

### `mdevctl-modify.argv`
- **Purpose:** Command sequence testing different modify scopes for same CCW mdev.
- **Important symbols/config:** four `mdevctl modify` calls with combinations of `--defined`, `--live`, and both; common parent/uuid/jsonfile.
- **Dependencies:** mdevctl modify semantics for runtime vs persistent config.
- **Integration role:** Scenario fixture for update pathways and flag-combination handling.
- **Risks:** Duplicate `--live` call suggests intentional state transition test; fragile if prior state assumptions change.
- **Study notes:** Encodes matrix of scope modes rather than single operation.

### `mdevctl-modify.json`
- **Purpose:** JSON stdin payloads aligned line-by-line with `mdevctl-modify.argv` commands.
- **Important symbols/config:** alternates between base payload and payload including attrs `add_attr_1/2`.
- **Dependencies:** harness that maps each command to corresponding JSON line.
- **Integration role:** Drives update tests for adding/removing attrs across live/defined scopes.
- **Risks:** Implicit positional coupling to `.argv` lines is easy to break during edits.
- **Study notes:** Demonstrates incremental config mutation pattern used in tests.

