# Research: sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_multich_s32.conf

Source group: `group-026198-eb3f46cacc42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/aria_controls_capture.conf`
- **Purpose/role:** Declares capture-side control block for `aria` benchmark widget.
- **Key symbols/config:** Active `bytes."1"` control named `'$ANALOG_CAPTURE_PCM ARIA bytes'`; `IncludeByKey.BENCH_ARIA_PARAMS` maps `passthrough`, `param_1..3` to component config files.
- **Dependencies/risks/study notes:** Depends on `include/components/aria/*.conf` and bench key selection; mixer/enum controls are stubbed (commented), so only bytes tuning is currently exposed.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/aria_controls_playback.conf`
- **Purpose/role:** Playback counterpart of ARIA control definition.
- **Key symbols/config:** `bytes."1"` named `'$ANALOG_PLAYBACK_PCM ARIA bytes'` with same `BENCH_ARIA_PARAMS` key map as capture.
- **Dependencies/risks/study notes:** Same param-file dependency and commented mixer/enum stubs; ensure user-space selects valid key strings to load intended ARIA profile.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/aria_route.conf`
- **Purpose/role:** Connects host-copier ↔ `aria` widget ↔ DAI copier for both playback and capture.
- **Key symbols/config:** Uses `$BENCH_PLAYBACK_HOST_PIPELINE`, `$BENCH_CAPTURE_HOST_PIPELINE`, `$BENCH_*_DAI_COPIER`; widget instance names `aria.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Route naming must match widget indices declared elsewhere; variable mismatch breaks graph linking at topology compile/load.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/aria_s24.conf`
- **Purpose/role:** Full ARIA benchmark pipeline variant for 24-bit format.
- **Key symbols/config:** Two widgets `Object.Widget.aria.1/2`; both include `one_input_output_format_s24.conf`; playback/capture controls included separately.
- **Dependencies/risks/study notes:** Pulls `host_gateway_pipelines_s24.conf` and `aria_route.conf`; no s16/s32 variant shown here, so coverage for ARIA appears explicit to s24 in this manifest slice.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/asrc_route.conf`
- **Purpose/role:** Standard bench routing for `asrc` component.
- **Key symbols/config:** Same four-leg route pattern; node names `asrc.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Must align with ASRC widget naming and pipeline IDs; routing is symmetric but ASRC behavior differs by per-widget mode settings in format files.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/asrc_s16.conf`
- **Purpose/role:** ASRC benchmark topology for 16-bit path with explicit mode/rate behavior.
- **Key symbols/config:** Playback widget `operation_mode 1`, `rate_out 48000`; capture widget `operation_mode 2`, `rate_out 0`; includes SRC conversion component snippets.
- **Dependencies/risks/study notes:** Uses `host_gateway_pipelines_src_s16.conf`; comments describe push/pull mode intent. `rate_out 0` relies on sink-defined rate and can be misread if downstream expectations are fixed.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/asrc_s24.conf`
- **Purpose/role:** 24-bit ASRC benchmark variant.
- **Key symbols/config:** Same `operation_mode` and rate policy as s16; uses `src_format_s24_convert_to/from_48k.conf`.
- **Dependencies/risks/study notes:** Requires matching SRC format include files and src host gateway config; semantics identical across bit-depth variants, only format adapters differ.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/asrc_s32.conf`
- **Purpose/role:** 32-bit ASRC benchmark variant.
- **Key symbols/config:** Same `operation_mode 1/2`, `rate_out 48000/0`; s32 conversion includes.
- **Dependencies/risks/study notes:** Integration parity with s16/s24; verify host gateway s32 SRC include supports intended input/output formats.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/bench_comp_generate.sh`
- **Purpose/role:** Generator script for bench component topology fragments (`*_s16/s24/s32`, route, playback/capture controls).
- **Key symbols/config:** Functions `generate_comp`, `generate_route`, `generate_playback_controls`, `generate_capture_controls`; argument `comp` controls file names and macro names (`${comp^^}` for uppercase keys).
- **Dependencies/risks/study notes:** Template defaults comment out most controls except stubs; many checked-in files are edited post-generation. Regeneration can overwrite manual changes if not reapplied.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_control_bytes_capture.conf`
- **Purpose/role:** Capture bytes control for `dcblock`.
- **Key symbols/config:** `Object.Control.bytes."1"` with name `'$ANALOG_CAPTURE_PCM DCBLOCK bytes'`; `BENCH_DCBLOCK_PARAMS` includes `default`.
- **Dependencies/risks/study notes:** Hard-depends on `include/components/dcblock/default.conf`; single-key map keeps selection simple but limits runtime profile options.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_control_bytes_playback.conf`
- **Purpose/role:** Playback bytes control for `dcblock`.
- **Key symbols/config:** Same structure as capture, playback control name string.
- **Dependencies/risks/study notes:** Same single default profile dependency; capture/playback symmetry reduces integration drift risk.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_route.conf`
- **Purpose/role:** Standard route wiring for dcblock widget pair.
- **Key symbols/config:** Node naming `dcblock.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Must match widget object names in `dcblock_s*.conf`.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_s16.conf`
- **Purpose/role:** 16-bit dcblock pipeline definition.
- **Key symbols/config:** Playback/capture widgets include `one_input_output_format_s16.conf` and dedicated dcblock control-byte include files.
- **Dependencies/risks/study notes:** Uses generic host gateway s16 and `dcblock_route.conf`; stable auto-generated pattern.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_s24.conf`
- **Purpose/role:** 24-bit dcblock pipeline.
- **Key symbols/config:** Same structure as s16, with `one_input_output_format_s24.conf`.
- **Dependencies/risks/study notes:** Requires 24-bit host gateway and route parity.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dcblock_s32.conf`
- **Purpose/role:** 32-bit dcblock pipeline.
- **Key symbols/config:** Uses `one_input_output_format_s32.conf`.
- **Dependencies/risks/study notes:** Same integration model; verify runtime component supports full 32-bit path.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_controls_capture.conf`
- **Purpose/role:** Rich capture-side controls for Dolby DAX processing.
- **Key symbols/config:** Multiple `mixer` controls (switch/switch CP/switch CTC/volume), two `enum` controls (profile/device), and bytes tuning with `max 8192` including `components/dax/default.conf`.
- **Dependencies/risks/study notes:** Unlike template defaults, controls are active and numerous; naming includes “Playback” terms even in capture file, worth validating against UCM/user-space expectations.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_controls_playback.conf`
- **Purpose/role:** Playback-side DAX control exposure.
- **Key symbols/config:** Same mixer/enum/bytes set as capture, with playback PCM token.
- **Dependencies/risks/study notes:** Large bytes payload (`max 8192`) implies bigger control transactions; profile/device enums require coherent firmware-side enum mapping.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_route.conf`
- **Purpose/role:** Routing for `dolby-dax` bench graph.
- **Key symbols/config:** Standard four-route pattern with `dolby-dax.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Hyphenated component name must match object naming exactly; typos here are easy to miss.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_s16.conf`
- **Purpose/role:** Dolby DAX 16-bit bench topology.
- **Key symbols/config:** Includes one-input/one-output s16 format and DAX playback/capture controls.
- **Dependencies/risks/study notes:** Uses standard host gateway s16 plus DAX route; behavior heavily control-driven.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_s24.conf`
- **Purpose/role:** Dolby DAX 24-bit variant.
- **Key symbols/config:** Same topology skeleton; s24 format include.
- **Dependencies/risks/study notes:** Same control definitions reused across formats, so profile data must be format-compatible.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/dolby-dax_s32.conf`
- **Purpose/role:** Dolby DAX 32-bit variant.
- **Key symbols/config:** Uses `one_input_output_format_s32.conf`; same controls and route includes.
- **Dependencies/risks/study notes:** Consistency with s16/s24 simplifies maintenance; runtime validation still needed for wide-format payload compatibility.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_controls_capture.conf`
- **Purpose/role:** Capture DRC control set with profile selection and enable switch.
- **Key symbols/config:** `bytes."1"` + `IncludeByKey.BENCH_DRC_PARAMS` (`default`, `enabled`, `passthrough`, `default_speaker_mic` -> `dmic_default.conf`); `mixer."1"` switch.
- **Dependencies/risks/study notes:** Key names diverge by path between capture/playback (`dmic_default` vs speaker default); wrong key choice can apply unsuitable tuning.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_controls_playback.conf`
- **Purpose/role:** Playback DRC controls.
- **Key symbols/config:** Same map, but `default_speaker_mic` points to `speaker_default.conf`.
- **Dependencies/risks/study notes:** Capture/playback asymmetry is intentional; keep in mind when scripting control automation across both directions.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_route.conf`
- **Purpose/role:** Standard route for DRC widget pair.
- **Key symbols/config:** `drc.<pipeline>.1/2` graph nodes.
- **Dependencies/risks/study notes:** No special routing behavior; primary variation is control/profile data.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_s16.conf`
- **Purpose/role:** 16-bit DRC benchmark file.
- **Key symbols/config:** Two widgets with s16 format include and drc control includes.
- **Dependencies/risks/study notes:** Relies on `host_gateway_pipelines_s16.conf`; processing behavior largely parameterized via controls.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_s24.conf`
- **Purpose/role:** 24-bit DRC benchmark file.
- **Key symbols/config:** Same pattern with s24 format.
- **Dependencies/risks/study notes:** Keep DRC profile files format-agnostic or provide alternatives if needed.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/drc_s32.conf`
- **Purpose/role:** 32-bit DRC benchmark file.
- **Key symbols/config:** Same structural pattern with s32 format include.
- **Dependencies/risks/study notes:** Route/gateway are generic; risk centers on DRC bytes profile correctness.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_control_bytes_capture.conf`
- **Purpose/role:** Capture EQFIR bytes control with selectable presets.
- **Key symbols/config:** `BENCH_EQFIR_PARAMS` keys: `default`, `flat`, `loudness`, `midboost`, `passthrough`.
- **Dependencies/risks/study notes:** `default` maps to `passthrough.conf`; intentional but easy to misinterpret as a tuned default.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_control_bytes_playback.conf`
- **Purpose/role:** Playback EQFIR control equivalent.
- **Key symbols/config:** Same key map and file targets as capture.
- **Dependencies/risks/study notes:** Consistent key-space across directions helps tooling reuse.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_route.conf`
- **Purpose/role:** Route definitions for EQFIR bench pipelines.
- **Key symbols/config:** Uses `eqfir.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Standard generated route; no component-specific exceptions.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_s16.conf`
- **Purpose/role:** 16-bit EQFIR widget pair and supporting includes.
- **Key symbols/config:** Includes s16 format and EQFIR bytes control includes.
- **Dependencies/risks/study notes:** Host gateway and route are generic; runtime profile selection determines actual EQ behavior.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_s24.conf`
- **Purpose/role:** 24-bit EQFIR topology.
- **Key symbols/config:** `one_input_output_format_s24.conf` plus EQFIR controls.
- **Dependencies/risks/study notes:** Same control payloads reused; confirm payload compatibility with 24-bit processing path.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqfir_s32.conf`
- **Purpose/role:** 32-bit EQFIR topology.
- **Key symbols/config:** s32 one-in/one-out format include.
- **Dependencies/risks/study notes:** Same integration pattern as other formats.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_control_bytes_capture.conf`
- **Purpose/role:** Capture EQIIR bytes control with broad preset catalog.
- **Key symbols/config:** `BENCH_EQIIR_PARAMS` includes tonal presets (`bandpass`, `bassboost`, `flat`, `loudness`, `passthrough`) plus high-pass variants at 20/50/100 Hz.
- **Dependencies/risks/study notes:** Large key-set increases flexibility and validation burden; key names must match exactly for IncludeByKey lookup.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_control_bytes_playback.conf`
- **Purpose/role:** Playback EQIIR control set.
- **Key symbols/config:** Mirror of capture key map and include files.
- **Dependencies/risks/study notes:** Shared preset namespace reduces divergence risk.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_route.conf`
- **Purpose/role:** Routing for EQIIR widgets.
- **Key symbols/config:** Standard four edges with `eqiir.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Must align with `eqiir_s*.conf` naming.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_s16.conf`
- **Purpose/role:** 16-bit EQIIR benchmark topology.
- **Key symbols/config:** One-in/one-out s16 format; capture/playback control includes.
- **Dependencies/risks/study notes:** Same component control files drive behavior across all bit-depth variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_s24.conf`
- **Purpose/role:** 24-bit EQIIR topology.
- **Key symbols/config:** Uses s24 format include.
- **Dependencies/risks/study notes:** Standard bench integration skeleton.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/eqiir_s32.conf`
- **Purpose/role:** 32-bit EQIIR topology.
- **Key symbols/config:** Uses s32 format include.
- **Dependencies/risks/study notes:** Same route and host gateway coupling as sibling files.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_controls_capture.conf`
- **Purpose/role:** Capture gain controls.
- **Key symbols/config:** Active `mixer."1"` volume control; bytes/enum templates commented.
- **Dependencies/risks/study notes:** Only scalar volume exposed; no profile-bytes path unless manually enabled.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_controls_playback.conf`
- **Purpose/role:** Playback gain controls.
- **Key symbols/config:** Mirrors capture: active volume mixer only.
- **Dependencies/risks/study notes:** Minimal control surface simplifies usage but limits benchmark scenarios.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_route.conf`
- **Purpose/role:** Standard route for gain processing path.
- **Key symbols/config:** Node names `gain.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Generated pattern, no custom pathing.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_s16.conf`
- **Purpose/role:** 16-bit gain component benchmark.
- **Key symbols/config:** s16 one-in/one-out format; gain controls included.
- **Dependencies/risks/study notes:** Uses default gateway and route includes.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_s24.conf`
- **Purpose/role:** 24-bit gain benchmark variant.
- **Key symbols/config:** s24 format include with same control file.
- **Dependencies/risks/study notes:** Behavior likely linear gain; config complexity low.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/gain_s32.conf`
- **Purpose/role:** 32-bit gain benchmark variant.
- **Key symbols/config:** s32 format include, same route and control structure.
- **Dependencies/risks/study notes:** Same caveat: only mixer control active.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_multich_s32.conf`
- **Purpose/role:** Multi-channel host gateway definition (32-bit internal path) for playback/capture.
- **Key symbols/config:** Playback accepts 21 input formats (1/2/3/4/5/6/8 channels × 16/24/32 valid depth), emits 7 outputs (32/32 for channel sets); capture inverse mapping (7 inputs, 21 outputs) with channel cfg/map macros.
- **Dependencies/risks/study notes:** Heavy dependency on channel config/map constants and exact `num_*_audio_formats` counts; count mismatch is a high-risk parse/runtime issue.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s16.conf`
- **Purpose/role:** Baseline host gateway for s16 benchmark pipelines.
- **Key symbols/config:** Playback accepts 16/24/32-in but outputs 16-bit; capture input fixed 16-bit and can output 16/24/32 formats.
- **Dependencies/risks/study notes:** Conversion flexibility is in host-copier format tables; keep `num_input_audio_formats`/`num_output_audio_formats` synchronized with list length.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s16_16k.conf`
- **Purpose/role:** s16 host gateway constrained to 16 kHz operation.
- **Key symbols/config:** Same depth options as s16 file, plus explicit `in_rate`/`out_rate 16000`.
- **Dependencies/risks/study notes:** Used by MFCC/mel pipelines; hard rate constraint can reject non-16k streams by design.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s24.conf`
- **Purpose/role:** Baseline host gateway for 24-bit-valid pipelines.
- **Key symbols/config:** Playback output fixed to 32-bit container with 24 valid bits; capture input expects same and outputs 16/24/32.
- **Dependencies/risks/study notes:** Explicit 24-in-32 container semantics are important for userspace format negotiation.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s24_16k.conf`
- **Purpose/role:** 24-bit-valid host gateway with 16 kHz fixed rate.
- **Key symbols/config:** s24 container semantics plus `*_rate 16000` in all listed formats.
- **Dependencies/risks/study notes:** Same profile as s24 but narrow rate acceptance.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s32.conf`
- **Purpose/role:** Baseline host gateway for full 32-bit path.
- **Key symbols/config:** Playback output fixed 32/32; capture input fixed 32/32 and outputs 16/24/32.
- **Dependencies/risks/study notes:** Useful for components expecting 32-bit internal precision; format list count consistency remains critical.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_s32_16k.conf`
- **Purpose/role:** 32-bit host gateway fixed at 16 kHz.
- **Key symbols/config:** Adds explicit 16k rates to all format entries.
- **Dependencies/risks/study notes:** Companion for 16k-only DSP chains.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_src_s16.conf`
- **Purpose/role:** Host gateway profile tailored for SRC/ASRC scenarios targeting s16 output.
- **Key symbols/config:** Delegates format tables to included converter snippets: `src_format_sxx_to_s16_convert.conf` and `src_format_s16_to_sxx_convert.conf`.
- **Dependencies/risks/study notes:** Centralizes SRC format policy in component include files; missing include breaks many SRC topologies.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_src_s24.conf`
- **Purpose/role:** SRC host gateway profile for 24-bit-valid path.
- **Key symbols/config:** Includes `src_format_sxx_to_s24_convert.conf` and reverse.
- **Dependencies/risks/study notes:** Same delegation model; maintain paired forward/reverse conversion includes together.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/host_gateway_pipelines_src_s32.conf`
- **Purpose/role:** SRC host gateway profile for 32-bit path.
- **Key symbols/config:** Includes `src_format_sxx_to_s32_convert.conf` and reverse.
- **Dependencies/risks/study notes:** Shared by `src` and `src_lite` s32 files; drift affects both components.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_controls_capture.conf`
- **Purpose/role:** Capture controls for IGO noise reduction, including raw bytes payload.
- **Key symbols/config:** `bytes."1"` embeds explicit IPC4-like hex blob in `Object.Base.data.1`; `mixer."1"` enable switch.
- **Dependencies/risks/study notes:** Large inline binary-style data is brittle to manual edits; comment indicates origin from topology1 m4 capture template.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_controls_playback.conf`
- **Purpose/role:** Playback controls for IGO NR with same raw parameter payload.
- **Key symbols/config:** Same embedded bytes sequence and enable mixer; playback name token.
- **Dependencies/risks/study notes:** Duplication between capture/playback raises consistency risk if one payload changes.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_route.conf`
- **Purpose/role:** Standard route for `igo_nr` widgets.
- **Key symbols/config:** `igo_nr.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Route template only; functional behavior driven by control blob + enable mixer.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_s16.conf`
- **Purpose/role:** 16-bit IGO NR benchmark definition.
- **Key symbols/config:** s16 one-in/out format include and igo_nr control includes.
- **Dependencies/risks/study notes:** Uses generic host gateway s16 and igo_nr route.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_s24.conf`
- **Purpose/role:** 24-bit IGO NR benchmark definition.
- **Key symbols/config:** s24 format include plus same control files.
- **Dependencies/risks/study notes:** Shared control payload may need validation against 24-bit path assumptions.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/igo_nr_s32.conf`
- **Purpose/role:** 32-bit IGO NR benchmark definition.
- **Key symbols/config:** s32 format include; route/control structure same as siblings.
- **Dependencies/risks/study notes:** Minimal topology differences across formats.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_controls_capture.conf`
- **Purpose/role:** Capture control bytes for level multiplier component.
- **Key symbols/config:** Active bytes control maps `BENCH_LEVEL_MULTIPLIER_PARAMS.default` to `gain_0_db.conf`.
- **Dependencies/risks/study notes:** Only default profile provided; no runtime alternative levels unless key map expanded.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_controls_playback.conf`
- **Purpose/role:** Playback control bytes for level multiplier.
- **Key symbols/config:** Same default-only key map and naming adjusted to playback PCM.
- **Dependencies/risks/study notes:** Commented mixer/enum placeholders indicate potential future control expansion.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_route.conf`
- **Purpose/role:** Route for level_multiplier widgets.
- **Key symbols/config:** Uses `level_multiplier.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Follows generated route template.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_s16.conf`
- **Purpose/role:** s16 level multiplier topology.
- **Key symbols/config:** Includes s16 format + playback/capture controls + s16 host gateway + route.
- **Dependencies/risks/study notes:** Straightforward template integration.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_s24.conf`
- **Purpose/role:** s24 level multiplier topology.
- **Key symbols/config:** Same skeleton with s24 format include.
- **Dependencies/risks/study notes:** No component-specific overrides beyond control bytes.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/level_multiplier_s32.conf`
- **Purpose/role:** s32 level multiplier topology.
- **Key symbols/config:** Same pattern with s32 format include.
- **Dependencies/risks/study notes:** Route/gateway reuse keeps maintenance low.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_controls_capture.conf`
- **Purpose/role:** Capture controls for MFCC component.
- **Key symbols/config:** Bytes control with keys `default` and `mel80` under `BENCH_MFCC_PARAMS`.
- **Dependencies/risks/study notes:** Intended for feature-extraction configs; ensure matching 16k pipeline includes where MFCC expects narrowband rates.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_controls_playback.conf`
- **Purpose/role:** Playback MFCC controls.
- **Key symbols/config:** Same two-key bytes map (`default`, `mel80`).
- **Dependencies/risks/study notes:** Symmetric with capture; typically control-driven profile selection only.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_route.conf`
- **Purpose/role:** Routing for MFCC component in bench graph.
- **Key symbols/config:** `mfcc.<pipeline>.1/2` route nodes.
- **Dependencies/risks/study notes:** Standard route template.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_s16.conf`
- **Purpose/role:** MFCC s16 topology fixed to 16 kHz path.
- **Key symbols/config:** Uses `one_input_output_format_s16_16k.conf` and `host_gateway_pipelines_s16_16k.conf`.
- **Dependencies/risks/study notes:** Explicit 16k operation is key integration constraint.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_s24.conf`
- **Purpose/role:** MFCC s24-in-32 topology at 16 kHz.
- **Key symbols/config:** Includes `one_input_output_format_s24_16k.conf` and `host_gateway_pipelines_s24_16k.conf`.
- **Dependencies/risks/study notes:** Same MFCC controls reused; container semantics plus fixed rate matter for compatibility.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfcc_s32.conf`
- **Purpose/role:** MFCC s32 topology at 16 kHz.
- **Key symbols/config:** Uses `one_input_output_format_s32_16k.conf` and `host_gateway_pipelines_s32_16k.conf`.
- **Dependencies/risks/study notes:** Fixed-rate constraint maintained across all MFCC variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfccmel_s16.conf`
- **Purpose/role:** MFCC-Mel alias variant; content matches `mfcc_s16.conf`.
- **Key symbols/config:** Same widget name `mfcc`, same 16k s16 includes and route.
- **Dependencies/risks/study notes:** Duplicate topology file suggests naming-level variant only; risk of divergence if one file is edited independently later.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfccmel_s24.conf`
- **Purpose/role:** MFCC-Mel 24-bit alias variant.
- **Key symbols/config:** Identical structure to `mfcc_s24.conf`.
- **Dependencies/risks/study notes:** Duplicate maintenance risk same as s16 alias.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/mfccmel_s32.conf`
- **Purpose/role:** MFCC-Mel 32-bit alias variant.
- **Key symbols/config:** Identical to `mfcc_s32.conf`.
- **Dependencies/risks/study notes:** Keep synchronized with MFCC base files to avoid inconsistent behavior by filename selection.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_controls_capture.conf`
- **Purpose/role:** Capture-side MICSEL bytes control.
- **Key symbols/config:** `BENCH_MICSEL_PARAMS` keys `passthrough` and `default`; default points to `upmix_stereo_to_71.conf`.
- **Dependencies/risks/study notes:** Capture default implies upmix behavior; verify this aligns with intended benchmark direction.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_controls_playback.conf`
- **Purpose/role:** Playback-side MICSEL bytes control.
- **Key symbols/config:** `default` maps to `downmix_71_to_stereo_with_lfe.conf`; `passthrough` available.
- **Dependencies/risks/study notes:** Playback default does opposite transform vs capture; this directional asymmetry is deliberate but easy to misuse.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_hda_route.conf`
- **Purpose/role:** HDA-specific route wiring for MICSEL test path.
- **Key symbols/config:** Uses explicit `dai-copier.HDA.$HDA_ANALOG_DAI_NAME.*` endpoints and fixed widget indices `micsel.1.1` / `micsel.3.2`.
- **Dependencies/risks/study notes:** Platform-specific dependency on HDA DAI naming; not interchangeable with generic `$BENCH_*_DAI_COPIER` routes.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_multich_s32.conf`
- **Purpose/role:** Multi-channel MICSEL topology for s32, including explicit channel format matrices.
- **Key symbols/config:** Playback widget index `1` accepts 1/2/3/4/5/6/8-ch 32-bit and outputs stereo; capture widget index `3` accepts stereo and can output 1/2/3/4/5/6/8-ch; includes multich host gateway and generic micsel route.
- **Dependencies/risks/study notes:** Complex channel map/config declarations and format counts are error-prone; index values are fixed literal numbers (not bench macros) and must match route file expectations.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_route.conf`
- **Purpose/role:** Generic route for MICSEL bench topologies using bench pipeline macros.
- **Key symbols/config:** `micsel.$BENCH_PLAYBACK_HOST_PIPELINE.1` and `micsel.$BENCH_CAPTURE_HOST_PIPELINE.2`.
- **Dependencies/risks/study notes:** Works for macro-indexed variants; differs from HDA/fixed-index flavor.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_s16.conf`
- **Purpose/role:** s16 MICSEL pipeline.
- **Key symbols/config:** Widgets use fixed indices `1` and `3` and include one-input/one-output s16 format plus respective controls.
- **Dependencies/risks/study notes:** Uses generic route/gateway; fixed indices differ from many other components that use bench macros directly.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_s24.conf`
- **Purpose/role:** s24 MICSEL pipeline.
- **Key symbols/config:** Same fixed-index pattern with s24 format include.
- **Dependencies/risks/study notes:** Control defaults imply downmix/upmix behavior, not pass-through.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/micsel_s32.conf`
- **Purpose/role:** s32 MICSEL pipeline.
- **Key symbols/config:** Same structure using s32 format include.
- **Dependencies/risks/study notes:** For multichannel tests, `micsel_multich_s32.conf` is the richer variant.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_controls_capture.conf`
- **Purpose/role:** Capture controls for multiband DRC.
- **Key symbols/config:** Active bytes control with `BENCH_DRC_MULTIBAND_PARAMS.default`, plus enable mixer.
- **Dependencies/risks/study notes:** Single default profile only; profile tuning expansion would require key map updates.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_controls_playback.conf`
- **Purpose/role:** Playback controls for multiband DRC.
- **Key symbols/config:** Same bytes+enable model as capture.
- **Dependencies/risks/study notes:** Symmetric control surface; enum unused/commented.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_route.conf`
- **Purpose/role:** Route for multiband_drc widget pair.
- **Key symbols/config:** Standard four route entries.
- **Dependencies/risks/study notes:** Naming must match `Object.Widget.multiband_drc.*`.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_s16.conf`
- **Purpose/role:** s16 multiband DRC topology.
- **Key symbols/config:** s16 format include + control includes + host gateway + route.
- **Dependencies/risks/study notes:** Generated skeleton, processing customized via control payload.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_s24.conf`
- **Purpose/role:** s24 multiband DRC topology.
- **Key symbols/config:** Uses s24 one-in/one-out format include.
- **Dependencies/risks/study notes:** Same integration pattern as s16.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/multiband_drc_s32.conf`
- **Purpose/role:** s32 multiband DRC topology.
- **Key symbols/config:** Uses s32 format include.
- **Dependencies/risks/study notes:** No special per-format overrides.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s16.conf`
- **Purpose/role:** Reusable format snippet for single in/out 16-bit component I/O.
- **Key symbols/config:** `num_input_audio_formats 1`, `num_output_audio_formats 1`, 16/16 bit-depth fields.
- **Dependencies/risks/study notes:** No rate/channel fields here; defaults come from broader topology context.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s16_16k.conf`
- **Purpose/role:** 16-bit one-in/one-out snippet with explicit 16 kHz.
- **Key symbols/config:** Adds `in_rate`/`out_rate 16000`.
- **Dependencies/risks/study notes:** Used where algorithm requires fixed 16k (e.g., MFCC variants).

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s24.conf`
- **Purpose/role:** One-in/one-out format snippet for 24-bit-valid (in 32-bit container) paths.
- **Key symbols/config:** Input/output `bit_depth 32`, `valid_bit_depth 24`.
- **Dependencies/risks/study notes:** Container vs valid-depth distinction is critical for format negotiation.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s24_16k.conf`
- **Purpose/role:** 24-bit-valid one-in/one-out snippet constrained to 16 kHz.
- **Key symbols/config:** Same 32/24 depth mapping plus rate fields at 16000.
- **Dependencies/risks/study notes:** Complements 16k-specific algorithm pipelines.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s32.conf`
- **Purpose/role:** One-in/one-out full 32-bit snippet.
- **Key symbols/config:** Input/output both 32/32 valid depth.
- **Dependencies/risks/study notes:** Minimal and reusable across many component wrappers.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/one_input_output_format_s32_16k.conf`
- **Purpose/role:** Full 32-bit one-in/one-out with fixed 16 kHz.
- **Key symbols/config:** 32/32 + `in_rate`/`out_rate 16000`.
- **Dependencies/risks/study notes:** Used in 16k-targeted 32-bit algorithm variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_controls_capture.conf`
- **Purpose/role:** Capture RTNR controls with separate bytes/data payloads and enable switch.
- **Key symbols/config:** `bytes."1"` (`default_bytes.conf`), `bytes."2"` (`default_data.conf`) via same `BENCH_RTNR_PARAMS` key, plus `mixer."1"` enable.
- **Dependencies/risks/study notes:** Two distinct payload controls imply multi-step configuration; ordering/consistency may matter during runtime updates.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_controls_playback.conf`
- **Purpose/role:** Playback RTNR controls mirroring capture.
- **Key symbols/config:** Same two-byte-control + enable mixer pattern.
- **Dependencies/risks/study notes:** Keep bytes/data files synchronized across capture/playback if algorithm expects common tuning set.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_route.conf`
- **Purpose/role:** Routing for RTNR widget pair.
- **Key symbols/config:** Standard route edges with `rtnr.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Generated template; no explicit RTNR-specific graph exceptions.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_s16.conf`
- **Purpose/role:** s16 RTNR topology.
- **Key symbols/config:** Includes s16 format and RTNR control files.
- **Dependencies/risks/study notes:** Uses generic s16 host gateway and route include.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_s24.conf`
- **Purpose/role:** s24 RTNR topology.
- **Key symbols/config:** Uses s24 one-in/out format include.
- **Dependencies/risks/study notes:** Same control files reused across formats.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/rtnr_s32.conf`
- **Purpose/role:** s32 RTNR topology.
- **Key symbols/config:** Uses s32 format include and same route/control includes.
- **Dependencies/risks/study notes:** Integration remains template-driven.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_controls_capture.conf`
- **Purpose/role:** Capture controls for sound dose component with multiple dedicated byte controls.
- **Key symbols/config:** Four bytes controls: setup (`max 44`, key-selectable sensitivity), volume (`max 44`), gain (`max 44`), data (`max 256` init blob).
- **Dependencies/risks/study notes:** Multiple payload endpoints increase complexity; control size maxima should match firmware parser expectations.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_controls_playback.conf`
- **Purpose/role:** Playback sound dose controls, same multi-bytes design.
- **Key symbols/config:** Same four bytes controls and max sizes, playback naming.
- **Dependencies/risks/study notes:** Runtime init may require setting several controls, not a single profile key.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_route.conf`
- **Purpose/role:** Route mapping for sound_dose widgets.
- **Key symbols/config:** Standard bench route structure using `sound_dose.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** No special routing overrides.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_s16.conf`
- **Purpose/role:** s16 sound_dose topology.
- **Key symbols/config:** Includes s16 one-in/out format and sound_dose control files.
- **Dependencies/risks/study notes:** Control-rich component on top of standard route/gateway skeleton.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_s24.conf`
- **Purpose/role:** s24 sound_dose topology.
- **Key symbols/config:** Uses s24 format include.
- **Dependencies/risks/study notes:** Same control files reused across formats.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/sound_dose_s32.conf`
- **Purpose/role:** s32 sound_dose topology.
- **Key symbols/config:** Uses s32 format include.
- **Dependencies/risks/study notes:** Integration complexity is mainly in control payload sequencing.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_lite_route.conf`
- **Purpose/role:** Route file for `src_lite` component.
- **Key symbols/config:** Standard route node names `src_lite.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Similar graph shape to `src`; functional differences are in component implementation, not route.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_lite_s16.conf`
- **Purpose/role:** s16 sample-rate conversion (`src_lite`) topology.
- **Key symbols/config:** Playback `rate_out 48000`; capture `rate_in 48000`; uses s16 convert-to/from-48k includes and SRC host gateway.
- **Dependencies/risks/study notes:** Fixed 48k anchor rate; correct behavior depends on host gateway conversion includes.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_lite_s24.conf`
- **Purpose/role:** s24 `src_lite` topology.
- **Key symbols/config:** Same fixed-rate pattern with s24 conversion include files.
- **Dependencies/risks/study notes:** Equivalent structure to s16/s32 variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_lite_s32.conf`
- **Purpose/role:** s32 `src_lite` topology.
- **Key symbols/config:** `rate_out/rate_in` fixed at 48000 with s32 conversion snippets.
- **Dependencies/risks/study notes:** Shared host gateway SRC s32 include couples this file to central conversion tables.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_route.conf`
- **Purpose/role:** Route file for `src` component.
- **Key symbols/config:** Standard four edges using `src.<pipeline>.1/2`.
- **Dependencies/risks/study notes:** Identical routing style to src_lite route.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_s16.conf`
- **Purpose/role:** s16 `src` topology with fixed 48k conversion anchor.
- **Key symbols/config:** Playback `rate_out 48000`, capture `rate_in 48000`, conversion includes for s16 path.
- **Dependencies/risks/study notes:** Near-duplicate of `src_lite_s16.conf` in structure; distinction likely component implementation outside this snippet.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_s24.conf`
- **Purpose/role:** s24 `src` topology.
- **Key symbols/config:** Same fixed-rate fields and s24 conversion includes.
- **Dependencies/risks/study notes:** Shares same integration dependencies as src_lite_s24.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/src_s32.conf`
- **Purpose/role:** s32 `src` topology.
- **Key symbols/config:** Same 48k rate constraints and s32 conversion includes.
- **Dependencies/risks/study notes:** Verify `src` vs `src_lite` component-specific behavior in firmware-side implementation, since topology wrappers are almost identical.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_controls_capture.conf`
- **Purpose/role:** Capture STFT process bytes-control profiles.
- **Key symbols/config:** `BENCH_STFT_PROCESS_PARAMS` keys map to Hann-window/frame-hop configs (`hann_192_48`, `hann_512_128`, etc.).
- **Dependencies/risks/study notes:** Window configuration keys expose algorithm tradeoffs; key typos will silently fail IncludeByKey selection.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_controls_playback.conf`
- **Purpose/role:** Playback STFT process control set.
- **Key symbols/config:** Same key map as capture, playback control name token.
- **Dependencies/risks/study notes:** Profile parity across directions simplifies experiments.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_route.conf`
- **Purpose/role:** Route for STFT process widget pair.
- **Key symbols/config:** `stft_process.<pipeline>.1/2` with standard bench edges.
- **Dependencies/risks/study notes:** Generated pattern; no extra branches.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_s16.conf`
- **Purpose/role:** s16 STFT process topology.
- **Key symbols/config:** Includes one-input/one-output s16 format and STFT controls.
- **Dependencies/risks/study notes:** Uses generic host gateway/route; algorithm behavior selected via bytes profiles.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_s24.conf`
- **Purpose/role:** s24 STFT process topology.
- **Key symbols/config:** s24 format include with same controls.
- **Dependencies/risks/study notes:** Same topology shell as s16/s32 variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/stft_process_s32.conf`
- **Purpose/role:** s32 STFT process topology.
- **Key symbols/config:** s32 format include.
- **Dependencies/risks/study notes:** Profile files remain common across bit-depth variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_controls_capture.conf`
- **Purpose/role:** Capture controls for TDFB beamforming component.
- **Key symbols/config:** Bytes control (`max 4096`, default beam config file), mixers for `beam`/`track`, enums for `angle set`/`angle estimate`.
- **Dependencies/risks/study notes:** Rich control surface implies strong dependency on firmware control ABI semantics for mixers/enums.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_controls_playback.conf`
- **Purpose/role:** Playback TDFB controls.
- **Key symbols/config:** Same bytes/mixer/enum set with playback naming.
- **Dependencies/risks/study notes:** Same `max 4096` payload; ensure user-space control tooling can handle enum+mixer coordination.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_route.conf`
- **Purpose/role:** Route file for TDFB component.
- **Key symbols/config:** Standard `tdfb.<pipeline>.1/2` wiring.
- **Dependencies/risks/study notes:** No special graphing; tuning complexity is in controls.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_s16.conf`
- **Purpose/role:** s16 TDFB topology.
- **Key symbols/config:** s16 one-in/out include + tdfb controls + standard gateway/route.
- **Dependencies/risks/study notes:** Beamforming effects depend on bytes profile and control states.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_s24.conf`
- **Purpose/role:** s24 TDFB topology.
- **Key symbols/config:** Uses s24 format include with same control files.
- **Dependencies/risks/study notes:** Format-only variant from s16.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/tdfb_s32.conf`
- **Purpose/role:** s32 TDFB topology.
- **Key symbols/config:** Uses s32 format include.
- **Dependencies/risks/study notes:** Same integration pattern as other TDFB variants.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_controls_capture.conf`
- **Purpose/role:** Example/template capture controls for new component bring-up.
- **Key symbols/config:** Bytes control stub commented; only active `mixer."1"` switch.
- **Dependencies/risks/study notes:** Serves as scaffold, not full-featured config; developers must uncomment/replace with real controls.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_controls_playback.conf`
- **Purpose/role:** Playback template controls.
- **Key symbols/config:** Same pattern: active mixer switch, bytes/enum commented.
- **Dependencies/risks/study notes:** Useful baseline for custom component control design.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_route.conf`
- **Purpose/role:** Standard route template for `template_comp`.
- **Key symbols/config:** `template_comp.<pipeline>.1/2` route endpoints.
- **Dependencies/risks/study notes:** Generated default route, intended for cloning/customization.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_s16.conf`
- **Purpose/role:** s16 template component topology.
- **Key symbols/config:** Includes s16 format and template playback/capture controls.
- **Dependencies/risks/study notes:** Primarily instructional scaffold; real deployments likely need control and format specialization.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_s24.conf`
- **Purpose/role:** s24 template component topology.
- **Key symbols/config:** Same scaffold using s24 format include.
- **Dependencies/risks/study notes:** Keep synchronized with template updates if used as generator baseline.

### `sources/multimedia/sof/tools/topology/topology2/include/bench/template_comp_s32.conf`
- **Purpose/role:** s32 template component topology.
- **Key symbols/config:** Same scaffold using s32 format include.
- **Dependencies/risks/study notes:** Final template variant completes tri-format example set.

