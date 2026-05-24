# Research: sources/multimedia/alsa-lib/src/conf/cards/pistachio-card.conf

Source group: `group-022892-8331853b0968`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `AACI.conf`
- Purpose: ALSA card profile for ARM Primecell PL041 with front and limited surround abstractions.
- Important symbols/config: `AACI.pcm.front.!0` (`type hw`), `surround40` alias to front, `surround51.!0` as `type multi` with custom channel bindings (`0,1,3,4,2,5`).
- Dependencies: includes `front.conf`, `surround40.conf`, `surround51.conf`; references `cards.AACI.pcm.front.0`.
- Integration role: provides card-scoped PCM nodes consumed via `cards.AACI.*`.
- Risks: 5.1 is emulated from front PCM; channel reorder assumptions may mismatch user expectations.
- Study notes: good example of `multi` + `bindings` channel remap over a simpler stereo backend.

### `ATIIXP-MODEM.conf`
- Purpose: modem-specific PCM route for ATI IXP modem controller.
- Important symbols/config: `ATIIXP-MODEM.pcm.modem.!0` uses `type route`, `slave.format S16_LE`, `slave.channels 2`, `hint.show off`.
- Dependencies: includes `modem.conf`.
- Integration role: exposes hidden modem endpoint while normal audio profiles remain separate.
- Risks: unusual `ttable` (`0->1`, `1->0` set to `0`) may effectively drop/misroute one path if assumptions differ.
- Study notes: modem profiles often suppress hints and prioritize telephony-compatible fixed format.

### `ATIIXP-SPDMA.conf`
- Purpose: ATI IXP SPDMA card profile with default dmix/dsnoop, surround hooks, and IEC958.
- Important symbols/config: `ATIIXP.pcm.!default` (note namespace difference), `surround40/51` `type hooks` + `ctl_elems` (`Channel Mode`, downmix toggles), `iec958` via `type iec958` and `status [AES0..3]`.
- Dependencies: includes `front/surround*/iec958` conf fragments; depends on mixer controls being present.
- Integration role: enables software-mixed default plus hardware-control-assisted multichannel/SPDIF.
- Risks: control names are driver-version-sensitive; optional flags mitigate but behavior can degrade silently.
- Study notes: contrast with `ATIIXP.conf` where IEC958 is hooks-based instead of `iec958` plugin-based.

### `ATIIXP.conf`
- Purpose: ATI IXP profile similar to SPDMA variant but with hooks-based SPDIF control.
- Important symbols/config: `front` hw, `!default` asym dmix/dsnoop, surround hooks for `4ch/6ch`, `iec958` hooks (`AC97-SPSA`, `Default`, `Switch`).
- Dependencies: included common pcm templates; card mixer controls.
- Integration role: mainstream IXP card wiring; auto-configures multichannel/SPDIF controls before stream start.
- Risks: wrong `AC97-SPSA` value or missing controls can break SPDIF/multichannel selection.
- Study notes: recurring AC97-era pattern appears in VIA/ICH/NFORCE families too.

### `AU8810.conf`
- Purpose: basic profile for AU8810 with front and digital device.
- Important symbols/config: `front.!0` hw; `iec958.!0` points to `device 1` (AES args accepted but not explicitly applied via hooks).
- Dependencies: `front.conf`, `iec958.conf`.
- Integration role: minimal card exposure for analog + digital node.
- Risks: AES parameters are effectively unused in this definition.
- Study notes: lean config; useful baseline for detecting when hooks are intentionally omitted.

### `AU8820.conf`
- Purpose: minimal AU8820 profile.
- Important symbols/config: only `front.!0` as hw.
- Dependencies: `front.conf`.
- Integration role: exposes straightforward stereo output.
- Risks: no default/dmix profile here; behavior depends on global defaults.
- Study notes: one of the smallest card configs in this group.

### `AU8830.conf`
- Purpose: AU8830 with front, pseudo-surround alias, and SPDIF device.
- Important symbols/config: `surround40.0` aliases `front`; `iec958.!0` is hw `device 1`.
- Dependencies: `front.conf`, `surround40.conf`, `iec958.conf`.
- Integration role: gives naming compatibility for surround APIs without real channel split.
- Risks: surround alias can mislead apps into expecting discrete rear channels.
- Study notes: pattern reused in FM801/Loopback/SB-XFi surround aliases.

