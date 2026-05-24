# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sm8650/SM8650-MTP.conf

Source group: `group-023189-aa9f5aec4dea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sm8650/SM8650-MTP.conf`

**Purpose**
- Top-level ALSA UCM2 card profile for the SM8650 **MTP** variant.
- Declares available use case(s) and composes shared init fragments.

**Important symbols / configuration**
- `Syntax 4`: Uses UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sm8650/MTP/HiFi.conf"`: delegates actual HiFi routing/verbs to board-specific file.
  - `Comment "HiFi quality Music."`
- Includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wsa884x/two-speakers/init.conf`
  - `/codecs/qcom-lpass/wsa-macro/init.conf`

**Dependencies**
- Hard dependency on the referenced UCM include files and the MTP HiFi profile path.
- Depends on codec/macro init snippets being present and compatible with SM8650 MTP hardware.

**Integration role**
- Acts as a thin composition entrypoint: selects the MTP HiFi behavior and layers common + codec init steps.

**Risks**
- Missing/renamed include files will break use-case load.
- Incorrect include set for actual hardware population can cause non-functional or partial audio paths.
- Behavior is highly indirect; debugging requires tracing into included files.

**Study notes**
- Next read targets: `Qualcomm/sm8650/MTP/HiFi.conf`, then included codec init files to map exact control programming order.
- Compare include ordering semantics with other SM8650 variants to spot shared assumptions.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sm8650/SM8650-QRD.conf`

**Purpose**
- Top-level ALSA UCM2 card profile for the SM8650 **QRD** variant.
- Defines HiFi use case and assembles a broader codec init stack than MTP.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sm8650/QRD/HiFi.conf"`
  - `Comment "HiFi quality Music."`
- Includes:
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wsa884x/two-speakers/init.conf`
  - `/codecs/wcd939x/init.conf`
  - `/codecs/qcom-lpass/wsa-macro/init.conf`
  - `/codecs/qcom-lpass/rx-macro/init.conf`

**Dependencies**
- Depends on QRD-specific HiFi profile and all listed codec/macro init fragments.
- Adds explicit dependencies on `wcd939x` and `rx-macro` init not present in MTP file.

**Integration role**
- Variant-specific integration hub for QRD audio bring-up, likely reflecting different codec chain/analog front-end presence versus MTP.

**Risks**
- Variant drift: copying settings between MTP/QRD without adjusting include set can misconfigure paths.
- Additional init fragments increase ordering/interdependency sensitivity.
- Runtime failures are likely opaque unless include-file parsing/logging is available.

**Study notes**
- Key delta to inspect: `QRD/HiFi.conf` vs `MTP/HiFi.conf`, plus impact of `wcd939x` + `rx-macro` init.
- Build a dependency map of included fragments to identify shared controls and possible override collisions.

