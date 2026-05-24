# Research: sources/desktop/libkscreen/autotests/configs/singleOutputWithoutPreferred.json

Source group: `group-011468-b875790df97b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/autotests/configs/default.json`
- **Purpose:** Comprehensive multi-output fixture for “realistic messy desktop state” testing (mixed connected/disconnected, enabled/disabled, primary selection, clone metadata, EDID presence).
- **Important symbols/config:** `screen.maxActiveOutputsCount=3`, `screen.currentSize=3600x1080`; outputs `66..71`; active outputs are mainly `VGA1` and `DP2` (primary), while `eDP1` is connected but disabled; `DP2.clones=[71]`; mixed `type` integers (`0`, `7`); mode IDs are strings.
- **Dependencies:** JSON deserializer plus output/mode/screen validation logic; geometry composition (`pos`, `currentSize`), mode lookup by `currentModeId`, clone handling, EDID parsing path.
- **Integration role:** Baseline “default topology” fixture likely used by multiple autotests as a broad compatibility sample.
- **Risks:** Inconsistent typing across fields/files (string mode IDs, numeric output types), clone target points to a disconnected output, sparse/missing `edid` on most outputs, non-ASCII manufacturer name can expose encoding assumptions.
- **Study notes:** Good file to trace end-to-end normalization rules (type coercion, active-output filtering, virtual screen size recomputation).

## `sources/desktop/libkscreen/autotests/configs/multipleclone.json`
- **Purpose:** Focused clone/mirroring scenario with two connected+enabled outputs.
- **Important symbols/config:** `LVDS1.clones=[2]`; both outputs run `currentModeId=2` (`1024x768`) and `preferredModes=[2]`; `screen.currentSize=1024x768` despite second output `pos.x=1280`, indicating clone semantics dominate layout.
- **Dependencies:** Clone graph logic, mode compatibility checks between cloned outputs, active-output limit (`maxActiveOutputsCount=2`).
- **Integration role:** Regression guard for mirrored-output behavior and screen-size calculation under clone mode.
- **Risks:** Mixed schema style vs other fixtures (`type` as strings; numeric mode IDs) can break strict parsers.
- **Study notes:** Compare with `multipleoutput.json` to isolate clone vs extend behavior in layout computation.

## `sources/desktop/libkscreen/autotests/configs/multipleoutput.json`
- **Purpose:** Extended desktop fixture (non-clone) with two active outputs and asymmetric settings.
- **Important symbols/config:** Two enabled outputs side-by-side (`LVDS1` at `0,0`, `HDMI1` at `1280,0`); `HDMI1.scale=1.4`; `screen.currentSize=3200x1880`; `LVDS1.currentModeId=3` but `preferredModes=[2]` (intentional divergence).
- **Dependencies:** Multi-monitor compositor geometry path, per-output scaling handling, current-vs-preferred mode resolution.
- **Integration role:** Exercises advanced layout/state serialization beyond trivial single-display cases.
- **Risks:** Scale + size math can reveal rounding/coordinate bugs; preferred/current mismatch may expose wrong auto-selection assumptions.
- **Study notes:** Use to verify whether tests prioritize `currentModeId` over preferred modes during restore/apply.

## `sources/desktop/libkscreen/autotests/configs/singleOutputWithoutPreferred.json`
- **Purpose:** Single-output case where no preferred mode is declared.
- **Important symbols/config:** One enabled primary `LVDS1`; `currentModeId=3`; `preferredModes=[]`; `screen.currentSize=1280x800`.
- **Dependencies:** Fallback mode selection logic when preferred list is empty.
- **Integration role:** Negative/edge fixture for robustness of mode choice defaults.
- **Risks:** Code assuming non-empty preferred list may crash or pick wrong mode.
- **Study notes:** Pair with `singleoutput.json` to identify exact fallback branch behavior.

## `sources/desktop/libkscreen/autotests/configs/singleoutput.json`
- **Purpose:** Canonical “healthy” single-display fixture.
- **Important symbols/config:** One connected/enabled primary output; explicit `size=1280x800`; `currentModeId=3`; `preferredModes=[3]`.
- **Dependencies:** Standard parser path for minimal valid config.
- **Integration role:** Control sample for baseline expectations and serialization round-trips.
- **Risks:** Few; mainly useful as a known-good reference against broken/edge fixtures.
- **Study notes:** Use as baseline snapshot when diffing behavior of other fixtures.

## `sources/desktop/libkscreen/autotests/configs/singleoutputBroken.json`
- **Purpose:** Intentionally invalid/suspicious single-output data to test validation and recovery.
- **Important symbols/config:** Contains absurd mode `128000x80000` (`id=3`); plausible mode is `id=42` and also preferred (`preferredModes=[42]`); no `currentModeId` field present.
- **Dependencies:** Sanity checks for mode dimensions, missing-field handling, preferred-mode fallback.
- **Integration role:** Error-path fixture for rejecting/repairing malformed mode tables.
- **Risks:** Potential integer overflow or memory issues if giant dimensions are not bounded; missing `currentModeId` can trigger null/invalid access.
- **Study notes:** Critical for auditing guardrails around max mode size and selection fallback order.

## `sources/desktop/libkscreen/autotests/configs/tooManyOutputs.json`
- **Purpose:** Capacity-limit violation case.
- **Important symbols/config:** `screen.maxActiveOutputsCount=1` while two outputs are both connected+enabled.
- **Dependencies:** Policy enforcement for max concurrently active outputs.
- **Integration role:** Ensures config application detects/resolves over-subscription (disable one, reject config, or raise error per policy).
- **Risks:** Undefined conflict resolution can produce nondeterministic primary/secondary selection.
- **Study notes:** Check test assertions for deterministic tie-break rules (primary priority, connector order, or ID order).