### `Audigy.conf`
- Purpose: Creative Audigy mapping for front/rear/center-LFE via EMU10K1 routing controls, with multi-node surround aggregates and SPDIF.
- Important symbols/config: per-PCM `hooks` on `EMU10K1 PCM Send Volume/Routing` with `private_pcm_subdevice`; `multi` for `surround40/51`; SPDIF hooks set AES, optical raw switch, routing to digital path.
- Dependencies: `front/rear/center_lfe/surround*/iec958` templates; EMU10K1 control element names.
- Integration role: translates logical channel endpoints into DSP send matrices.
- Risks: fragile against mixer control renames; wrong routing arrays cause swapped/missing channels.
- Study notes: key example of ALSA config controlling on-card DSP routing, not just hw device selection.

### `Audigy2.conf`
- Purpose: Audigy2 variant extending Audigy model with side channels and 7.1 aggregate.
- Important symbols/config: adds `side.!0`, `surround71.!0` with 4 slaves; similar EMU10K1 send control arrays; SPDIF hooks similar to Audigy.
- Dependencies: same control naming model as Audigy plus `side.conf`/`surround71.conf`.
- Integration role: full 7.1 composition from multiple stereo substreams.
- Risks: 7.1 correctness depends on all slave PCMs and control mappings being coherent.
- Study notes: compare `surround51` vs `surround71` bindings to verify channel ordering assumptions.

### `Aureon51.conf`
- Purpose: Aureon51 (Envy24HT) profile with S32_LE-centered defaults and explicit multichannel/SPDIF nodes.
- Important symbols/config: default uses `dmix/dsnoop` with `FORMAT=S32_LE`; rear/center/side mapped via `device 2` subdevices; `iec958` asym with `linear` wrapper and hooks enabling output/capture switches.
- Dependencies: included pcm templates; mixer names like `IEC958 Output Switch`.
- Integration role: aligns userspace format/mixing with Envy24HT hardware conventions.
- Risks: fixed format assumptions may fail for apps expecting auto-conversion elsewhere.
- Study notes: useful template for cards splitting analog channels across one device + subdevices.

### `Aureon71.conf`
- Purpose: Aureon71 variant extending to 7.1.
- Important symbols/config: adds `surround71.!0` hw; similar `S32_LE` defaults and SPDIF `asym+linear+hooks`.
- Dependencies: same as Aureon51 plus `surround71.conf`.
- Integration role: expands channel topology while keeping Envy24HT pattern.
- Risks: misinterpreting `device 2`/subdevice layout leads to wrong speaker mapping.
- Study notes: side/center_lfe subdevice assignment differs from Aureon51; keep both maps separate.

### `CA0106.conf`
- Purpose: CA0106 profile with dmix/dsnoop default, explicit per-pair devices, multi-channel aggregates, and SPDIF hooks.
- Important symbols/config: `rear device1`, `center_lfe device2`, `side device3`; `surround40/51/71` as `multi`; SPDIF hooks include fixed front volume `[207 207]`, switch enable, duplicated `IEC958 Playback Default` for compatibility.
- Dependencies: surround templates, mixer controls, `private_pcm_subdevice` not used here.
- Integration role: exposes full consumer multichannel topology for CA0106 cards.
- Risks: duplicated control entries can be confusing in debugging; hardcoded volume register semantics are hardware-specific.
- Study notes: comment explains `207` encoding detail (`0xff - 0x30`), useful for low-level audits.

### `CMI8338-SWIEC.conf`
- Purpose: CMI8338/8738 profile using software IEC958 subframe conversion.
- Important symbols/config: default asym dmix/dsnoop, optional rear DAC `device 1`, `surround40` via `multi master 1`; SPDIF playback uses `type iec958`, custom `preamble` values and `status [AES*]`.
- Dependencies: common front/rear/surround/iec958 templates.
- Integration role: workaround path where hardware IEC958 control is limited.
- Risks: software IEC958 framing may differ from hardware path behavior under edge formats.
- Study notes: compare with `CMI8338.conf` to see software vs control-hook SPDIF strategies.

### `CMI8338.conf`
- Purpose: CMI8338/8738 base profile without SW IEC wrapper.
- Important symbols/config: same front/default/rear/surround40 structure; SPDIF playback uses hooks setting `IEC958 Playback PCM Stream` and turning `IEC958 Loop` off.
- Dependencies: mixer controls at `device 2`.
- Integration role: standard legacy C-Media behavior with direct control programming.
- Risks: relies on exact control names; missing controls can leave loopback path incorrect.
- Study notes: retains FIXME about rear attenuator absence.

