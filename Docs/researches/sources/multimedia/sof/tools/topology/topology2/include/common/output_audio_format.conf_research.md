# Research: sources/multimedia/sof/tools/topology/topology2/include/common/output_audio_format.conf

Source group: `group-026199-b812857d2cf8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/common/common_definitions.conf`
- Purpose: Central constant registry for topology2 classes (channel layouts/maps, sample types, copier/link classes, feature defaults, blob versions).
- Important symbols/configuration: `CHANNEL_CONFIG_*`, `CHANNEL_MAP_*`, `SAMPLE_TYPE_*`, link class enums (`HDA_*`, `I2S_*`, `ALH_*`, `IPC_*`, etc.), `DEEPBUFFER_FW_DMA_MS=100`, multiple feature flags defaulting to `false`.
- Dependencies: Referenced by other `.conf` classes through `$...` macro substitution (notably audio format classes).
- Integration role: Provides shared ABI-facing numeric values so generated topology tokens stay consistent across components.
- Risks: Enum drift can silently break ABI compatibility; typo-like symbol `I2S_MULTILINKI_NPUT_CLASS`; mixed semantic aliases (`ALH_LINK_*` and `ALH_SNDWIRE_STREAM_LINK_*` share values) can confuse maintenance.
- Study notes: Treat this file as authoritative for macro values used in format constraints and copier/link node typing.

### `sources/multimedia/sof/tools/topology/topology2/include/common/data.conf`
- Purpose: Defines generic `data` object for embedding byte payloads.
- Important symbols/configuration: Attributes `name` (constructor), `bytes` (string), uniqueness on `instance`.
- Dependencies: Consumed by alsatplg object model (`Class.Base."data"`); no token mapping in this class.
- Integration role: Carrier for raw/encoded blob fragments (example shows `"0x3, 0x12,0x1"`).
- Risks: `bytes` is free-form string, so malformed formatting is possible without stronger validation.
- Study notes: Useful for attaching opaque data where schema is external to this class.

### `sources/multimedia/sof/tools/topology/topology2/include/common/fe_dai.conf`
- Purpose: Defines Front-End DAI object schema.
- Important symbols/configuration: Constructor uses `name`; `id` is mandatory; unique `instance`.
- Dependencies: Depends on alsatplg namespacing and FE DAI consumer logic elsewhere.
- Integration role: Declares FE DAI identity metadata used to assemble front-end stream graph.
- Risks: No constraints on `id` range/type here; semantic correctness depends on higher-level topology consistency.
- Study notes: Minimal schema by design; most behavior comes from how FE DAI objects are wired in routes/pipelines.

### `sources/multimedia/sof/tools/topology/topology2/include/common/input_audio_format.conf`
- Purpose: Schema/defaults for input pin audio format descriptors.
- Important symbols/configuration: `in_rate`, `in_bit_depth`, `in_valid_bit_depth`, `in_channels` (1..8), channel map/config, interleaving enum, `in_sample_type` constrained to `SAMPLE_TYPE_*`; computed `in_fmt_cfg` and `ibs`.
- Dependencies: `token_ref "cavs_audio_format.word"` tokens; macros from `common_definitions.conf`.
- Integration role: Encodes per-input-pin format tuples into vendor token stream for IPC4-era topology.
- Risks: `ibs` formula rounds by `(+999)/1000`; intentional but easy to misread; string-valued math expressions can fail at expansion time if upstream vars invalid.
- Study notes: `in_fmt_cfg` bit-packs channels, valid bits, and sample type; keep this mapping aligned with firmware parser expectations.

### `sources/multimedia/sof/tools/topology/topology2/include/common/input_pin_binding.conf`
- Purpose: Binds an input pin to a widget name.
- Important symbols/configuration: Mandatory `input_pin_binding_name` with `token_ref "comp.string"`; constructor `instance`; unique `instance`.
- Dependencies: `comp` token family must define/accept `input_pin_binding_name`.
- Integration role: Declares graph linkage metadata for multi-pin components (queue/source endpoint naming).
- Risks: Binding target is plain string; typos or stale widget names break routing indirectly.
- Study notes: This is name-based indirection, not structural validation.

### `sources/multimedia/sof/tools/topology/topology2/include/common/manifest.conf`
- Purpose: Top-level manifest object schema with NHLT generation toggle.
- Important symbols/configuration: `nhlt` string constrained to `"true"`/`"false"`, default `"false"`; constructor `name`.
- Dependencies: Used by build/generation flow deciding whether to emit NHLT from DAI definitions.
- Integration role: Global switch-like metadata object.
- Risks: Boolean represented as string can cause inconsistency across templates if non-normalized values are injected.
- Study notes: Default is conservative (no NHLT generation).

