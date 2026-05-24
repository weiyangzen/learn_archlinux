# Research: sources/multimedia/wireplumber/tests/scripts/scripts/17-test-linking-defined-device-node-target-object-int-metadata-capture.lua

Source group: `group-026396-1b0be3fed655`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/wireplumber/tests/scripts/scripts/00-test-default-nodes-initial-metadata-update.lua`
- **Purpose:** Verifies default-node restoration on boot/reload: after manually setting `default.configured.*` metadata keys, restarting `script:metadata.lua` should repopulate default metadata consistently.
- **Key symbols/config:** `expected_values_table` (bidirectional map of keys↔node names), `device_match_count`, hooks `node/test-default-nodes` and `test-default-nodes/metadata-added`, `Script.async_activation = true`.
- **Dependencies:** `test-utils` (`createDeviceNode`, `default_metadata:set`, `restartPlugin`), WirePlumber event system (`SimpleEventHook`, `EventInterest`, `Constraint`), JSON helpers.
- **Integration role:** Exercises interaction between default-node hooks and metadata lifecycle (`metadata-added` after plugin restart), validating persistence behavior across reload.
- **Risks/study notes:** Counter reuse across phases is brittle; success condition checks count `== 3` while table has 6 entries (intentional partial validation but easy to misread). Good file to trace default metadata contract and ordering guarantees.

### `sources/multimedia/wireplumber/tests/scripts/scripts/00-test-linking-non-default-device-node.lua`
- **Purpose:** Confirms a playback stream links to a non-default sink when that is the available/selected target path in test setup.
- **Key symbols/config:** Creates `nondefault-device-node` (`Audio/Sink`), triggers stream creation from `session-item-added` hook, validates on `select-target`.
- **Dependencies:** `linking-utils` (`unwrap_select_target_event`, `lookupLink`), `test-utils` (`createDeviceNode`, `linkablesReady`, `createStreamNode`), `Feature.SessionItem.ACTIVE`.
- **Integration role:** Tests link-target selection pipeline and active-link creation state for non-default routing.
- **Risks/study notes:** Relies on event timing (`linkablesReady`); if target selection emits multiple events, assertions may execute repeatedly.

### `sources/multimedia/wireplumber/tests/scripts/scripts/01-test-linking-non-default-device-node-capture.lua`
- **Purpose:** Capture-direction counterpart of previous test; validates stream source linking to non-default `Audio/Source`.
- **Key symbols/config:** `createStreamNode("capture")`, assert target `node.name == "nondefault-device-node"`.
- **Dependencies:** Same utility stack as playback variant.
- **Integration role:** Ensures capture path uses same target-selection semantics as playback.
- **Risks/study notes:** Same async/race sensitivity; useful pairwise comparison with playback to confirm direction-neutral logic.

### `sources/multimedia/wireplumber/tests/scripts/scripts/02-test-linking-default-device-node.lua`
- **Purpose:** Confirms playback stream prefers configured default sink among multiple sinks.
- **Key symbols/config:** Nodes `nondefault-device-node` + `default-device-node`; asserts selected target is default and equals `pu.findDefaultLinkable(si)`.
- **Dependencies:** `linking-utils` default lookup helper + link validation, `test-utils`.
- **Integration role:** Validates default-node resolution path, not only link creation.
- **Risks/study notes:** Assumes test-utils marks `default-device-node` as default by convention; that behavior should be checked in helper implementation.

### `sources/multimedia/wireplumber/tests/scripts/scripts/03-test-linking-default-device-node-capture.lua`
- **Purpose:** Capture-direction test for default-device precedence.
- **Key symbols/config:** `Audio/Source` devices, `createStreamNode("capture")`, `findDefaultLinkable` equality assertion.
- **Dependencies:** Same as file 02.
- **Integration role:** Confirms default-source selection for capture streams.
- **Risks/study notes:** Same assumptions about default assignment in helpers; validates both link target and active feature state.

### `sources/multimedia/wireplumber/tests/scripts/scripts/04-test-linking-defined-device-node-target-object-string.lua`
- **Purpose:** Tests explicit target override using `target.object` as **string** (object serial string) for playback.
- **Key symbols/config:** Stream props include `["target.object"] = tu.lnkbls["defined-device-node"].properties["object.serial"]`.
- **Dependencies:** `tu.lnkbls` object registry, linking hooks/assertions.
- **Integration role:** Verifies explicit property-based routing supersedes default/non-default ambiguity.
- **Risks/study notes:** Type handling is central; this case validates string form only.

### `sources/multimedia/wireplumber/tests/scripts/scripts/05-test-linking-defined-device-node-target-object-int.lua`
- **Purpose:** Same override as file 04, but with `target.object` as **integer**.
- **Key symbols/config:** `tonumber(...)` conversion before passing stream props.
- **Dependencies:** Same as file 04.
- **Integration role:** Covers parser/coercion path for numeric target identifiers.
- **Risks/study notes:** Distinguishes string-vs-int acceptance; critical for clients that emit numeric IDs.

### `sources/multimedia/wireplumber/tests/scripts/scripts/06-test-linking-defined-device-node-target-object-name.lua`
- **Purpose:** Tests `target.object` set to node name-like value (`properties["node.name"]`) for playback.
- **Key symbols/config:** `["target.object"] = ...["node.name"]`.
- **Dependencies:** Same utility modules.
- **Integration role:** Adds compatibility coverage for name-based object targeting.
- **Risks/study notes:** Semantics can be ambiguous (`target.object` usually implies serial/object identity); this test documents accepted flexibility.

### `sources/multimedia/wireplumber/tests/scripts/scripts/07-test-linking-defined-device-node-target-object-string-capture.lua`
- **Purpose:** Capture counterpart of file 04 (`target.object` string serial).
- **Key symbols/config:** `Audio/Source`, `createStreamNode("capture", props)`.
- **Dependencies:** Same helper stack.
- **Integration role:** Ensures explicit string-based target object works in capture path.
- **Risks/study notes:** Comment says “node name” but value used is `object.serial`; note minor comment/code mismatch.

### `sources/multimedia/wireplumber/tests/scripts/scripts/08-test-linking-defined-device-node-target-object-int-capture.lua`
- **Purpose:** Capture counterpart for integer `target.object`.
- **Key symbols/config:** `tonumber(object.serial)` in props.
- **Dependencies:** Same as related target-object tests.
- **Integration role:** Confirms numeric target handling for capture streams.
- **Risks/study notes:** Header comment says string, code uses int; another comment drift to keep in mind.

### `sources/multimedia/wireplumber/tests/scripts/scripts/09-test-linking-defined-device-node-target-object-name-capture.lua`
- **Purpose:** Capture test for name-based `target.object`.
- **Key symbols/config:** props from `defined-device-node` `node.name`.
- **Dependencies:** Same utility modules.
- **Integration role:** Completes capture matrix for object target representation variants (string/int/name).
- **Risks/study notes:** Same ambiguity about whether `target.object` should accept names by design or compatibility.

### `sources/multimedia/wireplumber/tests/scripts/scripts/10-test-linking-defined-device-node-node-target.lua`
- **Purpose:** Tests explicit routing via `node.target` property (playback).
- **Key symbols/config:** `["node.target"] = ...["node.id"]` (string form noted in comment).
- **Dependencies:** `test-utils` linkable registry, `linking-utils` selection parsing.
- **Integration role:** Validates alternate explicit-target key (`node.target`) separate from `target.object`.
- **Risks/study notes:** Difference between `node.id` and `object.serial` is important; this test isolates node-id-based routing behavior.

### `sources/multimedia/wireplumber/tests/scripts/scripts/11-test-linking-defined-device-node-node-target-capture.lua`
- **Purpose:** Capture counterpart of `node.target` explicit routing.
- **Key symbols/config:** `Audio/Source` devices, `createStreamNode("capture", { node.target = node.id })`.
- **Dependencies:** Same as file 10.
- **Integration role:** Confirms `node.target` works for capture streams too.
- **Risks/study notes:** Same type/ID domain caveat (`node.id` vs object identity).

### `sources/multimedia/wireplumber/tests/scripts/scripts/12-test-linking-defined-device-node-target-node-metadata.lua`
- **Purpose:** Verifies metadata-driven explicit target via default metadata key `target.node` (playback).
- **Key symbols/config:** Uses `tu.setTargetInMetadata("target.node", "defined-device-node", "node.id")`; has two similarly named hooks to set metadata when linkables are ready.
- **Dependencies:** Metadata helper in `test-utils`, link selection pipeline in `linking-utils`.
- **Integration role:** Tests dynamic policy override through metadata after stream/linkable creation lifecycle.
- **Risks/study notes:** Duplicate hook names and duplicate metadata-setting paths can hide ordering bugs; success condition accepts eventual match (not first selection).

### `sources/multimedia/wireplumber/tests/scripts/scripts/13-test-linking-defined-device-node-target-node-metadata-capture.lua`
- **Purpose:** Capture-direction metadata `target.node` override test.
- **Key symbols/config:** Stream created as capture, metadata set when stream linkable exists.
- **Dependencies:** Same as file 12.
- **Integration role:** Ensures metadata-based node targeting applies uniformly to capture.
- **Risks/study notes:** Relies on precise event sequencing (`stream-node` existence before metadata write).

### `sources/multimedia/wireplumber/tests/scripts/scripts/14-test-linking-defined-device-node-target-object-metadata.lua`
- **Purpose:** Playback test for metadata-driven `target.object` override.
- **Key symbols/config:** `setTargetInMetadata("target.object", "defined-device-node", "object.serial")`.
- **Dependencies:** `test-utils` metadata setter, `linking-utils` assertions.
- **Integration role:** Distinguishes metadata `target.object` path from property-set `target.object` path.
- **Risks/study notes:** Eventual-target check (`if target is defined-device-node then finish`) tolerates transient non-target selections.

### `sources/multimedia/wireplumber/tests/scripts/scripts/15-test-linking-defined-device-node-target-object-metadata-capture.lua`
- **Purpose:** Capture counterpart for metadata `target.object` override.
- **Key symbols/config:** `Audio/Source`, metadata update after stream creation.
- **Dependencies:** Same as file 14.
- **Integration role:** Confirms metadata object-target logic in capture direction.
- **Risks/study notes:** Same asynchronous sensitivity and eventual-consistency acceptance.

### `sources/multimedia/wireplumber/tests/scripts/scripts/16-test-linking-defined-device-node-target-object-int-metadata.lua`
- **Purpose:** Priority test: both stream property target and metadata target are set; metadata target must win (playback).
- **Key symbols/config:** Stream props point to `defined-device-node-in-props`; metadata later points to `defined-device-node-in-metadata`; asserts final target is metadata one.
- **Dependencies:** `test-utils` for both stream creation and metadata mutation, `linking-utils` for selection/link checks.
- **Integration role:** Encodes precedence rule between per-node properties and global/default metadata policy.
- **Risks/study notes:** Core policy-ordering regression guard; depends on metadata write timing relative to target selection.

### `sources/multimedia/wireplumber/tests/scripts/scripts/17-test-linking-defined-device-node-target-object-int-metadata-capture.lua`
- **Purpose:** Capture counterpart of precedence test in file 16.
- **Key symbols/config:** Same dual-target setup, but `createStreamNode("capture", props)` and strict assert on metadata-selected node.
- **Dependencies:** Same as file 16.
- **Integration role:** Confirms precedence rule is direction-agnostic.
- **Risks/study notes:** Strong assertion makes this a high-signal test for policy ordering regressions in capture path.