### `CMI8738-MC6.conf`
- Purpose: CMI8738 with 4/6 channel support.
- Important symbols/config: default dmix/dsnoop, rear DAC `device 1`; `surround40/51` are hooks with `Four Channel Mode=false`; SPDIF hooks like CMI8338 family.
- Dependencies: mixer element `Four Channel Mode`, SPDIF controls.
- Integration role: enables multichannel mode toggles on entry.
- Risks: if `Four Channel Mode` semantics change in driver, speaker routing can invert.
- Study notes: no 7.1 definition; explicitly 4/6-capable profile.

### `CMI8738-MC8.conf`
- Purpose: CMI8768/MC8 profile adding 8-channel and software master volume wrappers.
- Important symbols/config: pervasive `softvol` (`PCM Playback Volume`) around front/rear/surround nodes; `surround40/51/71` use hooks (`Four Channel Mode=false`); SPDIF hooks at `device 2`.
- Dependencies: softvol control creation + C-Media mixer controls.
- Integration role: provides uniform volume surface while exposing 8ch path.
- Risks: stacked softvol+dmix can complicate gain staging/clipping analysis.
- Study notes: good example of per-node softvol normalization.

### `CMI8788.conf`
- Purpose: CMI8788 profile with S32_LE default mixing and direct multichannel hw nodes.
- Important symbols/config: `!default` uses `dmix/dsnoop` with `FORMAT=S32_LE`; surround40/51/71 as hw with fixed channel counts; SPDIF hooks at `device 1`.
- Dependencies: standard surround/iec958 includes.
- Integration role: straightforward high-channel-count card profile.
- Risks: fixed S32_LE path may impact compatibility with strict-format apps.
- Study notes: alias mappings in `aliases.conf` route multiple AV* names here.

### `CS46xx.conf`
- Purpose: CS46xx profile emphasizing multi-playback hardware.
- Important symbols/config: default uses `plughw`-style `plug` over `hw`; rear hook disables `Duplicate Front`; center_lfe at `device 3`; surround40/51 via `multi`; SPDIF hooks with output switch and legacy duplicate control entry.
- Dependencies: mixer controls, surround templates.
- Integration role: exposes separated analog endpoints and SPDIF.
- Risks: default not using dmix assumes hardware capability; may differ across driver variants.
- Study notes: compatibility duplicate control blocks appear repeatedly in legacy configs.

### `EMU10K1.conf`
- Purpose: EMU10K1 (SB Live-era) advanced routing profile for front/rear/center-LFE, surround aggregates, and SPDIF.
- Important symbols/config: front is `asym` with playback hooks + direct capture; routing arrays in `EMU10K1 PCM Send Volume/Routing`; center_lfe enables headphone switches; surround built via `multi`; SPDIF hooks set default, optical raw switch, analog/digital jack.
- Dependencies: EMU10K1 mixer controls and `private_pcm_subdevice`.
- Integration role: maps logical streams into DSP send buses for analog/digital outputs.
- Risks: several controls intentionally not `lock true`; external mixer changes can disrupt routing.
- Study notes: inline comments document analog/digital jack tradeoffs on shared center/digital output.

### `EMU10K1X.conf`
- Purpose: EMU10K1X simpler descendant profile with dmix/dsnoop default and fixed device split.
- Important symbols/config: front/rear/center_lfe on devices 0/1/2; surround40/51 via `multi`; SPDIF hooks set `Analog/Digital Output Jack=0` and AES default.
- Dependencies: standard templates + control names.
- Integration role: provides classic multichannel composition without complex send matrices.
- Risks: compatibility duplication of `IEC958 Playback Default` entries can obscure active path.
- Study notes: useful contrast against full EMU10K1 complexity.

### `ENS1370.conf`
- Purpose: ENS1370 profile with dmix/dsnoop default and 4ch emulation.
- Important symbols/config: front uses `device 1`; rear hooks toggle `PCM 0 Output also on Line-In Jack` and mute `PCM Switch`; `surround40` multi with `master 1`.
- Dependencies: mixer controls and surround templates.
- Integration role: repurposes hardware/output jacks to emulate rear channels.
- Risks: line-in jack repurposing can conflict with capture expectations.
- Study notes: demonstrates how legacy cards multiplex I/O roles through controls.