### `sources/multimedia/sof/tools/topology/topology2/include/common/output_audio_format.conf`
- Purpose: Mirror of input format class for output pin format descriptors.
- Important symbols/configuration: `out_*` fields, channels constrained 1..8, interleaving enum, sample type constraint to `SAMPLE_TYPE_*`, computed `out_fmt_cfg` and `obs`, stereo defaults.
- Dependencies: `token_ref "cavs_audio_format.word"` and macro constants from `common_definitions.conf`.
- Integration role: Encodes output side format/capacity metadata in topology tokens.
- Risks: Same expression/string evaluation risks as input class; mismatch between `out_bit_depth` and `out_valid_bit_depth` can encode odd formats if misconfigured.
- Study notes: Keep input/output conventions synchronized when defining bidirectional components.

### `sources/multimedia/sof/tools/topology/topology2/include/common/output_pin_binding.conf`
- Purpose: Binds an output pin to a widget name.
- Important symbols/configuration: Mandatory `output_pin_binding_name` using `token_ref "comp.string"`; constructor and uniqueness on `instance`.
- Dependencies: `comp` vendor token namespace and downstream graph/widget naming.
- Integration role: Complements input pin binding for explicit endpoint connectivity.
- Risks: Name-only binding; no compile-time check in this class for target existence.
- Study notes: Comments mention `pin_binding_widget` and `id` uniqueness, but implementation enforces `instance`; treat code as source of truth.

### `sources/multimedia/sof/tools/topology/topology2/include/common/pcm.conf`
- Purpose: Defines PCM device object schema and stream-level flags.
- Important symbols/configuration: Constructor requires `name`, `id`, `direction`; `direction` enum (`playback`,`capture`,`duplex`); defaults `compress=false`, pause flags false; d0i3/pause fields map to `stream.bool`.
- Dependencies: Token family `stream` (see `tokens.conf`) for power/pause capability tokens.
- Integration role: Declares user-visible PCM endpoint metadata and policy flags.
- Risks: Comment says unique `id`, implementation enforces unique `instance`; potential confusion when instantiating many PCM objects.
- Study notes: Power-state compatibility is modeled separately for playback/capture.

### `sources/multimedia/sof/tools/topology/topology2/include/common/pcm_caps.conf`
- Purpose: Defines PCM capability ranges/formats per direction.
- Important symbols/configuration: Constructor `name` + `direction`; defaults for `formats`, `rates`, periods/channels/period size/buffer bounds.
- Dependencies: Attached under PCM definitions; interpreted by topology/driver path expecting ALSA caps semantics.
- Integration role: Declares negotiable stream capabilities exported to userspace.
- Risks: Many numeric fields are unconstrained in-schema; invalid min/max relationships are possible if overridden incorrectly.
- Study notes: Defaults are 48k stereo-focused; comments show intended formula basis for some defaults.

### `sources/multimedia/sof/tools/topology/topology2/include/common/route.conf`
- Purpose: Defines DAPM route objects (`source` -> `sink`, optional `control`).
- Important symbols/configuration: Mandatory `source` and `sink`; constructor `instance`; optional `index`.
- Dependencies: Consumes widget naming conventions from instantiated DAIs/components.
- Integration role: Core graph connectivity primitive for pipeline assembly.
- Risks: Comment references unique `index`, actual rule is unique `instance`; route correctness depends entirely on string names.
- Study notes: Critical for end-to-end signal path; class itself does not validate graph topology.

### `sources/multimedia/sof/tools/topology/topology2/include/common/tokens.conf`
- Purpose: Defines vendor token namespaces and numeric IDs used for private tuple encoding.
- Important symbols/configuration: Token groups (`comp`, `dai`, `buffer`, `scheduler`, `cavs_audio_format`, `copier`, etc.) and ABI notes (`deprecated`, reserved ranges, ABI 4.0 additions).
- Dependencies: Referenced via `token_ref` across many class files.
- Integration role: ABI contract between topology generator and firmware/parser for field serialization.
- Risks: Token ID changes are high-impact ABI breaks; coexistence of deprecated tokens can cause accidental legacy use.
- Study notes: `cavs_audio_format` block directly backs input/output audio format classes; verify token ranges when extending schemas.

### `sources/multimedia/sof/tools/topology/topology2/include/common/vendor-token.conf`
- Purpose: Class schema for `VendorToken` objects that package token name/value sets.
- Important symbols/configuration: Constructor `name`; unique `instance`; namespaced as `Object.Base.VendorToken`.
- Dependencies: Works with token definitions provided in `tokens.conf`.
- Integration role: Structural wrapper enabling token objects to be instantiated and referenced consistently.
- Risks: Comment typo (`VendorTokem`) indicates doc drift; schema is minimal and relies on external token catalogs for correctness.
- Study notes: Think of this as the class-level envelope, while `tokens.conf` supplies concrete token dictionaries.

