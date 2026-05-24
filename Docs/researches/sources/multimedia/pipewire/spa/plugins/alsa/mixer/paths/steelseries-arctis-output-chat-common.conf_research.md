# Research: sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/steelseries-arctis-output-chat-common.conf

Source group: `group-025573-3401122b1f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-aux.conf`
- **Purpose:** Analog capture path for cards exposing an `Aux` mixer element.
- **Important symbols/config:** `priority=80`, `description-key=analog-input`; `Capture` and `Aux` are active (`switch=mute`, `volume=merge`), most other inputs forced `off`.
- **Dependencies:** Includes `analog-input.conf.common`.
- **Integration role:** Provides a selectable source port when Aux exists (`[Element Aux] required=any`).
- **Risks/study notes:** If driver labels aux differently, path won’t match; fallback paths must cover it.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-dock-mic.conf`
- **Purpose:** Capture path for dock microphone inputs and optional boost.
- **Important symbols/config:** `priority=78`, `description-key=analog-input-microphone-dock`; `Dock Mic`/`Dock Mic Boost` with `required-any`; selectable `Input Source`/`Capture Source` options named dock mic.
- **Dependencies:** Includes `analog-input-mic.conf.common`; uses dock jack/phantom jack detection.
- **Integration role:** Enables dock mic-specific port and boost toggles, suppressing other mic paths.
- **Risks/study notes:** Many `required-any` branches can accept partial hardware exposure; phantom jack unknown states can reduce detection precision.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-fm.conf`
- **Purpose:** Capture path for FM tuner input.
- **Important symbols/config:** `priority=70`, `description-key=analog-input-radio`; `FM` required and merged into capture chain.
- **Dependencies:** Includes `analog-input.conf.common`.
- **Integration role:** Creates radio-style input port when FM element exists.
- **Risks/study notes:** Low priority means overridden by mic/line paths when both are valid.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-front-mic.conf`
- **Purpose:** Front-panel microphone capture path with optional boost.
- **Important symbols/config:** `priority=85`, `description-key=analog-input-microphone-front`; `Front Mic` and `Front Mic Boost` are required-any; source enums map to front mic.
- **Dependencies:** Includes `analog-input-mic.conf.common`; uses front mic jack + phantom jack.
- **Integration role:** Preferred external mic route for front jack systems.
- **Risks/study notes:** If jack events are unreliable, front/internal mic switching may be wrong.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-headphone-mic.conf`
- **Purpose:** Special path for combo jack acting as microphone (`Headphone Mic`).
- **Important symbols/config:** `priority=87`, `description-key=analog-input-microphone`; enables `Headphone Mic`(+boost), source enums, and forces `Auto-Mute Mode:Disabled`.
- **Dependencies:** Includes `analog-input-mic.conf.common`; relies on `Jack Headphone Mic`.
- **Integration role:** Supports ASUS-style shared HP/mic jack behavior.
- **Risks/study notes:** Disabling auto-mute is intentional but device-specific; could conflict with user expectations on some hardware.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-headset-mic.conf`
- **Purpose:** Headset microphone capture path (TRRS/headset controls).
- **Important symbols/config:** `priority=88`, `description-key=analog-input-microphone-headset`; controls `Headset Mic`, `Headset Mic Boost`, and `Headset`; source options named “Headset Microphone”.
- **Dependencies:** Includes `analog-input-mic.conf.common`; multiple headset/headphone jack states set to `unknown`.
- **Integration role:** Distinguishes headset mic port from generic mic ports.
- **Risks/study notes:** Broad `required-any` + unknown jack states can make port presence ambiguous on quirky codecs.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-internal-mic-always.conf`
- **Purpose:** Force internal mic path regardless of external jack presence (legacy behavior).
- **Important symbols/config:** `priority=89`, `description-key=analog-input-microphone-internal`; external mic jacks explicitly `state.plugged=no`; supports both `Internal Mic` and legacy `Int Mic` names.
- **Dependencies:** Includes `analog-input-mic.conf.common`.
- **Integration role:** Keeps laptop internal mic available on older/problematic hardware.
- **Risks/study notes:** Can ignore real external-mic plugging semantics; legacy aliases increase matching breadth.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-internal-mic.conf`
- **Purpose:** Standard internal microphone path with modern/legacy control names.
- **Important symbols/config:** `priority=89`; requires-any for `Internal Mic`/`Int Mic` and boost variants; phantom internal mic jack supported.
- **Dependencies:** Includes `analog-input-mic.conf.common`.
- **Integration role:** Primary internal mic port on laptops.
- **Risks/study notes:** Strong overlap with `*-always` variant; selection depends on path validity/priority interactions.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-linein.conf`
- **Purpose:** Dedicated line-in capture path with optional line boost.
- **Important symbols/config:** `priority=81`; line jacks (`Line`, `Line - Input`, phantom) and source enums for `Input/Capture/PCM Capture Source`; optional `Mic Jack Mode:Line In` option.
- **Dependencies:** Standalone (no include here), but mirrors common mic-off/aux-off suppression pattern.
- **Integration role:** Exposes clean line-level capture route and line/mic mode switching hooks.
- **Risks/study notes:** More complex source-enum surface can create duplicate ports if driver names overlap.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-mic-line.conf`
- **Purpose:** Capture path for combined `Mic/Line` mixer element.
- **Important symbols/config:** `priority=85`, `description-key=analog-input`; `Mic/Line` required; other major inputs disabled.
- **Dependencies:** Includes both `analog-input.conf.common` and `analog-input-mic.conf.common`.
- **Integration role:** Hybrid fallback where hardware merges mic and line controls.
- **Risks/study notes:** Dual include means larger option set; could generate more candidate ports.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-mic.conf`
- **Purpose:** Generic external microphone input path with boost and legacy AC’97 handling.
- **Important symbols/config:** `priority=87`, `description-key=analog-input-microphone`; `Mic`/`Mic Boost` required-any; optional `PCM Capture Source`; legacy `Mic Select` + `Mic Boost (+20dB)` options.
- **Dependencies:** Includes `analog-input-mic.conf.common`; mic jack + phantom + mic-input jack variants.
- **Integration role:** Core external mic path used on many analog codecs.
- **Risks/study notes:** Multiple overlapping boost/select controls can stack unexpectedly on unusual drivers.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-mic.conf.common`
- **Purpose:** Shared microphone-input defaults and cleanup.
- **Important symbols/config:** Sets icon `audio-input-microphone`; forces line/aux/video/tuner/FM off; defines `Mic Jack Mode` options (`Mic In` preferred).
- **Dependencies:** Included by many mic-specific paths.
- **Integration role:** Normalizes behavior and naming across mic variants.
- **Risks/study notes:** Central file; changes ripple across all mic paths.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-rear-mic.conf`
- **Purpose:** Rear-panel microphone capture path with boost.
- **Important symbols/config:** `priority=82`, `description-key=analog-input-microphone-rear`; rear mic jack variants; `Rear Mic`/`Rear Mic Boost` required-any.
- **Dependencies:** Includes `analog-input-mic.conf.common`.
- **Integration role:** Desktop rear input port when front/internal alternatives exist.
- **Risks/study notes:** Lower priority than front/internal/headset can make it non-default even when present.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-tvtuner.conf`
- **Purpose:** Capture path for TV tuner analog audio.
- **Important symbols/config:** `priority=70`, `description-key=analog-input-video`; `TV Tuner` required.
- **Dependencies:** Includes `analog-input.conf.common`.
- **Integration role:** Specialized legacy/video capture source.
- **Risks/study notes:** Rare modern usage; fallback behavior must remain intact for old cards.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input-video.conf`
- **Purpose:** Capture path for generic `Video` input element.
- **Important symbols/config:** `priority=70`; `Video` required; other analog capture elements disabled.
- **Dependencies:** Includes `analog-input.conf.common`.
- **Integration role:** Alternative to tuner/FM/line/mic when card exposes a `Video` source.
- **Risks/study notes:** No explicit description-key here; relies on filename-based description mapping.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input.conf`
- **Purpose:** High-priority fallback input path when no dedicated input controls exist.
- **Important symbols/config:** `priority=100`; `Capture` merged; many elements set `required-absent=any` to invalidate path if specialized inputs are available.
- **Dependencies:** Includes `analog-input.conf.common`.
- **Integration role:** Prevents duplicate/generic route when specific ports can be built.
- **Risks/study notes:** Correctness depends on robust element presence detection.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-input.conf.common`
- **Purpose:** Global shared option map for analog input paths.
- **Important symbols/config:** Defines canonical source naming scheme, huge synonym list for `Input Source`/`Capture Source`/`Digital Input Source`/`Analog Source`/`Shared Mic/Line in`; defines common boosts (`Capture Boost`, `Auto Gain Control`).
- **Dependencies:** Included by many analog input paths.
- **Integration role:** Name normalization layer between ALSA control labels and PipeWire/PulseAudio logical ports.
- **Risks/study notes:** High churn risk: adding/removing synonyms changes port enumeration across hardware.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-chat.conf`
- **Purpose:** Alias path for “chat” analog output devices on gaming hardware.
- **Important symbols/config:** Only `.include analog-output.conf.common`.
- **Dependencies:** Fully depends on `analog-output.conf.common`.
- **Integration role:** Keeps chat output semantics while reusing standard analog behavior.
- **Risks/study notes:** Minimal specialization; behavior entirely inherited.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-headphones-2.conf`
- **Purpose:** Second-headphone-jack output path on dual-headphone systems.
- **Important symbols/config:** `priority=98`, headphone icon; requires alternate jacks (`Front Headphone,1`/`Front Headphone Surround`); promotes `Headphone,1`/`Headphone2`, suppresses speakers.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Separates secondary headphone control from primary path.
- **Risks/study notes:** Uses zero-volume on primary headphone element to avoid hijacking first jack.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-headphones.conf`
- **Purpose:** Primary headphone output path.
- **Important symbols/config:** `priority=99`, `description-key=analog-output-headphones`; broad headphone jack detection set; enables `Headphone`, `Headphone+LO`, optional `Headset`, `Line HP Swap=on`; disables speakers.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Main analog private-listening port on laptops/desktops.
- **Risks/study notes:** Many jack aliases can lead to simultaneous validity with speaker/lineout paths; priority resolves.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-lineout.conf`
- **Purpose:** Line-out focused output path (including multi-channel line-out variants).
- **Important symbols/config:** `priority=90`, `description-key=analog-output-lineout`; extensive line-out jack matrix; mutes headphone paths; maps Front/Rear/Side/Center/LFE channels to merged controls.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Preferred fixed-output path for external amps/receivers.
- **Risks/study notes:** Many jack names/phantoms increase compatibility but also complexity of validation.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-mono.conf`
- **Purpose:** Mono-output path for boards with dedicated mono plugs.
- **Important symbols/config:** `priority=50`; requires `Master Mono`; keeps `Speaker` path active while de-emphasizing stereo controls.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Low-priority specialized output option.
- **Risks/study notes:** Mono/stereo element coexistence can produce non-intuitive user volume behavior.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-speaker-always.conf`
- **Purpose:** Force-enable speaker path on systems lacking explicit `Speaker` control.
- **Important symbols/config:** `priority=100`, speaker icon; headphone/line-out jacks forced `state.plugged=no`; broad speaker/Front/Rear/Side/Center/LFE elements merged.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Compatibility fallback for older hardware (notably old Dells).
- **Risks/study notes:** Forcing jack states can hide real plug state and impact auto-switch logic.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output-speaker.conf`
- **Purpose:** Standard speaker output path where explicit speaker controls exist.
- **Important symbols/config:** `priority=100`, `description-key=analog-output-speaker`; external-jack states set to “not plugged”; requires speaker jacks/elements; disables `Auto-Mute Mode` to keep internal speakers active when desired.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Canonical built-in speaker route, highest-priority analog output.
- **Risks/study notes:** Auto-mute override can conflict with user expectation on headphone insertion behavior.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output.conf`
- **Purpose:** Generic default analog output path.
- **Important symbols/config:** `priority=99`; controls `Hardware Master`, `Master`, and per-channel elements (Front/Rear/Side/Center/LFE/CLFE).
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Baseline output fallback when more specific speaker/headphone/lineout paths are absent.
- **Risks/study notes:** Competes with speaker/headphone paths; priority/validity decides final exposed port.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/analog-output.conf.common`
- **Purpose:** Core schema and shared controls for all analog output paths.
- **Important symbols/config:** Extensive inline documentation of directives; common elements: `PCM`, `External Amplifier`, `Bass Boost`, forced-off `IEC958`, and enum mappings (`Analog Output`, `Output Select`).
- **Dependencies:** Included by nearly all analog output path files.
- **Integration role:** Defines how path parsing, required checks, merge-volume semantics, and port generation behave.
- **Risks/study notes:** Most critical file for output behavior; select/enumeration additions can cause port explosion.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/audigy-analog-output-mirror.conf`
- **Purpose:** Audigy-specific output path for stereo-to-all-speakers mirroring mode.
- **Important symbols/config:** Uses `Master` + `Wave` + channel elements; comments explain volume ordering to reduce sudden loudness.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Specialized control strategy for EMU10K2 mixer topology.
- **Risks/study notes:** Ordering-sensitive merge behavior; edits can alter safe gain progression.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/audigy-analog-output.conf`
- **Purpose:** Audigy-specific normal output path using `PCM Front/Surround/Side/Center/LFE`.
- **Important symbols/config:** `priority=99`, `description-key=analog-output`; avoids generic `Front` controls due to device semantics.
- **Dependencies:** Includes `analog-output.conf.common`.
- **Integration role:** Correct per-channel volume path for most Audigy profiles.
- **Risks/study notes:** Hardware-specific naming; wrong element choice breaks expected channel volume behavior.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-0.conf`
- **Purpose:** HDMI/DP output port template for first HDMI PCM.
- **Important symbols/config:** `type=hdmi`, `priority=59`, `eld-device=auto`, description `HDMI / DisplayPort`; HDMI jacks set `required=ignore`.
- **Dependencies:** No include; depends on ALSA jack naming and ELD reading.
- **Integration role:** Creates HDMI port with monitor metadata support.
- **Risks/study notes:** `required=ignore` allows port even without explicit jack control.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-1.conf`
- **Purpose:** HDMI/DP port variant for second HDMI endpoint.
- **Important symbols/config:** Same as output-0 but description `... 2`, `priority=58`.
- **Dependencies:** Same HDMI jack/ELD behavior.
- **Integration role:** Ordered multi-port HDMI exposure.
- **Risks/study notes:** Priority ladder determines preferred HDMI port.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-10.conf`
- **Purpose:** HDMI/DP port variant for eleventh endpoint.
- **Important symbols/config:** Description `... 11`, `priority=49`.
- **Dependencies:** Same as other HDMI configs.
- **Integration role:** Extends static numbering for high-end multi-output GPUs.
- **Risks/study notes:** Very low relative priority among HDMI outputs.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-2.conf`
- **Purpose:** HDMI/DP port variant for third endpoint.
- **Important symbols/config:** Description `... 3`, `priority=57`.
- **Dependencies:** Same HDMI jack + ELD model.
- **Integration role:** Multi-HDMI enumeration continuity.
- **Risks/study notes:** Same generic risk as template family.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-3.conf`
- **Purpose:** HDMI/DP port variant for fourth endpoint.
- **Important symbols/config:** Description `... 4`, `priority=56`.
- **Dependencies:** Same.
- **Integration role:** See HDMI family.
- **Risks/study notes:** Static per-index file maintenance burden.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-4.conf`
- **Purpose:** HDMI/DP port variant for fifth endpoint.
- **Important symbols/config:** Description `... 5`, `priority=55`.
- **Dependencies:** Same.
- **Integration role:** HDMI endpoint mapping.
- **Risks/study notes:** None beyond template-level consistency requirements.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-5.conf`
- **Purpose:** HDMI/DP port variant for sixth endpoint.
- **Important symbols/config:** Description `... 6`, `priority=54`.
- **Dependencies:** Same.
- **Integration role:** HDMI enumeration.
- **Risks/study notes:** Priority tuning affects default port choice.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-6.conf`
- **Purpose:** HDMI/DP port variant for seventh endpoint.
- **Important symbols/config:** Description `... 7`, `priority=53`.
- **Dependencies:** Same.
- **Integration role:** HDMI port slot.
- **Risks/study notes:** Consistency with other indexed files is key.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-7.conf`
- **Purpose:** HDMI/DP port variant for eighth endpoint.
- **Important symbols/config:** Description `... 8`, `priority=52`.
- **Dependencies:** Same.
- **Integration role:** HDMI indexing.
- **Risks/study notes:** Same as family.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-8.conf`
- **Purpose:** HDMI/DP port variant for ninth endpoint.
- **Important symbols/config:** Description `... 9`, `priority=51`.
- **Dependencies:** Same.
- **Integration role:** HDMI indexing.
- **Risks/study notes:** Same as family.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/hdmi-output-9.conf`
- **Purpose:** HDMI/DP port variant for tenth endpoint.
- **Important symbols/config:** Description `... 10`, `priority=50`.
- **Dependencies:** Same.
- **Integration role:** HDMI indexing.
- **Risks/study notes:** Same as family.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/iec958-stereo-input.conf`
- **Purpose:** Minimal IEC958 (S/PDIF) input selector.
- **Important symbols/config:** Exposes `[Option PCM Capture Source:IEC958 In]` as `iec958-input`.
- **Dependencies:** Depends on `PCM Capture Source` enum existing on device.
- **Integration role:** Enables digital input port selection in ALSA mixer paths.
- **Risks/study notes:** No fallback/guards; if enum absent, file is effectively inert.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/iec958-stereo-output.conf`
- **Purpose:** Minimal IEC958 output mute control path.
- **Important symbols/config:** `[Element IEC958] switch=mute`.
- **Dependencies:** Requires IEC958 switch element for effect.
- **Integration role:** Standard digital output gating for S/PDIF.
- **Risks/study notes:** No volume handling here; relies on external digital gain handling.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/logi407-iec958-stereo-output.conf`
- **Purpose:** Logitech Z407-specific digital output path using PCM control.
- **Important symbols/config:** `priority=99`, `description-key=iec958-stereo-output`; `PCM` switch+merged volume.
- **Dependencies:** Standalone; does not include analog common.
- **Integration role:** Device quirk path where IEC958 behavior is exposed via PCM-like mixer control.
- **Risks/study notes:** Vendor-specific assumption; portability is intentionally narrow.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/steelseries-arctis-output-chat-common.conf`
- **Purpose:** Common “chat” output path for SteelSeries Arctis dual-output headsets.
- **Important symbols/config:** `priority=50`; uses `Com Speaker` mute+merge.
- **Dependencies:** Standalone common fragment for profile-specific usage.
- **Integration role:** Low-priority mono/voice-focused endpoint.
- **Risks/study notes:** Nonstandard control naming (`Com Speaker`) is hardware-specific.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/steelseries-arctis-output-game-common.conf`
- **Purpose:** Common “game” output path for SteelSeries Arctis dual-output headsets.
- **Important symbols/config:** `priority=99`; controls `PCM` mute+merge.
- **Dependencies:** Standalone common fragment.
- **Integration role:** Main high-priority full-audio endpoint paired with chat path.
- **Risks/study notes:** Priority split is intentional; wrong priorities invert chat/game defaults.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/usb-gaming-headset-input.conf`
- **Purpose:** USB gaming-headset mic input path (headset control-based).
- **Important symbols/config:** `description-key=analog-input-microphone-headset`; `Headset` element set to mute+merge with channel overrides.
- **Dependencies:** Standalone; assumes capture control is named `Headset`.
- **Integration role:** Supports gaming headset families with unconventional USB mixer layout.
- **Risks/study notes:** Misnamed/absent `Headset` control yields no effect.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/usb-gaming-headset-output-mono.conf`
- **Purpose:** Mono (chat/voice) output path for dual-endpoint USB gaming headsets.
- **Important symbols/config:** `description-key=analog-output-headphones-mono`; `PCM` mute+merge.
- **Dependencies:** Standalone.
- **Integration role:** Companion to stereo/game path for separate voice volume control.
- **Risks/study notes:** Depends on profile mapping to correct USB interface index.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/usb-gaming-headset-output-stereo.conf`
- **Purpose:** Stereo (game/media) output path for dual-endpoint USB gaming headsets.
- **Important symbols/config:** `description-key=analog-output-headphones`; uses `PCM,1` (indexed control) mute+merge.
- **Dependencies:** Standalone; depends on indexed PCM control availability.
- **Integration role:** Main playback endpoint in paired mono/stereo design.
- **Risks/study notes:** Control index assumptions (`PCM,1`) are device-layout sensitive.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/paths/virtual-surround-7.1.conf`
- **Purpose:** Minimal path for virtual surround 7.1 endpoint control.
- **Important symbols/config:** Only `PCM,1` with mute+merge and full-channel overrides.
- **Dependencies:** Standalone and index-dependent.
- **Integration role:** Exposes one controllable volume/mute surface for virtual surround profile.
- **Risks/study notes:** Very sparse config; correctness depends entirely on driver providing matching control index.

