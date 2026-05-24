# Research: sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-traktorkontrol-s4.conf

Source group: `group-025574-5622e55c1c9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/9999-custom.conf`
- **Purpose:** Local extension point for custom ALSA profile/mapping definitions without patching upstream profile sets.
- **Key config/symbols:** Contains only comments and an example `[Profile ...]`; no active mappings.
- **Dependencies:** Included from `default.conf` via `.include 9999-custom.conf`.
- **Integration role:** Last-include override hook; user-added profiles can augment auto-generated card profiles.
- **Risks:** Syntax mistakes here can break parsing of default profile set loading.
- **Study notes:** Treat as site-specific layer; useful for multi-sink custom combos.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/analog-only.conf`
- **Purpose:** Analog-only fallback profile set for devices falsely advertising IEC958.
- **Key config/symbols:** `auto-profiles = yes`; analog stereo/surround mappings plus `stereo-fallback`, `mono-fallback`, and multichannel hw fallbacks.
- **Dependencies:** Relies on standard mixer paths (`analog-output*`, `analog-input*`) and ALSA device names (`front:%f`, `surroundXX:%f`, `hw:%f`).
- **Integration role:** Restricts profile space to analog routes while preserving broad compatibility.
- **Risks:** Fallback `hw:%f` may expose less precise channel semantics; no digital path means real S/PDIF is unavailable.
- **Study notes:** Very close to `default.conf` minus digital/HDMI mappings.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/asus-xonar-se.conf`
- **Purpose:** Device-specific mapping for ASUS Xonar SE with separate front/rear devices.
- **Key config/symbols:** Distinct `analog-stereo-headset` (`hw:%f,1`) and `analog-stereo` (`hw:%f,0`); surround output-only mappings; IEC958 and AC3 mappings.
- **Dependencies:** Uses standard analog/IEC958 paths and ALSA subdevice numbering.
- **Integration role:** Correctly separates headset vs speaker jacks and enables expected surround/digital options.
- **Risks:** Hardcoded device indices can fail if ALSA numbering differs across kernels/cards.
- **Study notes:** Priority ordering favors headset first (`15`) then speaker (`14`).

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/audigy.conf`
- **Purpose:** Audigy-specific variant of default mappings with Audigy mixer paths and duplex-friendly stereo/mono behavior.
- **Key config/symbols:** Non-fallback `analog-stereo` and `analog-mono`; `audigy-analog-output*` paths; standard surround + IEC958 mappings.
- **Dependencies:** Requires Audigy-specific path definitions and ALSA surround/IEC958 devices.
- **Integration role:** Avoids default fallback logic that would skip mono input on cards with duplex quirks.
- **Risks:** If audigy-specific paths are missing, port probing/volume control may degrade.
- **Study notes:** Comment documents rationale clearly: mono path must be tried earlier for duplex success.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/cmedia-high-speed-true-hdaudio.conf`
- **Purpose:** Profile set for CMEDIA USB2.0 High-Speed True HD Audio (`147a:e055`).
- **Key config/symbols:** Analog stereo + fallback, limited surround set (2.1/5.1/7.1), and IEC958 on `hw:%f,2` or `hw:%f,0`.
- **Dependencies:** Standard analog/IEC958 mixer paths; ALSA device index assumptions.
- **Integration role:** Tailors profile priorities and digital-device probing for this USB chipset.
- **Risks:** Multiple IEC958 device strings may hide which actual endpoint is active; index mismatch possible.
- **Study notes:** Lower priorities than default suggest conservative preference for stable stereo.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/default.conf`
- **Purpose:** Canonical fallback profile set for generic ALSA cards.
- **Key config/symbols:** Full schema documentation; `auto-profiles = yes`; broad analog, IEC958, AC3/DTS, HDMI (0..10 extras), multichannel fallback mappings; `.include 9999-custom.conf`.
- **Dependencies:** Core ALSA naming conventions (`front`, `surround`, `hdmi`, `iec958`, `a52`, `dca`, `dcahdmi`) and many mixer path files.
- **Integration role:** Baseline mapping universe used unless overridden by `ACP_PROFILE_SET` or module arg.
- **Risks:** Large mapping matrix can expose nonfunctional ports on quirky hardware; priority tuning is critical.
- **Study notes:** This file defines the grammar and operational model for all specialized profile-set variants.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/dell-dock-tb16-usb-audio.conf`
- **Purpose:** Explicit profile modeling for Dell TB16 dock (speaker/headphone outputs + mic input).
- **Key config/symbols:** `auto-profiles = no`; three mappings (`analog-stereo-headphone`, `analog-stereo-speaker`, `analog-stereo-mic`); two manual profiles with `skip-probe = yes`.
- **Dependencies:** ALSA subdevice tuples (`hw:%f,0,0`, `hw:%f,1,0`) and dock-specific topology.
- **Integration role:** Prevents wrong auto-combinations and exposes user-meaningful “Speaker” vs “Headset”.
- **Risks:** `skip-probe` trusts topology; if firmware/hardware variant differs, invalid profiles may appear.
- **Study notes:** Good example of when manual profiles are safer than auto-profile generation.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/force-speaker-and-int-mic.conf`
- **Purpose:** Force availability of speaker/internal-mic ports when hardware identification is unreliable.
- **Key config/symbols:** Uses `analog-output-speaker-always` and `analog-input-internal-mic-always`; otherwise mirrors trimmed default-style mappings.
- **Dependencies:** Special `*-always` mixer path definitions.
- **Integration role:** UX workaround for laptops where jack detection/port labeling is broken.
- **Risks:** Can misrepresent real routing state (ports shown as available even when physically absent/unusable).
- **Study notes:** Includes broad digital/HDMI mappings, so it is not analog-only despite “force” focus.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/force-speaker.conf`
- **Purpose:** Similar to previous file but forces speaker port only (not internal mic).
- **Key config/symbols:** Replaces normal speaker path with `analog-output-speaker-always`; keeps standard internal mic path.
- **Dependencies:** Requires `analog-output-speaker-always` mixer path.
- **Integration role:** Partial detection workaround with lower behavioral impact than forcing both ends.
- **Risks:** Same false-availability risk for speaker port.
- **Study notes:** Practically a targeted fork of default mappings and priorities.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/hdmi-ac3.conf`
- **Purpose:** Extends default profiles with HDMI AC3-transcoding outputs.
- **Key config/symbols:** `.include default.conf`; adds `hdmi-ac3-surround` plus `extra1..extra10` using ALSA `plug:{SLAVE="a52:%f,'hw:%f,N'"}`.
- **Dependencies:** ALSA `a52` plugin support and valid HDMI PCM indices.
- **Integration role:** Enables encoded 5.1 over HDMI paths where plain PCM mapping is insufficient.
- **Risks:** Hardcoded PCM indices (3,7..16) are hardware-specific; easy to expose dead endpoints.
- **Study notes:** Intended to be activated via udev `ACP_PROFILE_SET`.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/hp-tbt-dock-120w-g2.conf`
- **Purpose:** Manual profile for HP Thunderbolt Dock headset jack.
- **Key config/symbols:** Single mapping `analog-stereo-headset` on `hw:%f,0,0`; one duplex profile; `auto-profiles = no`.
- **Dependencies:** Dock appears as dedicated USB card; relies on fixed ALSA endpoint.
- **Integration role:** Keeps profile exposure minimal and accurate for this dock unit.
- **Risks:** `skip-probe = yes` bypasses capability checks.
- **Study notes:** Companion to separate audio module profile file.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/hp-tbt-dock-audio-module.conf`
- **Purpose:** Profile for optional HP dock speakerphone module.
- **Key config/symbols:** Single stereo duplex mapping with `intended-roles = phone`; manual profile only.
- **Dependencies:** Separate USB sound card presence and phone-oriented policy handling.
- **Integration role:** Makes speakerphone route policy-distinct from normal media devices.
- **Risks:** If role-aware policy is absent, `intended-roles` may have little practical effect.
- **Study notes:** Clear split-device architecture: dock jack vs add-on module.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/kinect-audio.conf`
- **Purpose:** Input-only profile for Kinect microphone array in UAC mode.
- **Key config/symbols:** `auto-profiles = no`; one 4-channel input mapping/profile with `skip-probe = yes`.
- **Dependencies:** ALSA hw device exposing 4 capture channels.
- **Integration role:** Prevents irrelevant output profiles and labels input as “Microphone Array”.
- **Risks:** Fixed 4ch map assumption may fail on alternate Kinect firmware modes.
- **Study notes:** Minimal, clean example of single-purpose capture device config.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/logi407.conf`
- **Purpose:** Logitech Z407-specific tweak so IEC958 path uses `PCM` control behavior.
- **Key config/symbols:** Two mappings only: analog stereo and custom `logi407-iec958-stereo-output`.
- **Dependencies:** Custom mixer path file `logi407-iec958-stereo-output`.
- **Integration role:** Corrects volume/control mapping mismatch on this speaker set.
- **Risks:** If custom path missing, IEC958 control path degrades or fails.
- **Study notes:** Lean device override that inherits default behavior conceptually without include.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/maudio-fasttrack-pro.conf`
- **Purpose:** Manual profile set for FastTrack Pro’s duplex channel A + output-only channel B topology.
- **Key config/symbols:** `auto-profiles = no`; separate A output/input mappings (input tries `hw:%f,0,0` and `hw:%f,1,0`), B output mapping; multiple curated profiles.
- **Dependencies:** Device-specific ALSA endpoint behavior documented by upstream mailing list reference.
- **Integration role:** Exposes practical profile combinations while avoiding combinatorial auto-profile noise.
- **Risks:** Mixed naming includes one profile id suggesting B input though none exists (`output:analog-stereo-b+input:analog-stereo-b`).
- **Study notes:** Priorities favor “A duplex + B output” full-use profile.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-audio4dj.conf`
- **Purpose:** Manual matrix for NI Audio 4 DJ (A/B stereo pairs, B headphone output distinction).
- **Key config/symbols:** Shared `analog-stereo-a` mapping for duplex; split B output/input mappings; explicit profiles for all/partial routes.
- **Dependencies:** ALSA substream layout (`hw:%f,0,0` and `hw:%f,0,1`).
- **Integration role:** Represents channel branding and practical routing options for DJ workflows.
- **Risks:** Manual subset may omit niche but valid combinations.
- **Study notes:** Uses `skip-probe = yes` everywhere for deterministic exposure.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-audio8dj.conf`
- **Purpose:** Rich manual profile set for NI Audio 8 DJ (A-D stereo I/O with C line/mic and D headphones semantics).
- **Key config/symbols:** Separate C/D input vs output mappings for different labels; many curated duplex/single profiles with priority ladder.
- **Dependencies:** Fixed ALSA substreams (`hw:%f,0,0..3`).
- **Integration role:** Encodes user-facing semantics and preferred route presets for DJ use cases.
- **Risks:** Complex profile set increases maintenance burden; naming typo in description (“D (Line/Mic)” in one duplex profile) may confuse.
- **Study notes:** Good reference for high-fanout but curated manual profile design.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-komplete-audio6.conf`
- **Purpose:** Manual mapping for NI Komplete Audio 6 with channel-remapped stereo pairs on a shared 6-channel stream.
- **Key config/symbols:** Channel-map permutations (`left,right,aux*` reorders) to represent physical 1/2, 3/4, 5/6 and corresponding inputs.
- **Dependencies:** ALSA must allow these channel-map remaps on same hw endpoint.
- **Integration role:** Converts one multi-channel PCM into meaningful logical stereo/mono profile choices.
- **Risks:** Nonstandard channel maps are fragile across backends; wrong map yields swapped/silent channels.
- **Study notes:** Strong example of virtual sub-routing purely via channel-map definitions.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-korecontroller.conf`
- **Purpose:** Manual profiles for Kore Controller: master out, headphone out, one stereo input, plus always-on S/PDIF behavior context.
- **Key config/symbols:** Separate master/headphone outputs and shared input mapping; curated duplex/output/input profiles.
- **Dependencies:** ALSA streams `hw:%f,0,0` and `hw:%f,0,1`.
- **Integration role:** Exposes practical operational modes while preserving headphone/master distinction.
- **Risks:** S/PDIF “always on” is only documented, not explicitly modeled as separate mapping.
- **Study notes:** Priority structure favors full duplex with both outputs.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-traktor-audio10.conf`
- **Purpose:** Manual profiles for NI Audio 10 DJ (Main + A/B/C/D stereo I/O pairs).
- **Key config/symbols:** Ten mappings (5 out, 5 in), then curated duplex profiles from full bundle to per-channel.
- **Dependencies:** ALSA substreams `hw:%f,0,0..3` reused for labeled channels.
- **Integration role:** Gives DJ-style per-deck route selection and full aggregate mode.
- **Risks:** Likely copy/paste profile-id errors: “Channel C/D” profiles use ids `output:analog-stereo-a+input:analog-stereo-c|d` despite C/D mappings.
- **Study notes:** Validate profile IDs vs descriptions during maintenance; behavior may still work if parser ignores id semantics.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-traktor-audio2.conf`
- **Purpose:** Simple output-only profiles for Traktor Audio 2 (two stereo outputs).
- **Key config/symbols:** `analog-stereo-a`, `analog-stereo-b`, plus combined `analog-stereo-all`.
- **Dependencies:** ALSA endpoints `hw:%f,0,0` and `hw:%f,0,1`.
- **Integration role:** Minimal manual exposure aligned with device capability (no input mappings).
- **Risks:** None major; lacks probe checks due to `skip-probe = yes`.
- **Study notes:** Clean template for dual-output-only hardware.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-traktor-audio6.conf`
- **Purpose:** Manual profiles for NI Audio 6 DJ (Main + A/B stereo I/O).
- **Key config/symbols:** Six mappings (3 out, 3 in) and four duplex profiles.
- **Dependencies:** ALSA substreams with reused `hw:%f,0,1` for A/B-labeled paths.
- **Integration role:** Presents curated route sets for DJ mixing workflows.
- **Risks:** A/B mappings share same device string, so true hardware separation depends on channel routing outside this file.
- **Study notes:** Similar structure to Audio10 with smaller channel count.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/native-instruments-traktorkontrol-s4.conf`
- **Purpose:** Manual profile set for Traktor Kontrol S4 (main/headphone outputs, C/D inputs).
- **Key config/symbols:** Four mappings; one full duplex profile plus separate per-output/per-input profiles.
- **Dependencies:** ALSA uses `hw:%f,0,0` and `hw:%f,0,1` endpoints.
- **Integration role:** Keeps controller I/O semantics visible to policy/UI.
- **Risks:** C and D input mappings share same device string; distinction may be logical only.
- **Study notes:** Priorities strongly favor full duplex aggregate profile.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/sb-omni-surround-5.1.conf`
- **Purpose:** Tailored config for Sound Blaster Omni Surround 5.1 with realistic I/O set and added virtual surround modes.
- **Key config/symbols:** Manual profiles (`auto-profiles = no`), surround modes derived from `surround51:%f` with custom channel maps (using `aux*` placeholders for non-used positions), plus IEC958.
- **Dependencies:** Linux driver support (noted 4.3-rc1+) and analog/iec958 path definitions.
- **Integration role:** Removes physically nonexistent defaults and adds practical 2.1/4.0/4.1/5.0 render modes.
- **Risks:** Remapped LFE behavior differs in 2.1/4.1 vs true 5.1; user confusion possible.
- **Study notes:** Good example of physically-informed override over generic default assumptions.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/sennheiser-gsx.conf`
- **Purpose:** Gaming DAC profile split between chat mono and game surround outputs.
- **Key config/symbols:** High-priority chat/game mappings, `intended-roles = phone` for chat, one combined 7.1+chat profile and one 2.0+chat profile.
- **Dependencies:** Custom paths (`analog-chat-output`, `virtual-surround-7.1`, `analog-chat-input`) and fixed hw device indices (0 for chat, 1 for game).
- **Integration role:** Enables independent volume/policy for voice vs game streams.
- **Risks:** Optional commented channel-swap hint indicates device variance; wrong map yields channel misplacement.
- **Study notes:** Profile names mix symbolic ids (`analog-output-chat`, `analog-input`) with mapping names; verify parser normalization behavior.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/simple-headphones-mic.conf`
- **Purpose:** Simplified stereo+mic profile set that hides irrelevant digital/multichannel options.
- **Key config/symbols:** Analog stereo + stereo fallback + mono input mapping; `auto-profiles = yes`.
- **Dependencies:** Standard analog input/output path files and `front:%f`/`hw:%f`.
- **Integration role:** Better UX for basic headset cards by reducing profile clutter.
- **Risks:** Mono input mapping on `hw:%f,0,0` may not match all USB headset endpoint layouts.
- **Study notes:** Minimal fork of default focused on common headset use.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/steelseries-arctis-common-usb-audio.conf`
- **Purpose:** Common base profile for SteelSeries Arctis USB split chat/game design.
- **Key config/symbols:** `analog-chat` mapping includes both input and output with phone role; `analog-game` output on separate device; combined high-priority profile with `skip-probe = yes`.
- **Dependencies:** Custom SteelSeries mixer paths and dual ALSA subdevices (`hw:%f,0,0` and `hw:%f,1,0`).
- **Integration role:** Implements two-sink (chat/game) + one-source layout typical for gaming headsets.
- **Risks:** As a “common” fragment, variant-specific differences may require additional overrides elsewhere.
- **Study notes:** Uses auto-profiles yes but still defines explicit combined profile likely to anchor preferred mode.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/texas-instruments-pcm2902.conf`
- **Purpose:** Generic profile for PCM2902-based USB devices, including mono-friendly capture options for UMC22-like hardware.
- **Key config/symbols:** Multiple input mappings (`analog-stereo-input`, `analog-mono`, `analog-mono-left`, `analog-mono-right`) with descending priorities; analog stereo output only.
- **Dependencies:** Relies on shared hw capture stream and channel-map tricks (`mono,aux1` / `aux1,mono`).
- **Integration role:** Avoids exposing nonexistent digital ports and improves mono mic workflow on stereo-only capture endpoints.
- **Risks:** Channel-map assumptions may vary between products using same chip.
- **Study notes:** Strong hardware-family profile that balances cross-device variance with practical defaults.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/usb-gaming-headset-gamefirst.conf`
- **Purpose:** Gaming-headset variant where game audio is on first output device and chat on second.
- **Key config/symbols:** Separate mono/stereo chat output mappings on `hw:%f,1,0`, mono chat input + stereo game output on `hw:%f,0,0`; two combined profiles.
- **Dependencies:** Custom usb-gaming-headset path files and fixed endpoint ordering.
- **Integration role:** Corrects device-order inversion relative to `usb-gaming-headset.conf`.
- **Risks:** Both profiles share same priority and no `skip-probe`; selection may depend on probing/policy heuristics.
- **Study notes:** Explicitly documented as based on standard gaming-headset profile.

### `sources/multimedia/pipewire/spa/plugins/alsa/mixer/profile-sets/usb-gaming-headset.conf`
- **Purpose:** Generic USB gaming-headset profile with separate chat and game sinks.
- **Key config/symbols:** Chat mappings (mono+stereo) on first endpoint including input; game stereo output on second endpoint; two dual-output profiles.
- **Dependencies:** `usb-gaming-headset-*` mixer path definitions and dual ALSA endpoints.
- **Integration role:** Enables independent chat/game routing and voice-role tagging (`intended-roles = phone`).
- **Risks:** Equal priorities between mono-chat and stereo-chat profiles can produce non-deterministic default choice.
- **Study notes:** Foundational template for vendor-specific gaming headset variants.