### `ENS1371.conf`
- Purpose: ENS1371 profile with front/rear split and SPDIF control.
- Important symbols/config: rear `device 1` with `AC97 2ch->4ch Copy Switch=0`; surround40 as `multi`; SPDIF hooks set `IEC958 Playback PCM Stream`.
- Dependencies: mixer control names tied to AC97.
- Integration role: exposes 4ch playback plus digital node.
- Risks: header comment says ENS1370 though file is ENS1371; minor documentation mismatch risk.
- Study notes: similar topology to ENS1370 but cleaner rear-device model.

### `ES1968.conf`
- Purpose: minimal ESS Maestro2 profile.
- Important symbols/config: only `front.!0` hw.
- Dependencies: `front.conf`.
- Integration role: basic card exposure.
- Risks: no default/surround/SPDIF specialization.
- Study notes: aliases map `ESM1`/`ES1978` here.

### `Echo_Echo3G.conf`
- Purpose: Echo3G high-channel profile with subdevice-based front/rear/center/side and full surround variants.
- Important symbols/config: front/rear/center_lfe/side on `device 0` with subdevices `0/4/2/6`; surround40/41/50/51/71 assembled via `multi` bindings; SPDIF hooks on `device 1`.
- Dependencies: many surround template includes and card-local referenced PCMs.
- Integration role: composes multiple stereo hardware substreams into canonical surround layouts.
- Risks: non-standard subdevice numbering is easy to misread during debugging.
- Study notes: `surround41` and `surround50` intentionally bind only one channel from center_lfe slave.

### `FM801.conf`
- Purpose: FM801 profile with simple front/default and nominal surround names.
- Important symbols/config: `surround40` and `surround51` both alias front; SPDIF hooks only enforce `IEC958 Raw Data Playback Switch=true` (AES setting block commented out).
- Dependencies: front/default/surround/iec958 includes.
- Integration role: compatibility naming where true multichannel may be absent.
- Risks: surround aliases can produce false-positive capability for apps.
- Study notes: explicit commented AES block indicates historical control instability.

### `FWSpeakers.conf`
- Purpose: LaCie FireWire speakers profile.
- Important symbols/config: default is `plug -> dmix:CARD=...,FORMAT=S32`; front is hw.
- Dependencies: `front.conf`.
- Integration role: fixed-format playback default for FireWire speaker endpoint.
- Risks: capture path absent by design.
- Study notes: very narrow single-purpose profile.

### `FireWave.conf`
- Purpose: Griffin FireWave surround profile.
- Important symbols/config: default `plug/dmix FORMAT=S32`; `surround51` uses `route` `ttable` to reorder channels.
- Dependencies: front and surround template includes.
- Integration role: remaps ALSA standard 5.1 order to FireWave hardware order.
- Risks: channel map correctness is entirely in `ttable`; wrong assumptions produce audible swaps.
- Study notes: clear routing-table example for hardware-specific ordering.

### `GUS.conf`
- Purpose: Gravis Ultrasound profile with explicit 2ch route.
- Important symbols/config: `front.!0` `type route`, identity `ttable` to hw.
- Dependencies: `front.conf`.
- Integration role: minimal wrapper preserving route extensibility.
- Risks: none significant beyond legacy hardware limitations.
- Study notes: simple route wrapper can be extended for channel transforms later.

### `HDA-Intel.conf`
- Purpose: comprehensive Intel HDA profile (analog, SPDIF, HDMI fan-out, modem).
- Important symbols/config: front asym with playback `softvol` + hw capture; default asym with playback `dmix+softvol`, capture `dsnoop+softvol` (`Digital Capture Volume`, dB range, `route_policy copy`); surround aliases to front; `iec958` device 1 hooks with index-16 fallback and `skip_rest`; `hdmi.common` template + `hdmi.!0..10` refer mappings (`DEVICE=3..16`, `CTLINDEX=0..10`); `modem` at `device 6`, hidden.
- Dependencies: many included pcm templates (`front`, `surround*`, `iec958`, `modem`), mixer control naming across codec variants.
- Integration role: central profile for broad HDA deployments and heterogeneous outputs.
- Risks: heavy reliance on control indices/names; fallback logic helps but still codec-dependent.
- Study notes: best example of reusable `@func refer` templating and multi-endpoint HDMI scaling.

