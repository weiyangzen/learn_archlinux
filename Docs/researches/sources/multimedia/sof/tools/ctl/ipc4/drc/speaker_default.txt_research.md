# Research: sources/multimedia/sof/tools/ctl/ipc4/drc/speaker_default.txt

Source group: `group-026142-7e0214a99311`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/ctl/ipc4/drc/passthrough.txt`

**Purpose**
- Single-line IPC4 DRC control payload (37 comma-separated integers) for a “passthrough” dynamic range profile.
- Likely used by SOF control tooling to program a DRC module with minimal/neutral processing.

**Important symbols/configuration**
- Entire file is raw numeric config; no inline labels.
- Field count and ordering are critical (parser likely positional).
- Compared with `speaker_default.txt`, this variant has `... ,0,3892314112,...` where speaker profile has `...,1,3791650816,...`; this `0/1` switch is a strong candidate for an enable/mode flag.
- Several large values exceed signed 32-bit positive range (e.g. `3892314112`, `4285175934`), indicating unsigned/fixed-point encoding.

**Dependencies**
- SOF IPC4 control path (`tools/ctl/ipc4/...`) that reads these presets and writes parameters to firmware DSP modules.
- Assumes matching ABI/structure definition in SOF firmware/userspace tooling.

**Integration role**
- Preset artifact for repeatable DRC parameter loading in test/deployment flows.
- Acts as a baseline profile to disable or flatten DRC behavior without changing code.

**Risks**
- No schema/comments in file: easy to mis-edit a field and silently change behavior.
- Fixed-point/unsigned interpretation mistakes can produce severe gain/limiter errors.
- Tight coupling to firmware struct layout; ABI drift can invalidate payload.

**Study notes**
- Keep a field index map while reviewing (1..37).
- Validate against the corresponding IPC4 DRC struct definition before modifying any value.
- Diff against `speaker_default.txt` to isolate semantically meaningful fields.

---

## `sources/multimedia/sof/tools/ctl/ipc4/drc/speaker_default.txt`

**Purpose**
- Single-line IPC4 DRC control payload (37 integers) for the default speaker tuning profile.
- Intended to apply active loudspeaker-safe compression/limiting behavior.

**Important symbols/configuration**
- Same positional layout as `passthrough.txt`, enabling direct field-by-field comparison.
- Key deltas vs passthrough include `...,1,3791650816,335544320,167772160,...` and multiple mid-sequence coefficient changes, suggesting different thresholds/ratios/attack-release/gain terms.
- Tail fields are identical across both presets (e.g. `...,7456540,4286019447,2062296,5,4423680,294359,2477728,622039,46513`), implying shared timing/scaling or structural constants.

**Dependencies**
- Same SOF IPC4 control tooling and firmware-side DRC parameter ABI as above.
- Consumed as data-only preset; correctness depends on external parser/loader.

**Integration role**
- Default runtime speaker protection/tuning preset for DRC module initialization.
- Serves as the practical production profile, with passthrough as comparison/debug baseline.

**Risks**
- Opaque numeric format makes review/audit difficult.
- Wrong profile selection in deployment could either over-compress audio or remove protection.
- Firmware/tool version mismatch can remap meanings of positional fields.

**Study notes**
- Treat as authoritative tuned data; prefer editing via generated tools/scripts if available.
- Build a small decoder/helper to label each index by struct field name for safer maintenance.
- When testing, pair config changes with objective audio checks (headroom, pumping, clipping).

