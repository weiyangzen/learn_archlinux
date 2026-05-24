# Research: sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/mt8365-evk.conf

Source group: `group-022971-3332f1d47b10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/HiFi.conf`

**Purpose**
Defines the `HiFi` UCM device-level routing for MT8365 EVK: playback endpoints (`HDMI`, `Speaker`, `Headphones`) and capture endpoints (`Headset`, `Mic1`, `Mic2`), including mutual exclusions and mixer setup sequences.

**Important symbols / configuration**
- `SectionDevice."HDMI"`: fixed playback path to `hw:${CardId},1`, stereo, priority `100`.
- `SectionDevice."Speaker"`:
  - Conflicts with `Headphones`.
  - Sets headphone sources to `Open`, line-out to `Playback`.
  - Playback PCM uses `${var:PlayDevN}`; priority `200`.
- `SectionDevice."Headphones"`:
  - Conflicts with `Speaker`.
  - Sets headphone sources to `DAC`, line-out to `Open`.
  - Playback PCM uses `${var:PlayDevN}`; priority `300` (preferred over speaker).
- `SectionDevice."Headset"` (capture):
  - Conflicts with `Mic1`.
  - Routes `PGA L/R Mux` to `AIN1`.
  - Capture uses `${var:CapDevN}`, `${var:CapChanN}`, priority `300`.
- `SectionDevice."Mic1"`:
  - Conflicts with `Headset`.
  - Routes `PGA L/R Mux` to `AIN0`.
  - Capture uses `${var:CapDevN}`, `${var:CapChanN}`, priority `200`.
- `SectionDevice."Mic2"`: digital mic on fixed `hw:${CardId},3`, stereo, priority `100`.

**Dependencies**
- ALSA UCM variable expansion: `${CardId}`, `${var:PlayDevN}`, `${var:CapDevN}`, `${var:CapChanN}`.
- ALSA control names must exist exactly (`Headphone Left Source`, `PGA L Mux`, etc.).
- Device number/channel defaults come from `mt8365-evk.conf`.

**Integration role**
Loaded by use case `HiFi` through `init.conf`; provides the per-device behavior after base boot controls are initialized.

**Risks**
- Control-name mismatch with kernel codec driver breaks `EnableSequence`.
- Priority ordering may cause unexpected auto-selection (e.g., `Headphones` preferred over `Speaker`).
- Capture channel count is variable-driven (`1` by default in top config), while `Mic2` hardcodes `2`; client assumptions may diverge.

**Study notes**
- `ConflictingDevice` is the key policy mechanism preventing simultaneous incompatible routes.
- Compare `AIN0` vs `AIN1` paths to understand analog mic vs headset mic pin mapping.
- Fixed-device HDMI/Mic2 vs variable-device analog paths suggests mixed static/dynamic topology.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/init.conf`

**Purpose**
Defines use cases available on this platform and establishes common boot-time mixer baseline via `BootSequence`.

**Important symbols / configuration**
- `Syntax 4`.
- `SectionUseCase."HiFi"` → `/MediaTek/mt8365-evk/HiFi.conf` (default).
- `SectionUseCase."SOF"` → `/MediaTek/mt8365-evk/sof/SOF.conf` (alternate stack).
- `BootSequence` sets:
  - Output/input source mux defaults (`Headphone ... DAC`, `PGA ... AIN1`, `Mic Type Mux DCC`).
  - Several ADDA/interconnect switches to `on`.
  - Initial volumes (`Headphone Volume 10`, `Lineout Volume 10`).

**Dependencies**
- Requires both referenced use-case files at given paths.
- Depends on underlying control graph exposing all listed `cset` controls.
- `SOF` path implies additional SOF-specific config exists elsewhere.

**Integration role**
Acts as the central dispatcher for selectable use cases and applies a hardware initialization profile before use-case device activation.

**Risks**
- Boot-time forced routes/volumes may override board-specific safe defaults.
- Missing/renamed controls cause boot sequence failures or partial init.
- `SOF` entry creates split behavior surface; drift between `HiFi` and `SOF` configs is possible.

**Study notes**
- Treat this as policy + init layer, with `HiFi.conf` as endpoint/routing layer.
- The many `Oxx Iyy Switch` controls likely represent DAPM/interconnect matrix enables; verify against codec topology docs.

---

### `sources/multimedia/alsa-ucm-conf/ucm2/MediaTek/mt8365-evk/mt8365-evk.conf`

**Purpose**
Top-level card profile entrypoint: declares reusable variables and includes the initialization/use-case definition file.

**Important symbols / configuration**
- `Syntax 4`.
- `Define` block:
  - `PlayDevN "0"`
  - `CapDevN "2"`
  - `CapChanN "1"`
- `Include.init.File "/MediaTek/mt8365-evk/init.conf"`.

**Dependencies**
- Variable consumers in `HiFi.conf`.
- Included `init.conf` must exist and parse correctly.

**Integration role**
Provides board defaults for PCM device indices/channel count and anchors the include chain for this card in UCM2 discovery.

**Risks**
- Wrong `PlayDevN`/`CapDevN` values break runtime PCM open paths.
- `CapChanN "1"` may constrain capture apps expecting stereo unless they select `Mic2`.
- Any include-path mismatch prevents full profile load.

**Study notes**
- This file is minimal by design: parameterization + include indirection.
- For porting to related boards, this is the likely first file to adjust (device numbers/channels) before touching per-device routing.

