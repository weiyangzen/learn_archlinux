# Research: sources/multimedia/alsa-lib/src/conf/pcm/surround21.conf

Source group: `group-022894-5537761a5ede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-lib/src/conf/pcm/Makefile.am`
- **Purpose:** Declares which PCM config fragments are distributed and installed.
- **Important symbols/config:** `cfg_files` list; `alsaconfigdir = @ALSA_CONFIG_DIR@`; install target `$(alsaconfigdir)/pcm` via `alsa_DATA`.
- **Dependencies:** Autotools substitution for `@ALSA_CONFIG_DIR@`; packaging/install pipeline.
- **Integration role:** Controls availability of logical PCM names (`default`, `dmix`, `surround*`, etc.) at runtime by installing these `.conf` files.
- **Risks/study notes:** Missing file in `cfg_files` means feature silently absent at runtime; verify this list matches actual shipped topology files.

### `sources/multimedia/alsa-lib/src/conf/pcm/center_lfe.conf`
- **Purpose:** Defines `pcm.!center_lfe` for center + subwoofer hardware path.
- **Important symbols/config:** Args `CARD`, `DEV`; env overrides `ALSA_CENTER_LFE_CARD/DEVICE`; fallback to `defaults.pcm.center_lfe.*`; resolves `cards.<card_inum>.pcm.center_lfe.<DEV>:CARD=<CARD>`.
- **Dependencies:** `defaults.*` tree and card-specific `cards.*.pcm.center_lfe.*` definitions.
- **Integration role:** Thin alias wrapper (`type empty`) exposing a standardized endpoint with name hints.
- **Risks/study notes:** No internal fallback if card-specific target missing; inspect corresponding `cards/` templates for actual implementation.

### `sources/multimedia/alsa-lib/src/conf/pcm/default.conf`
- **Purpose:** Defines global `pcm.!default` playback/capture selection.
- **Important symbols/config:** `CARD` from `ALSA_PCM_CARD`/`ALSA_CARD`/`defaults.pcm.card`; tries card-specific `cards.<inum>.pcm.default`, else falls back to `plug -> hw(card)`.
- **Dependencies:** `defaults.pcm.*` and optional card override nodes.
- **Integration role:** Primary app entrypoint when app opens `"default"`.
- **Risks/study notes:** Fallback ensures basic output but may skip mixing/resampling policies expected by distro; hint output/input devices depend on `defaults.pcm.dmix/dsnoop.device`.

### `sources/multimedia/alsa-lib/src/conf/pcm/dmix.conf`
- **Purpose:** Defines `pcm.!dmix` software mixing for shared playback.
- **Important symbols/config:** Args `CARD/DEV/SUBDEV/FORMAT/RATE/CHANNELS`; `type dmix`; IPC/timestamp from `defaults.pcm.*`; slave `hw` plus per-card period tuning via `defaults.dmix.<card_id>.*`.
- **Dependencies:** dmix plugin support, `defaults` namespace, hardware PCM.
- **Integration role:** Shared playback backend used by many higher-level defaults.
- **Risks/study notes:** IPC key/perm misconfig can break multi-user sharing; period/rate settings strongly affect latency/xruns and compatibility.

### `sources/multimedia/alsa-lib/src/conf/pcm/dpl.conf`
- **Purpose:** Provides `pcm.!dpl` and `pcm.!dpl2` downmix/encode-style routing matrices to 2 channels.
- **Important symbols/config:** `type route`; mandatory `SLAVE`; `ttable` coefficients implement Pro Logic-like channel folding; LFE muted.
- **Dependencies:** A valid downstream `SLAVE` PCM expecting stereo output.
- **Integration role:** Optional transform layer for multichannel-to-stereo matrixing.
- **Risks/study notes:** Coefficients are fixed; can cause phase/imaging differences; verify intended decoder compatibility and loudness headroom.

### `sources/multimedia/alsa-lib/src/conf/pcm/dsnoop.conf`
- **Purpose:** Defines `pcm.!dsnoop` software snooping for shared capture.
- **Important symbols/config:** Args `CARD/DEV/SUBDEV/FORMAT/RATE`; `type dsnoop`; IPC/timestamp from defaults; period tuning from `cards.<card_id>.pcm.dsnoop.*`.
- **Dependencies:** dsnoop plugin support, `defaults` and card namespace keys, hardware capture PCM.
- **Integration role:** Shared input backend complementing `dmix`.
- **Risks/study notes:** Format/rate defaults reuse `defaults.pcm.dmix.*` (cross-coupling playback/capture policy); IPC/period mis-tuning can cause capture instability.

### `sources/multimedia/alsa-lib/src/conf/pcm/front.conf`
- **Purpose:** Defines `pcm.!front` for front speaker I/O endpoint.
- **Important symbols/config:** Env precedence `ALSA_FRONT_CARD`, `ALSA_PCM_CARD`, `ALSA_CARD`; device from `ALSA_FRONT_DEVICE`; resolves to `cards.<inum>.pcm.front.<DEV>:CARD=<CARD>`.
- **Dependencies:** Card-specific front PCM node plus `defaults.pcm.front.*`.
- **Integration role:** Canonical named path for front channel hardware access with hints for input/output.
- **Risks/study notes:** `omit_noargs true` affects discoverability; resolution fails if card profile lacks front mapping.

### `sources/multimedia/alsa-lib/src/conf/pcm/hdmi.conf`
- **Purpose:** Defines `pcm.!hdmi` digital output endpoint with AES channel-status controls.
- **Important symbols/config:** Args `CARD/DEV/AES0-3`; env vars reuse IEC958 names; default AES bytes set consumer PCM metadata; resolves `cards.<inum>.pcm.hdmi.<DEV>:CARD=...,AES*=...`.
- **Dependencies:** HDMI-capable card node and card profile handling of AES args.
- **Integration role:** User-facing HDMI alias similar to IEC958 but separate card namespace target.
- **Risks/study notes:** Uses `ALSA_IEC958_*` env vars (surprising coupling); incorrect AES values may break sink lock/format expectations.

