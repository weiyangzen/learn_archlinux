# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/HDA-Intel/HDA-Intel.conf

Source group: `group-023119-8a0471c741aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/HDA-Intel/HDA-Intel.conf`

**Purpose**
- Gatekeeper UCM profile for HDA-Intel cards.
- Decides whether to load HDA UCM (`HiFi`, init/LED hooks), route to a DualCodecs-specific config, or fail with an explicit unsupported-model error.

**Important symbols / configuration**
- `Syntax 6`: UCM syntax version.
- `Define.Use`, `Define.Done`: control flow flags.
  - `Use` enables UCM path.
  - `Done` suppresses terminal error block.
- `Define.AcpCardId`: computed via `find-card` regex `^acp(|6[23x]|-pdm-mach)$`; used to detect ACP-family cards.
- `Define.DeviceMic`: defaults to `"Mic"`, changed to `"Mic2"` when ACP is detected.
- `If.dualcodec`:
  - Checks `CardLongName` contains `DualCodecs`.
  - Marks `Done`, clears ACP card id, includes `/HDA/DualCodecs/DualCodecs.conf`.
- `If.acp`:
  - If `AcpCardId` is non-empty, sets `Use` and switches mic control name.
- `If.use`:
  - If `Use` is set, marks `Done`, declares `SectionUseCase."HiFi"` -> `/HDA/HiFi.conf`.
  - Optional analog branch (`ControlExists "Master Playback Switch"`) includes LED/init files and remaps mic LED controls via `CtlNew` + `SetLED`.
- `If.err`:
  - If `Done` is still empty, throws: `UCM is not supported for this HDA model (${CardLongName})`.

**Dependencies**
- Included configs:
  - `/HDA/DualCodecs/DualCodecs.conf`
  - `/HDA/HiFi.conf`
  - `/common/ctl/led.conf`
  - `/HDA/init.conf`
- Runtime dependence on ALSA controls:
  - `Master Playback Switch`
  - `Capture Switch`
  - synthetic `Mic ACP LED Capture Switch`

**Integration role**
- Acts as top-level dispatcher for HDA-Intel in `ucm2/conf.d`.
- Bridges generic HDA profile loading with board/model-specific exceptions (DualCodecs, ACP mic/LED behavior).

**Risks / edge cases**
- Regex-based ACP detection may miss future naming variants.
- `CardLongName` substring match for DualCodecs is brittle to naming changes.
- LED macro assumes specific capture control names; mismatch can break mic LED sync.
- If none of the detection paths match, hard failure is intentional but user-visible.

**Study notes**
- Read this file as a state machine around `Use`/`Done`.
- Trace in order: `dualcodec` -> `acp` -> `use` -> `err`.
- For debugging unsupported hardware, inspect actual `CardLongName` and available ALSA controls first.

