# Research: sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/MICROSOFT-Surface-Pro-12in.conf

Source group: `group-023011-5c7b5115c87d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [DEVKIT-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/DEVKIT-HiFi.conf)
- Purpose: Board-specific override for X1E001DE DEVKIT HiFi use case.
- Important symbols/configuration: `Include.HiFi.File "HiFi.conf"` reuses baseline; `RemoveDevice."Speaker" "Speaker"` removes exposed-but-unwired speaker route.
- Dependencies: Baseline [HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/HiFi.conf) device definitions.
- Integration role: Thin patch layer over CRD-style config to avoid nonfunctional speaker endpoint.
- Risks: If hardware revision wires speakers later, this static removal would hide valid output.
- Study notes: Good example of UCM overlay pattern (inherit then subtract device).

## [Dell-Latitude-7455.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Dell-Latitude-7455.conf)
- Purpose: Top-level card profile for Dell Latitude/Inspiron X1E80100 family.
- Important symbols/configuration: `Syntax 4`; one `SectionUseCase."HiFi"` mapped to `Latitude7455-HiFi.conf`.
- Dependencies: `/lib/card-init.conf`, `/lib/ctl-remap.conf`, codec init for `wcd938x`, `wsa884x/four-speakers`, `wsa-macro/four-speakers`, `rx-macro`.
- Integration role: Entry-point manifest that pulls shared init and the machine HiFi graph.
- Risks: Assumes 4-speaker + WCD/rx init stack; mismatch on variant SKU could break controls.
- Study notes: Pure “selector” file; no device logic lives here.

## [Dell-Xps-9345.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Dell-Xps-9345.conf)
- Purpose: Top-level card profile for Dell XPS 13 9345.
- Important symbols/configuration: `Syntax 4`; use case points to `Xps9345-HiFi.conf`.
- Dependencies: card/ctl init + `wsa884x/four-speakers` and `wsa-macro/four-speakers` init; notably no `wcd-init`/`rxm-init`.
- Integration role: Activates a speaker+internal mic oriented HiFi path for this model.
- Risks: No headphone/headset stack in this wrapper path; expected if hardware lacks analog jack.
- Study notes: Compare with Latitude wrapper to see jack-capable vs jackless platform split.

## [Elite-14-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Elite-14-HiFi.conf)
- Purpose: Device graph for TUXEDO Elite 14 class with speaker/headphone/headset/mic + 2 DP outputs.
- Important symbols/configuration: Verb enables RX/WSA/TX/VA paths and disables DP mixers by default; devices define PCM routes (`Speaker` on `hw:${CardId},1`, `Headphones`/HDMI on `hw:${CardId},0`, capture on `2`/`3`), priorities, jack controls, and conflicts.
- Dependencies: Extensive codec sequence includes for `wsa884x`, `wcd938x`, `qcom-lpass` `wsa/rx/tx/va` macros.
- Integration role: Full policy layer coordinating mutually exclusive analog headphone and DP audio outputs.
- Risks: HDMI and headphone share PCM 0 with runtime mixer switching; incorrect cset sequencing can mute/route wrong sink.
- Study notes: Key difference from generic HiFi is explicit HDMI1/HDMI2 switching and headphone conflict policy.

## [HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/HiFi.conf)
- Purpose: Baseline X1E80100 HiFi graph (CRD/EVK-like) with 4-speaker playback, headset, and internal mics.
- Important symbols/configuration: Verb enables RX+WSA+TX+VA mixers; `Headphones` has `JackHWMute "Speaker"`; `Headset` and `Mic` are mutually conflicting.
- Dependencies: Same Qualcomm codec macro includes (`wsa884x four-speakers`, `wcd938x`, `qcom-lpass rx/tx/va/wsa`).
- Integration role: Reusable core use-case inherited by board files (e.g., DEVKIT override).
- Risks: Fixed PCM indices (`0/1/2/3`) assume stable kernel card topology.
- Study notes: Acts as reference template for other machine-specific `*-HiFi.conf` variants.

## [LENOVO-Slim-7x.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/LENOVO-Slim-7x.conf)
- Purpose: Top-level wrapper for Lenovo Slim 7x family.
- Important symbols/configuration: `Syntax 4`; maps HiFi use case to `Slim7x-HiFi.conf`.
- Dependencies: card/ctl init and four-speaker `wsa884x` + `wsa-macro` init.
- Integration role: Selects simplified speaker+mic graph for this product line.
- Risks: No explicit headset/headphone init path here; only valid if hardware/driver topology matches.
- Study notes: Minimal wrapper, similar structure to Surface/XPS wrappers.

## [LENOVO-T14s.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/LENOVO-T14s.conf)
- Purpose: Top-level wrapper for T14s/related 2-speaker headset-capable devices.
- Important symbols/configuration: `BootSequence` sets `HPHL/HPHR/ADC2` gain defaults; HiFi points to `T14s-HiFi.conf`.
- Dependencies: card/ctl init + `wcd938x`, `wsa884x/two-speakers`, `wsa-macro`, `rx-macro`.
- Integration role: Seeds safe startup gains and enables full jack + DP-capable HiFi graph.
- Risks: Hardcoded boot volumes may be too loud/quiet across codec calibration variants.
- Study notes: Boot-time gain init appears in several reference-board style wrappers.

## [Latitude7455-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Latitude7455-HiFi.conf)
- Purpose: Dell Latitude machine HiFi graph with speaker/headphone/headset/mic.
- Important symbols/configuration: Similar to baseline HiFi, but `Headphones` adds enable/disable toggling of `RX_CODEC_DMA_RX_0` explicitly.
- Dependencies: `wsa884x four-speakers`, `wcd938x`, and `qcom-lpass` `wsa/rx/tx/va` sequence files.
- Integration role: Fine-tunes headphone path behavior for Dell platform while preserving broad device set.
- Risks: Extra RX toggle in headphone device can interact with concurrent routes if policy assumptions change.
- Study notes: Compare directly against baseline `HiFi.conf` to isolate Dell-specific deltas.

## [MICROSOFT-Surface-Pro-12in.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/MICROSOFT-Surface-Pro-12in.conf)
- Purpose: Top-level wrapper for Surface Pro 12in Snapdragon model.
- Important symbols/configuration: `Syntax 4`; HiFi points to `Surface12in-HiFi.conf`.
- Dependencies: card/ctl init + two-speaker `wsa884x` and `wsa-macro` init.
- Integration role: Activates compact speaker+mic profile (no headset block in provided HiFi file).
- Risks: Missing analog jack path would be a functional gap if later hardware revisions include it.
- Study notes: Mirrors Slim7x style: reduced graph with fewer codec init dependencies.

## [Slim7x-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Slim7x-HiFi.conf)
- Purpose: Simplified Lenovo Slim 7x use case with 4 speakers + internal mics only.
- Important symbols/configuration: Verb enables WSA playback and VA capture only (`MultiMedia2`/`MultiMedia4`), omits RX headphone pipeline.
- Dependencies: `wsa884x/four-speakers` + `qcom-lpass wsa-macro` + `va-macro`.
- Integration role: Strips headset/headphone complexity for jackless or differently routed platform.
- Risks: No external playback/capture devices exposed; expected but restrictive for docks/headsets.
- Study notes: Good example where omission is deliberate product policy, not missing implementation.

## [Surface12in-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Surface12in-HiFi.conf)
- Purpose: Surface 12in HiFi graph for 2-speaker + internal mic setup.
- Important symbols/configuration: Verb enables WSA+VA only; speaker is `PlaybackChannels 2`; only `Wsa1` path used.
- Dependencies: `wsa884x/two-speakers`, `wsa-macro` speaker1 sequence, `va-macro` DMIC sequences.
- Integration role: Hardware-specific downscale of generic X1E flow to single-speaker-chain/two-channel output.
- Risks: Channel-count or macro path mismatch can cause silent one-side speaker behavior.
- Study notes: Contrast with Slim7x (4ch) to understand two-speaker vs four-speaker macro wiring.

## [T14s-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/T14s-HiFi.conf)
- Purpose: Full-featured 2-speaker + headset + triple DP/HDMI routing graph.
- Important symbols/configuration: Verb pre-enables `DISPLAY_PORT_RX_{0,1,2}` via `MultiMedia5/6/7`; `Headphones` conflicts with all HDMI devices and disables DP mixers; HDMI0/1/2 each map to dedicated PCM `4/5/6` with route-specific csets.
- Dependencies: `wcd938x`, `wsa884x/two-speakers`, `qcom-lpass` `wsa/rx/tx/va`.
- Integration role: Most complex policy file here; arbitrates analog vs multiple digital sinks and capture devices.
- Risks: High sequencing complexity; race/state bugs likely if userspace switches endpoints rapidly.
- Study notes: Primary file to study for multi-DP routing and conflict semantics in UCM2.

## [TUXEDO-Elite-14.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/TUXEDO-Elite-14.conf)
- Purpose: Top-level wrapper for TUXEDO Elite 14 profile.
- Important symbols/configuration: HiFi use case points to `Elite-14-HiFi.conf`; `BootSequence` sets headphone/mic gain defaults.
- Dependencies: card/ctl + `wcd938x`, `wsa884x/two-speakers`, `wsa-macro`, `rx-macro` init.
- Integration role: Board selector that binds init stack to Elite-14-specific use-case graph.
- Risks: Wrapper declares two-speaker init while `Elite-14-HiFi.conf` speaker device sets `PlaybackChannels 4`; this deserves validation against actual hardware/driver mapping.
- Study notes: Potential config inconsistency worth focused runtime testing (`speaker-test`, `amixer` state checks).

## [X1E001DE-DEVKIT.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/X1E001DE-DEVKIT.conf)
- Purpose: Top-level wrapper for DEVKIT board variant.
- Important symbols/configuration: HiFi points to `DEVKIT-HiFi.conf`; includes boot volume csets.
- Dependencies: card/ctl + `wcd938x`, four-speaker `wsa884x` and `wsa-macro`, `rx-macro`.
- Integration role: Reuses CRD-class stack but delegates functional difference to DEVKIT HiFi overlay.
- Risks: If overlay removal and wrapper init diverge over time, dead controls or stale init may remain.
- Study notes: Separation of “init includes” and “device availability policy” is cleanly modeled.

## [X1E80100-CRD.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/X1E80100-CRD.conf)
- Purpose: Canonical CRD top-level wrapper.
- Important symbols/configuration: HiFi points to baseline `HiFi.conf`; boot gain initialization present.
- Dependencies: Standard card/ctl + `wcd938x` + four-speaker `wsa884x`/`wsa-macro` + `rx-macro`.
- Integration role: Reference profile likely reused by compatible OEM systems (also used for HONOR mapping via dispatcher).
- Risks: Generic profile may overexpose or mis-tune controls on near-compatible but not identical boards.
- Study notes: Treat as baseline behavior when comparing OEM-specific regressions.

## [X1E80100-EVK.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/X1E80100-EVK.conf)
- Purpose: EVK top-level wrapper, structurally identical to CRD wrapper.
- Important symbols/configuration: Same HiFi target (`HiFi.conf`) and boot volume csets.
- Dependencies: Same include chain as CRD (`card-init`, `ctl-remap`, `wcd`, `wsa`, `wsam`, `rxm`).
- Integration role: Separate board identity with shared runtime graph.
- Risks: Duplication with CRD can drift if one file is updated without the other.
- Study notes: Candidate for deduplication pattern if project accepts aliasing.

## [Xps9345-HiFi.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/Xps9345-HiFi.conf)
- Purpose: XPS 9345 machine graph with speaker playback and internal mic capture only.
- Important symbols/configuration: Verb enables WSA+VA; no RX/headphone/headset/HDMI sections; speaker set to 4 channels on `hw:${CardId},1`.
- Dependencies: `wsa884x/four-speakers`, `qcom-lpass wsa-macro`, `va-macro`.
- Integration role: Purposefully minimal graph for platform without exposed analog headset path.
- Risks: Lack of digital-output devices in UCM may limit user-visible sink options even if kernel exposes them.
- Study notes: Similar minimalism to Slim7x/Surface, but with 4-speaker topology.

## [x1e80100.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/alsa-ucm-conf/ucm2/Qualcomm/x1e80100/x1e80100.conf)
- Purpose: Master DMI dispatcher selecting the correct board wrapper for X1E80100-based systems.
- Important symbols/configuration: `Define.DMI_info` concatenates vendor/family/board; multiple `If.*` regex match blocks include specific files (`LENOVO-T14s`, `LENOVO-Slim-7x`, `MICROSOFT-Surface-Pro-12in`, Dell variants, HONOR->CRD).
- Dependencies: Runtime access to `${sys:devices/virtual/dmi/id/*}` and all referenced wrapper configs.
- Integration role: Central integration hub; determines all downstream init/use-case behavior via first matching include logic.
- Risks: Regex breadth/order can misclassify systems (e.g., broad Dell/Lenovo patterns); no explicit fallback branch shown in this snippet.
- Study notes: Highest leverage file for platform bring-up; validate DMI strings on new hardware before editing device graphs.