### `sources/multimedia/alsa-lib/src/conf/pcm/iec958.conf`
- **Purpose:** Defines `pcm.!iec958` (S/PDIF) digital output endpoint.
- **Important symbols/config:** Same argument pattern as HDMI (`CARD/DEV/AES0-3`); resolves `cards.<inum>.pcm.iec958.<DEV>:...`.
- **Dependencies:** IEC958 card node and defaults keys.
- **Integration role:** Standard digital output alias for apps/users.
- **Risks/study notes:** AES defaults assume 48kHz status bits; if actual stream policy differs, downstream receivers may misinterpret metadata.

### `sources/multimedia/alsa-lib/src/conf/pcm/modem.conf`
- **Purpose:** Defines modem-related PCMs: raw `phoneline` and hooked `modem`.
- **Important symbols/config:** `phoneline` directly refers to `cards.<inum>.pcm.modem.<DEV>`; `modem` uses `type hooks` with `ctl_elems` hook toggling `"Off-hook Switch"` to `"on"` (`optional true`).
- **Dependencies:** Card modem PCM definitions and matching control element name.
- **Integration role:** Legacy telephony path; auto-prepares line state when opening modem PCM.
- **Risks/study notes:** Control name is string-fragile; optional hook can silently no-op, hiding setup failures.

### `sources/multimedia/alsa-lib/src/conf/pcm/rear.conf`
- **Purpose:** Defines `pcm.!rear` for rear speaker hardware output.
- **Important symbols/config:** Env/device defaults via `ALSA_REAR_*` and `defaults.pcm.rear.*`; resolves card-specific rear node.
- **Dependencies:** `cards.<inum>.pcm.rear.<DEV>` and defaults keys.
- **Integration role:** Named endpoint for rear channels in multichannel setups.
- **Risks/study notes:** Wrapper only (`type empty`), so behavior fully depends on card profile completeness.

### `sources/multimedia/alsa-lib/src/conf/pcm/side.conf`
- **Purpose:** Defines `pcm.!side` for side speaker output.
- **Important symbols/config:** Env vars `ALSA_SIDE_*`; defaults `defaults.pcm.side.*`; resolves `cards.<inum>.pcm.side.<DEV>`.
- **Dependencies:** Card side-channel node.
- **Integration role:** Exposes side pair independently (useful for 7.1 mappings/tests).
- **Risks/study notes:** Same missing-target risk as other `type empty` wrappers.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround21.conf`
- **Purpose:** Defines 2.1 surround endpoint via routing.
- **Important symbols/config:** `type route`; maps input ch0/ch1/ch2 to `FL/FR/LFE`; slave is `cards.<inum>.pcm.surround51.<DEV>`.
- **Dependencies:** Requires available surround51-capable underlying PCM.
- **Integration role:** Compatibility layer for 2.1 streams on 5.1 backend.
- **Risks/study notes:** Hard dependency on `surround51` profile may fail on cards exposing only native 2.1/2.0 nodes.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround40.conf`
- **Purpose:** Defines native 4.0 surround output endpoint.
- **Important symbols/config:** `type empty`; resolves `cards.<inum>.pcm.surround40.<DEV>`.
- **Dependencies:** Card-specific surround40 node and defaults/env vars.
- **Integration role:** Direct 4-channel alias without matrixing.
- **Risks/study notes:** No remap/fallback logic; channel order correctness entirely delegated to card profile.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround41.conf`
- **Purpose:** Defines 4.1 endpoint by routing onto 5.1 backend.
- **Important symbols/config:** `type route`; maps ch0..4 to `FL/FR/RL/RR/LFE`; slave uses `surround51` node.
- **Dependencies:** Underlying surround51 support.
- **Integration role:** 4.1 compatibility endpoint.
- **Risks/study notes:** If app/card disagree on rear label semantics (`RL/RR` vs side), spatial mapping may be wrong.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround50.conf`
- **Purpose:** Defines 5.0 endpoint routed through 5.1 backend.
- **Important symbols/config:** `type route`; maps ch0..4 to `FL/FR/RL/RR/FC`; no LFE mapping.
- **Dependencies:** `surround51` slave target.
- **Integration role:** Lets 5.0 content play on 5.1-capable devices cleanly.
- **Risks/study notes:** Center symbol uses `FC` while comments say center; verify channel name conventions across card configs.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround51.conf`
- **Purpose:** Defines canonical 5.1 hardware output alias.
- **Important symbols/config:** Env/default-driven `CARD/DEV`; `type empty`; resolves `cards.<inum>.pcm.surround51.<DEV>`.
- **Dependencies:** Card’s surround51 implementation.
- **Integration role:** Base multichannel target reused by `surround21/41/50` route wrappers.
- **Risks/study notes:** Central integration point; missing/incorrect card node cascades into multiple surround aliases.

### `sources/multimedia/alsa-lib/src/conf/pcm/surround71.conf`
- **Purpose:** Defines canonical 7.1 hardware output alias.
- **Important symbols/config:** Args via `ALSA_SURROUND71_*` + defaults; resolves `cards.<inum>.pcm.surround71.<DEV>`.
- **Dependencies:** Card profile with 7.1 node.
- **Integration role:** Highest-channel-count direct surround endpoint exposed to apps.
- **Risks/study notes:** No route fallback to 5.1/2.0; failures likely on partial-capability hardware unless higher layers choose alternate PCMs.

