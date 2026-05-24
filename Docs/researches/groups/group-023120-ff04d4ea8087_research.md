## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/SC7180/sc7180-adau7002-max98357a.conf`

**Purpose**
- UCM2 card profile entry for an SC7180-based sound card variant using ADAU7002 + MAX98357A with one microphone.
- Declares a single `HiFi` use case and delegates real routing/control logic to a board-specific `HiFi.conf`.

**Important symbols / configuration**
- `Syntax 4`: uses UCM syntax version 4.
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sc7180/adau7002-max98357a/HiFi.conf"`
  - `Comment "Default"`
- Shared includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`

**Dependencies**
- Requires these files to exist and be correct:
  - `/Qualcomm/sc7180/adau7002-max98357a/HiFi.conf`
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`

**Integration role**
- Acts as a thin top-level selector in `ucm2/conf.d/SC7180/` mapping this hardware ID/variant to Qualcomm SC7180-specific use-case logic.

**Risks**
- Missing or stale referenced files will break profile loading.
- Only `HiFi` is declared; no alternate use cases are provided here.
- Incorrect ctl remap or init defaults in shared libs can affect behavior across multiple cards.

**Study notes**
- This file is intentionally minimal; most behavior should be studied in the referenced `HiFi.conf` and shared `/lib/*.conf` includes.


## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/SC7180/sc7180-rt5682-max98357a-1mic.conf`

**Purpose**
- UCM2 card profile entry for SC7180 variant using RT5682 + MAX98357A with one microphone.
- Defines default `HiFi` use case and adds board-specific init stage.

**Important symbols / configuration**
- `Syntax 4`
- `SectionUseCase."HiFi"`:
  - `File "/Qualcomm/sc7180/rt5682-max98357a/HiFi.conf"`
  - `Comment "Default"`
- Includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
  - `Include.init.File "/Qualcomm/sc7180/rt5682-max98357a/init.conf"` (extra vs previous file)

**Dependencies**
- Requires:
  - `/Qualcomm/sc7180/rt5682-max98357a/HiFi.conf`
  - `/Qualcomm/sc7180/rt5682-max98357a/init.conf`
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`

**Integration role**
- Same top-level dispatch role for SC7180 UCM2, but with explicit variant-local init hook to prepare codec-specific controls before/alongside use-case activation.

**Risks**
- Additional `init.conf` introduces ordering/side-effect risk if init controls conflict with `HiFi.conf` or shared remaps.
- Missing init file likely causes variant-specific bring-up failures.
- Single-use-case scope (`HiFi` only) may limit feature exposure unless handled downstream.

**Study notes**
- Compare this variant’s `init.conf` with ADAU7002 variant behavior to understand why RT5682 needs explicit initialization at top level.