### `HdmiLpeAudio.conf`
- Purpose: Intel LPE HDMI/DP profile for multiple HDMI devices.
- Important symbols/config: `pcm.hdmi.!0/!1/!2` each hooks `IEC958 Playback Default` on device 0/1/2.
- Dependencies: card exposes corresponding hw devices and PCM control names.
- Integration role: thin digital-output wrappers with AES control programming.
- Risks: no generic default/front nodes here; integration depends on caller selecting hdmi N.
- Study notes: minimal, repetitive pattern ideal for generated templates.

### `ICE1712.conf`
- Purpose: Envy24 (ICE1712) profile using high-channel hardware and route-based logical subsets.
- Important symbols/config: default `dmix/dsnoop FORMAT=S32_LE`; front/capture route map into first 2 channels of 10/12-channel hw; surround40/51/71 route subsets; SPDIF maps playback/capture to channels 8/9 with hooks for `IEC958 Playback PCM Stream`.
- Dependencies: route plugin, large-channel hw device, SPDIF control.
- Integration role: slices pro-style multichannel hardware into consumer-facing endpoints.
- Risks: fixed channel indices assume stable driver channel ordering.
- Study notes: important for understanding “virtual endpoints over one wide PCM”.

### `ICE1724.conf`
- Purpose: Envy24HT profile with dedicated analog subdevices and routed surround order.
- Important symbols/config: default S32_LE dmix/dsnoop; rear/center/side on `device 2` subdevices; surround40/51/71 use `route` remaps (front/rear mapped to `0/1/4/5`, center/LFE to `2/3`); SPDIF asym `linear + hooks`.
- Dependencies: hardware device map, IEC958 mixer controls.
- Integration role: bridges non-standard hardware channel order to ALSA standard layouts.
- Risks: route tables are easy to break during edits; validate with speaker tests.
- Study notes: structurally close to Aureon profiles but with explicit channel remap tables.

### `ICH-MODEM.conf`
- Purpose: Intel/AMD modem endpoint definition.
- Important symbols/config: `pcm.modem.!0` is direct `hw`, `hint.show off`.
- Dependencies: `modem.conf`.
- Integration role: keeps modem PCM available but hidden from normal audio UIs.
- Risks: minimal; card/device discovery still driver-dependent.
- Study notes: consistent with other modem-only card files.

### `ICH.conf`
- Purpose: Intel ICH(1-3) profile with softvol defaults, multichannel hooks, and SPDIF controls.
- Important symbols/config: front softvol over hw; default asym (`dmix+softvol`, `dsnoop`); surround40 hooks set `Channel Mode=4ch`; surround51 uses route remap then hooks (`6ch`, `Mic As Center/LFE`, downmix off); SPDIF hooks set `AC97-SPSA=0`, default, switch.
- Dependencies: AC97-era mixer controls and included surround/iec958 templates.
- Integration role: canonical AC97 multichannel orchestration.
- Risks: old-driver compatibility controls optional; behavior can vary across kernels/codecs.
- Study notes: route remap for 5.1 (`2->4`, `3->5`, `4->2`, `5->3`) is a recurring pattern.

### `ICH4.conf`
- Purpose: Intel ICH4/5/6 profile, similar to ICH with adjusted SPDIF deviceing.
- Important symbols/config: same softvol/dmix/dsnoop structure; surround hooks for 4ch/6ch; SPDIF uses `device 4` and `AC97-SPSA=3`.
- Dependencies: same control family as ICH.
- Integration role: generation-specific tuning of the ICH model.
- Risks: device index differences (`device 4`) are easy to misconfigure in downstream overrides.
- Study notes: compare against `HDA-Intel.conf` for AC97-to-HDA transition patterns.

### `Loopback.conf`
- Purpose: profile for virtual `snd-aloop` loopback card.
- Important symbols/config: front softvol; default asym with playback `dmix+softvol`, capture `dsnoop+softvol` (`Digital Capture Volume`, dB bounds, `route_policy copy`); surround aliases to front.
- Dependencies: loopback hw card presence; standard plugins.
- Integration role: user-friendly default behavior for virtual audio routing/testing.
- Risks: surround aliases are nominal only; no true multichannel specialization.
- Study notes: mirrors HDA default style for consistency in virtual setups.

### `Maestro3.conf`
- Purpose: ESS Maestro3 profile with dmix/dsnoop default.
- Important symbols/config: default playback dmix string includes explicit `",0,0"` to choose device/subdevice.
- Dependencies: front template, dmix/dsnoop plugins.
- Integration role: ensures correct substream selection on multi-substream hardware.
- Risks: hardcoded device/subdevice assumption may not fit all card variants.
- Study notes: inline comment explains why explicit tuple is needed.

