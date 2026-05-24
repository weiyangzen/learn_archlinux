# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtmax98090/chtmax98090.conf

Source group: `group-022952-21cba522b87c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtmax98090/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM verb for Intel `chtmax98090` platforms, including base codec enable sequence, optional platform-specific enable sequence, and a board-specific volume override.

**Important symbols / configuration**
- `SectionVerb -> Value -> TQ "HiFi"`: names the verb.
- `Include.e.File "/codecs/max98090/EnableSeq.conf"`: pulls core MAX98090 enable sequence.
- `If.platform`:
  - Condition: `ControlExists` on `name='media0_in Gain 0 Switch'`.
  - If true: inserts `/platforms/bytcr/PlatformEnableSeq.conf` at `Before.EnableSequence "0"` (prepends platform setup before default enable steps).
- `If.Quawks`:
  - Condition: `CardLongName` contains `GOOGLE-Quawks-1.0`.
  - If true: appends `EnableSequence` with:
    - `Headphone Volume` = `25`
    - `Speaker Volume` = `32`
- Device path includes:
  - `Headphones.conf`
  - `Speaker.conf`
  - `InternalMic.conf`
  - `HeadsetMic.conf`

**Dependencies**
- UCM include files under `/codecs/max98090/*` and `/platforms/bytcr/*`.
- ALSA controls with exact names (e.g., `media0_in Gain 0 Switch`, `Headphone Volume`, `Speaker Volume`).
- Runtime card property `${CardLongName}` for board detection.

**Integration role**
Acts as the concrete per-verb behavior file referenced by the card-level config (`chtmax98090.conf`). It bridges generic MAX98090 codec sequences with Intel BYTCR platform quirks and a specific Chromebook variant override.

**Risks**
- Control-name fragility: renamed/missing mixer controls will break conditional logic or volume writes.
- Hardcoded Quawks volume levels may be suboptimal across firmware/amp tuning revisions.
- String match on `CardLongName` is brittle to naming changes.

**Study notes**
- `Before.EnableSequence "0"` indicates ordering control; verify exact sequence merge semantics in UCM v3 docs if editing.
- The file is mostly composition + conditional patching, not full routing logic; routing is likely in included codec/device snippets.

---

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/Intel/chtmax98090/chtmax98090.conf`

**Purpose**
Top-level UCM profile entry for this card, exposing a single `HiFi` use case.

**Important symbols / configuration**
- `Syntax 3`: uses UCM syntax version 3.
- `SectionUseCase."HiFi"`:
  - `File "/Intel/chtmax98090/HiFi.conf"`
  - `Comment "Play HiFi quality Music"`

**Dependencies**
- Depends directly on `/Intel/chtmax98090/HiFi.conf`.
- Relies on ALSA UCM loader resolving syntax version and path mapping correctly.

**Integration role**
Serves as the card entrypoint: UCM clients enumerate use cases here, then load `HiFi.conf` for actual behavior.

**Risks**
- Only one use case defined; no alternative modes (e.g., voice/low-power) visible here.
- If `HiFi.conf` path changes, this entrypoint fails entirely.

**Study notes**
- This file is intentionally minimal; all meaningful behavior is delegated to `HiFi.conf` and its transitive includes.

