# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sdm845/LENOVO-81JL-LenovoYOGAC630_13Q50-LNVNB161216.conf

Source group: `group-023184-f9be8925224c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sdm845/DB845c.conf`

**Purpose**
- UCM card profile entrypoint for SDM845 on DB845c, exposing selectable ALSA use cases.

**Important symbols / configuration**
- `Syntax 3`: older UCM schema level.
- `SectionUseCase."HiFi"` -> `File "/Qualcomm/sdm845/HiFi.conf"` with user-facing comment.
- `SectionUseCase."HDMI"` -> `File "/Qualcomm/sdm845/HDMI.conf"` with user-facing comment.
- No extra `Include.*` directives here; behavior is delegated to referenced use-case files.

**Dependencies**
- Requires presence of:
  - `/Qualcomm/sdm845/HiFi.conf`
  - `/Qualcomm/sdm845/HDMI.conf`
- Depends on ALSA UCM parser supporting Syntax 3.

**Integration role**
- Acts as a board-specific dispatcher: maps high-level profiles (music vs HDMI output) to Qualcomm SDM845 common definitions.

**Risks**
- Missing/moved referenced files will break use-case activation.
- Syntax/version mismatch across distro ALSA packages could cause parse/load issues.
- Limited explicit init/remap here means assumptions are pushed downstream; debugging may require tracing into included Qualcomm files.

**Study notes**
- Compare behavior and controls between `HiFi.conf` and `HDMI.conf` to understand routing differences.
- Verify how this board’s card name is matched to this file by UCM lookup rules.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/sdm845/LENOVO-81JL-LenovoYOGAC630_13Q50-LNVNB161216.conf`

**Purpose**
- UCM card profile for Lenovo Yoga C630 (SDM845 platform), defining a HiFi path plus explicit init/remap includes.

**Important symbols / configuration**
- `Syntax 4`: newer schema than DB845c file.
- `SectionUseCase."HiFi"` -> `File "/Qualcomm/sdm845/HiFi-MM1.conf"`.
- Global includes:
  - `Include.card-init.File "/lib/card-init.conf"`
  - `Include.ctl-remap.File "/lib/ctl-remap.conf"`
  - `Include.codec-init.File "/codecs/wcd934x/init.conf"`

**Dependencies**
- Requires:
  - `/Qualcomm/sdm845/HiFi-MM1.conf`
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
  - `/codecs/wcd934x/init.conf`
- Implies codec-specific dependency on `wcd934x`.

**Integration role**
- Board/laptop-specific wrapper that reuses SDM845 HiFi definition (`HiFi-MM1`) and layers standardized card init, control remapping, and codec bring-up.

**Risks**
- Any include path incompatibility across packaging layouts can prevent proper initialization.
- Control remap (`ctl-remap`) can introduce subtle mixer/control naming mismatches for userspace tools.
- Codec init coupling to `wcd934x` may reduce portability to hardware revisions with different codecs.

**Study notes**
- Inspect `HiFi-MM1.conf` and `codecs/wcd934x/init.conf` together to understand full signal path and power sequence.
- Contrast with DB845c profile: Syntax version, extra includes, and use-case scope likely explain platform behavior differences.