### `Makefile.am`
- Purpose: build/install manifest for `src/conf/cards`.
- Important symbols/config: `cfg_files` list, `alsadir=$(alsaconfigdir)/cards`, `alsa_DATA=$(cfg_files)`, `EXTRA_DIST=$(cfg_files)`.
- Dependencies: autotools variables and packaging pipeline.
- Integration role: authoritative list of shipped card config files and distribution inclusion.
- Risks: forgetting to add a new `.conf` here means not installed/distributed.
- Study notes: use as index to validate alias targets and repository coverage.

### `NFORCE.conf`
- Purpose: nForce profile with softvol defaults, 4/6/8ch hooks+routes, SPDIF on device 2.
- Important symbols/config: default `dmix+softvol`/`dsnoop`; surround40 hooks (`4ch`), surround51/71 route remaps + hooks (`6ch`/`8ch`); SPDIF hooks set `AC97-SPSA=0`, default, switch.
- Dependencies: AC97 mixer control names and route plugin.
- Integration role: full-feature consumer profile with multichannel remapping.
- Risks: layered route+hooks complexity increases regression surface.
- Study notes: closely parallels ICH family, extended with 7.1 path.

### `PC-Speaker.conf`
- Purpose: software-driven PC speaker playback profile.
- Important symbols/config: front softvol with `Master Playback Volume` and dB range `[-10,20]`; default asym playback via `dmix` + softvol; capture is `type null`.
- Dependencies: `front.conf`, dmix, null plugin.
- Integration role: provides usable playback endpoint where capture is unsupported.
- Risks: no capture may surprise generic full-duplex clients.
- Study notes: good example of explicit non-capture card behavior.

### `PMac.conf`
- Purpose: PowerMac profile with big-endian format defaults.
- Important symbols/config: default asym uses `dmix`/`dsnoop` with `FORMAT=S16_BE`; front hw.
- Dependencies: BE format support in stack/plugins.
- Integration role: architecture-specific format correction for legacy PPC hardware.
- Risks: endian mismatch if user overrides defaults incorrectly.
- Study notes: BE format flag is key distinguishing feature.

### `PMacToonie.conf`
- Purpose: PMac Toonie profile with softvol plus BE format defaults.
- Important symbols/config: front softvol `PCM Playback Volume`; default `dmix+softvol` and `dsnoop`, both `FORMAT=S16_BE`.
- Dependencies: softvol + BE-capable plugin chain.
- Integration role: PMac variant with explicit software volume surface.
- Risks: duplicate volume controls (hardware + softvol) can confuse users.
- Study notes: functionally PMac + softvol wrapper.

### `PS3.conf`
- Purpose: PS3 audio profile focused on playback and SPDIF control.
- Important symbols/config: front softvol hw device0; default asym playback `dmix` forced `FORMAT=S16`; SPDIF hooks set `IEC958 Playback Default` optionally.
- Dependencies: available mixer control and dmix format compatibility.
- Integration role: stable playback defaults for PS3 ALSA path.
- Risks: capture not defined in default asym block.
- Study notes: commented prior dmix string indicates historical format tuning.

### `RME9636.conf`
- Purpose: RME9636 profile with front hw and routed SPDIF pair.
- Important symbols/config: SPDIF uses `route` over 18-channel slave, mapping outputs to channels 16/17; hooks write `IEC958 Playback PCM Stream`.
- Dependencies: high-channel hw device and control presence.
- Integration role: extracts digital pair from multichannel pro interface.
- Risks: file notes invalidity for double-speed rates.
- Study notes: channel-indexed SPDIF extraction mirrors RME9652 pattern.

### `RME9652.conf`
- Purpose: RME9652 equivalent profile with larger channel count.
- Important symbols/config: SPDIF route over 26 channels, mapped to 24/25; same hooks control.
- Dependencies: same as RME9636 but different channel topology.
- Integration role: pro card digital pair exposure.
- Risks: same double-speed-rate FIXME applies.
- Study notes: compare channel counts/indices with RME9636 when auditing.

