### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/DB820c/DB820c.conf`

**Purpose**
- Declares UCM2 use-case entry points for the `DB820c` platform.
- Acts as a thin routing layer to shared Qualcomm APQ8096 profile files.

**Important symbols / configuration**
- `Syntax 2`: Uses ALSA UCM syntax version 2.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/apq8096/HiFi.conf"`
  - `Comment "HiFi quality Music"`
- `SectionUseCase."HDMI"`:
  - `File "/Qualcomm/apq8096/HDMI.conf"`
  - `Comment "HDMI output"`

**Dependencies**
- Requires referenced UCM include files to exist and be valid:
  - `/Qualcomm/apq8096/HiFi.conf`
  - `/Qualcomm/apq8096/HDMI.conf`
- Depends on ALSA UCM2 parser behavior (`Syntax 2`).

**Integration role**
- Board-specific selector for DB820c that reuses APQ8096 audio policy fragments instead of duplicating controls here.
- Exposes two user-visible audio scenarios (`HiFi`, `HDMI`) to higher-level audio stacks via UCM.

**Risks / limitations**
- If either referenced file is missing or incompatible, the corresponding use case fails to load.
- Only two use cases are defined; no explicit voice/capture/low-power scenarios in this file.
- Path/use-case naming must match what clients expect (`HiFi`, `HDMI`) or selection may fail.

**Study notes**
- Next analysis step should inspect the two referenced APQ8096 files to capture actual PCM/device/control mappings.
- Verify whether DB820c needs additional use cases in adjacent board configs for parity.
