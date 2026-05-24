# Research: sources/multimedia/sof/tools/topology/topology2/include/components/aria/passthrough.conf

Source group: `group-026201-50c69337f9cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/components/aria/param_1.conf`
- **Purpose:** Defines one serialized `aria_config` blob for SOF topology2, generated (not hand-edited) by `tools/tune/aria/sof_aria_blobs.m` on 2024-10-24.
- **Important symbols/configuration:** Uses `Object.Base.data."aria_config"` with a fixed 36-byte payload. The leading bytes `0x53,0x4f,0x46,0x34` read as `"SOF4"` (format/magic marker). The final dword is `0x01,0x00,0x00,0x00`.
- **Dependencies:** Consumed by SOF topology parsing/build flow and whichever Aria DSP component interprets this blob schema.
- **Integration role:** Likely one selectable Aria preset/parameter set in topology includes; paired with sibling files that keep header/body identical but vary trailing selector value.
- **Risks:** Blob is opaque in this file; changing bytes manually risks ABI/schema mismatch with firmware parser. Regeneration script and firmware expectations must stay aligned.
- **Study notes:** Compare against `passthrough.conf`, `param_2.conf`, `param_3.conf`; only last 4 bytes differ, suggesting mode/index switch semantics.

### `sources/multimedia/sof/tools/topology/topology2/include/components/aria/param_2.conf`
- **Purpose:** Provides a second generated `aria_config` blob variant for topology inclusion.
- **Important symbols/configuration:** Same object key and same first 32 bytes as other Aria configs; terminal dword is `0x02,0x00,0x00,0x00`.
- **Dependencies:** Same generator (`sof_aria_blobs.m`) and same SOF/Aria blob consumer path as other variants.
- **Integration role:** Acts as an alternative runtime/static config choice for the same Aria component definition.
- **Risks:** Semantic meaning of value `2` is not documented in-file; misuse can select unintended processing behavior.
- **Study notes:** Treat as data artifact; trace where this specific include file is referenced in topology recipes to map actual behavior.

### `sources/multimedia/sof/tools/topology/topology2/include/components/aria/param_3.conf`
- **Purpose:** Third generated `aria_config` variant.
- **Important symbols/configuration:** Identical structure/header to peers; trailing selector dword is `0x03,0x00,0x00,0x00`.
- **Dependencies:** Same generator and Aria firmware blob decoder contract.
- **Integration role:** Additional selectable config profile in Aria topology assembly.
- **Risks:** No inline schema/version commentary beyond blob header, so maintainers must infer meaning externally; accidental cross-version reuse is possible.
- **Study notes:** Because header bytes remain constant across all four files, behavioral delta is likely intentionally isolated to the last field.

### `sources/multimedia/sof/tools/topology/topology2/include/components/aria/passthrough.conf`
- **Purpose:** Baseline/generated `aria_config` blob likely representing neutral or bypass-like behavior.
- **Important symbols/configuration:** Same `"SOF4"`-prefixed blob format and same body as `param_1..3`; terminal dword is `0x00,0x00,0x00,0x00`.
- **Dependencies:** Same SOF topology object format and Aria consumer.
- **Integration role:** Serves as the zero-index variant, probably used when Aria processing should be effectively pass-through or default state.
- **Risks:** Filename suggests pass-through, but true behavior depends on firmware-side interpretation of selector `0`; name/behavior drift is possible if schema changes.
- **Study notes:** This file plus `param_1..3` look like an enum-like set (`0..3`) generated from tuning tooling; strongest next trace point is Aria component code that maps index to coefficients/algorithm modes.