### `SB-XFi.conf`
- Purpose: Sound Blaster X-Fi profile with explicit per-function devices.
- Important symbols/config: front/rear/center_lfe/side on devices 0/1/2/3 with hints; surround aliases to front; SPDIF asym playback hooks at device 4.
- Dependencies: standard templates + device map.
- Integration role: makes multiple physical endpoints addressable while keeping simple surround aliases.
- Risks: surround aliases may not represent discrete channel routing semantics.
- Study notes: hint.device annotations aid UI/device listing behavior.

### `SI7018.conf`
- Purpose: SI7018 profile (explicitly noted as not fully hardware-accurate).
- Important symbols/config: front/rear with channel maps; rear hooks set fixed `PCM Playback Volume [24 24]`; surround40/51 via `multi`, with `surround51` reusing front again for center/lfe path; SPDIF hooks on device 1.
- Dependencies: control names and card-local references.
- Integration role: functional approximation for multichannel/spdif exposure.
- Risks: declared hardware mismatch; 5.1 mapping likely synthetic.
- Study notes: treat as compatibility profile, not authoritative topology.

### `TRID4DWAVENX.conf`
- Purpose: Trident 4D-Wave NX profile with rear-path control programming.
- Important symbols/config: rear hooks set `Rear Path`, per-subdevice front/reverb playback volumes; surround40 built with `multi`; SPDIF hooks on `device 2`.
- Dependencies: mixer controls including `private_pcm_subdevice`.
- Integration role: activates rear routing path before multi-channel use.
- Risks: forced volume values may override user mixer state unexpectedly.
- Study notes: representative of cards requiring control priming for rear output.

### `USB-Audio.conf`
- Purpose: generic and quirk-heavy USB audio master profile.
- Important symbols/config: policy maps `use_dmix`, `surround40_type`, `iec958_device`, `iec958_2_device`; per-card override blocks (e.g., Audiophile USB, Audio Advantage MicroII); generic `front/default/surround40/surround51/surround71/iec958` implemented with `@func refer`, `@func card_name`, and dynamic fallback defaults.
- Dependencies: `front/surround*/iec958` includes, dmix/dsnoop plugins, card name matching, optional mixer controls.
- Integration role: central dispatch layer selecting per-device behavior at runtime by USB card name.
- Risks: string-based card-name matching is brittle; truncated/renamed descriptors can miss quirks; many hardcoded exceptions must be maintained.
- Study notes: most important file for understanding ALSA config indirection (`refer`, dynamic key lookup, per-device override chaining).

### `VIA686A.conf`
- Purpose: VIA686A profile with basic default and experimental SPDIF control.
- Important symbols/config: default dmix/dsnoop; SPDIF hooks set `AC97-SPSA=0`, default AES, switch.
- Dependencies: AC97 controls.
- Integration role: legacy VIA baseline with digital output option.
- Risks: file comment explicitly warns SPDIF support may not work (especially AC3 passthrough).
- Study notes: risk disclaimer should be preserved in downstream docs.

### `VIA8233.conf`
- Purpose: VIA8233/8235 multichannel profile with softvol playback and hooks-driven mode switching.
- Important symbols/config: default playback `softvol` over hw (not dmix), capture dsnoop; surround40/51 on `device 1` hooks (`Channel Mode`, `Line-In As Surround`, etc.); SPDIF hooks via `subdevice 3`, with `AC97-SPSA=3` and output switch.
- Dependencies: VIA mixer controls, AC97 semantics.
- Integration role: enables multichannel and SPDIF on hardware with multi-playback capability.
- Risks: mix of device/subdevice addressing can be error-prone.
- Study notes: differs from VIA8233A in surround slot swap behavior.

### `VIA8233A.conf`
- Purpose: VIA8233A variant with dmix defaults and surround-slot handling.
- Important symbols/config: default dmix/dsnoop; surround40/51 hooks include `Swap Surround Slot` (false for 4ch, true for 6ch), plus standard channel/downmix controls; SPDIF at `device 1`.
- Dependencies: specific mixer controls including swap slot flag.
- Integration role: adapts to wiring differences in 8233A generation.
- Risks: incorrect `Swap Surround Slot` value audibly swaps channels.
- Study notes: explicit slot-swap control is main differentiator from VIA8233/VIA8237.

### `VIA8237.conf`
- Purpose: VIA8237 multichannel profile with softvol playback and routed 5.1 mapping.
- Important symbols/config: default softvol over hw + capture dsnoop; surround40 hooks on `device 1`; surround51 route remap + hooks (`6ch`, downmix controls); SPDIF hooks via `subdevice 3`.
- Dependencies: route plugin and VIA controls.
- Integration role: balances hardware multi-playback with standardized channel order.
- Risks: fewer compatibility controls than older VIA configs may reduce robustness on older drivers.
- Study notes: 5.1 remap table aligns with common ALSA order conversion.

