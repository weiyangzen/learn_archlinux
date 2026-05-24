# Research: sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/broxton-rt298.conf

Source group: `group-022945-bfad669638fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/Hdmi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/Hdmi.conf)
- **Purpose:** Defines HDMI/DP playback devices for this UCM profile (`HDMI1`, `HDMI2`) with stereo output mappings.
- **Important symbols/config:**
  - `SectionDevice."HDMI1"` and `SectionDevice."HDMI2"`.
  - `PlaybackPCM` maps to `hw:${CardId},4` and `hw:${CardId},5`.
  - `PlaybackPriority` set to `500` and `600` (HDMI2 preferred if policy chooses higher priority).
  - `If.1` + `ControlExists` checks alternate jack control names:
    - `"HDMI/DP,pcm=X Jack"` vs `"HDMI/DP, pcm=X Jack"` (spacing variant).
- **Dependencies:** Requires ALSA controls exposing HDMI jack kcontrols on the target kernel/codec driver; depends on `${CardId}` substitution from parent UCM context.
- **Integration role:** Included by `HiFi.conf` to extend the HiFi verb with HDMI output endpoints.
- **Risks:** If control names differ beyond the two handled string variants, jack detection may fail; fixed PCM indices (4/5) assume stable card routing.
- **Study notes:** The dual-name fallback is a compatibility pattern for historical control naming inconsistencies.

### [sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/HiFi.conf)
- **Purpose:** Main HiFi use-case behavior for Broxton+RT298: speaker/headphone playback and DMIC/headset-mic capture routing.
- **Important symbols/config:**
  - `SectionVerb` sets initial route: enables `media0_out mo dmic01_hifi_in mi Switch`.
  - Playback devices:
    - `Speaker`: enables speaker path, disables HPO L/R, priority `100`.
    - `Headphones`: enables HPO L/R and jack switch, disables speaker playback, priority `200`, `JackControl "Headphone Jack"`, `JackHWMute "Speaker"`.
    - `ConflictingDevice` enforces mutual exclusion between `Speaker` and `Headphones`.
  - Capture devices:
    - `Mic` (digital mic): enables DMIC route, disables codec input route, priority `100`.
    - `Headset` (analog mic jack): enables codec input route, sets `ADC0 Capture Volume`, `ADC 0 Mux`, `Mic Jack Switch`, priority `200`, `JackControl "Mic Jack"`.
    - `ConflictingDevice` enforces mutual exclusion between `Mic` and `Headset`.
  - `Include.hdmi.File` pulls in HDMI devices from `Hdmi.conf`.
- **Dependencies:** Relies on many exact mixer control names (`cset "name='...'"`), valid ADC mux semantics, and HDMI include file path.
- **Integration role:** This is the operational use-case file selected by top-level `broxton-rt298.conf` for `SectionUseCase."HiFi"`.
- **Risks:** Heavy dependence on exact kcontrol naming/availability; incorrect sequencing can leave stale routes (especially DMIC vs headset mic path toggles).
- **Study notes:** Priorities imply policy-preferred endpoints (`Headphones` over `Speaker`, `Headset` over `Mic`) when multiple are possible.

### [sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/broxton-rt298.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Intel/broxton-rt298/broxton-rt298.conf)
- **Purpose:** Top-level UCM profile entry for Intel Broxton I2S audio; declares syntax, use-case mapping, and baseline mixer defaults.
- **Important symbols/config:**
  - `Syntax 3` selects UCM syntax version.
  - `SectionUseCase."HiFi"` points to `/Intel/broxton-rt298/HiFi.conf`.
  - `SectionDefaults` initializes broad codec/DAPM state (jack switches, muxes, volumes, media/codec interconnect switches).
- **Dependencies:** Depends on ALSA UCM loader, presence of `HiFi.conf`, and platform mixer controls matching all listed `cset` names.
- **Integration role:** Entry-point file: loaded first, applies default hardware state, then activates HiFi use-case behaviors.
- **Risks:** Large default block can be fragile across kernel/firmware revisions; mismatched controls may cause partial init or silent path misconfiguration.
- **Study notes:** Defaults bias to a known-safe base (speaker path mostly disabled at playback switch, DMIC and codec input routes explicitly initialized) before per-device enable sequences override state.