### `VX222.conf`
- Purpose: Digigram VX222 basic analog + SPDIF profile.
- Important symbols/config: front hw; SPDIF hooks set `IEC958 Playback Default`, with compatibility duplicate (with/without `interface PCM`).
- Dependencies: `front.conf`, `iec958.conf`, control presence.
- Integration role: exposes digital control path with legacy compatibility.
- Risks: duplicated hooks can complicate diagnosing which control matched.
- Study notes: same SPDIF pattern reused in VXPocket family.

### `VXPocket.conf`
- Purpose: Digigram VXpocket profile (stereo + SPDIF control).
- Important symbols/config: front hw; SPDIF hooks with duplicate compatibility entry.
- Dependencies: same as VX222.
- Integration role: laptop-card equivalent of VX222 model.
- Risks: minimal beyond control-name compatibility.
- Study notes: nearly identical to VX222 except branding/card targeting.

### `VXPocket440.conf`
- Purpose: VXpocket440 profile with front+rear and surround40 aggregate.
- Important symbols/config: rear at `device 1`; `surround40` as `multi master 1`; SPDIF hooks with duplicate compatibility entries.
- Dependencies: `rear.conf`, `surround40.conf`, `iec958.conf`.
- Integration role: extends VXpocket family to 4-channel playback composition.
- Risks: master clock selection (`master 1`) assumptions may affect sync behavior.
- Study notes: classic two-stereo-device 4ch construction.

### `YMF744.conf`
- Purpose: Yamaha YMF744 profile with front/rear split and SPDIF.
- Important symbols/config: rear uses `device 2`; surround40 as `multi`; SPDIF hooks on `device 1` enabling switch and PCM stream AES.
- Dependencies: mixer controls + route through included templates.
- Integration role: exposes 4ch + digital output for Yamaha PCI family.
- Risks: separate device numbering (1 SPDIF, 2 rear) easy to confuse.
- Study notes: many aliases in `aliases.conf` collapse older YMF models here.

### `aliases.conf`
- Purpose: alias mapping layer from driver/card names to card config namespaces.
- Important symbols/config: numerous mappings (e.g., `Azalia -> HDA-Intel`, `aaci-pl041 -> AACI`, `VC4-HDMI -> vc4-hdmi`), plus includes of core defaults (`ctl/default.conf`, `pcm/default.conf`, `dmix.conf`, `dsnoop.conf`, `hdmi.conf`).
- Dependencies: target card config files must exist and be listed/installed.
- Integration role: first-stage indirection so heterogeneous kernel-reported names resolve to stable config trees.
- Risks: stale aliases create silent fallback/misrouting; some alias targets (outside this subset) rely on other files.
- Study notes: critical entry point when debugging “wrong card profile loaded”.

### `pistachio-card.conf`
- Purpose: custom profile for pistachio SoC card with asymmetric capture/playback wiring.
- Important symbols/config: default card arg `default "pistachio"` and `DEVICE default 2`; capture is `type multi` from fixed `"hw:0,4"` with `channels 12`, binding only channels 4/5; playback is hw with selectable device.
- Dependencies: specific OpenWrt-era device numbering shown in comments.
- Integration role: adapts unusual SoC DAI topology to a practical default PCM.
- Risks: hardcoded capture source `"hw:0,4"` and sparse channel binding are highly platform-specific.
- Study notes: comment block contains broken line wraps in URLs; content still documents expected device map.

### `vc4-hdmi.conf`
- Purpose: VC4 HDMI profile using software IEC958 subframe conversion.
- Important symbols/config: `pcm.hdmi.!0` `type iec958` with `IEC958_SUBFRAME_LE`, hook writing `IEC958 Playback Default`, `status [AES*]`, `hdmi_mode true`; default playback wraps it in `plug + softvol` with explicit AES default constants.
- Dependencies: hw device 0, control element availability, iec958 plugin.
- Integration role: provides HDMI-ready digital framing and user-friendly default playback node.
- Risks: AES constants are fixed policy defaults; nonstandard sinks may need overrides.
- Study notes: strong example of software IEC958 path plus explicit policy metadata in concat string.

