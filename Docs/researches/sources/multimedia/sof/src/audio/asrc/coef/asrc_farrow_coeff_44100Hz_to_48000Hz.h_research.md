# Research: sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_44100Hz_to_48000Hz.h

Source group: `group-025734-cbdbee91ce16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_24000Hz_to_08000Hz.h`
- **Purpose:** Farrow ASRC coefficient table for 24 kHz → 8 kHz (3:1 downsampling), tuned for strong anti-alias rejection (`NUM_FILTERS=4`, `FILTER_LENGTH=128`).
- **Important symbols/config:** `coeff24000to08000[]`, `__cold_rodata`, `int32_t`, `CONVERT_COEFF(...)`, generator params `alpha=6.2`, `gamma=0.454`.
- **Dependencies:** Relies on shared SOF ASRC macros/types (`CONVERT_COEFF`, `__cold_rodata`, `<stdint.h>` via build includes).
- **Integration role:** Consumed by ASRC runtime when this exact SR pair is selected; 4 polynomial branches are interleaved per tap index.
- **Risks:** Very large coefficients in mid taps increase overflow risk if MAC path is not wide enough; any table index/order mismatch will cause audible distortion/aliasing.
- **Study notes:** Entry count should equal `4*128=512`; repeated “Filter #1” block comments look auto-generated and are not semantic boundaries.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_24000Hz_to_16000Hz.h`
- **Purpose:** ASRC Farrow table for 24 kHz → 16 kHz (2:3 rational conversion), requiring higher polynomial order (`NUM_FILTERS=6`) versus integer-ratio paths.
- **Important symbols/config:** `coeff24000to16000[]`; metadata `FILTER_LENGTH=80`, `alpha=6.8`, `gamma=0.460`.
- **Dependencies:** Same ASRC coefficient macro pipeline (`CONVERT_COEFF` quantization + cold-rodata placement).
- **Integration role:** Provides six subfilter streams per tap for fractional-delay interpolation under this SR mapping.
- **Risks:** Coefficients reach high magnitudes near center taps; wrong fixed-point scaling or branch-order interpretation can create gain error and instability-like artifacts.
- **Study notes:** Expected size `6*80=480`; this table is denser in branch count but shorter in taps than 24k→8k.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_44100Hz_to_48000Hz.h`
- **Purpose:** 44.1 kHz → 48 kHz conversion (160/147 upsampling ratio), a common media/device bridge path.
- **Important symbols/config:** `coeff44100to48000[]`; `NUM_FILTERS=7`, `FILTER_LENGTH=64`, `alpha=7.8`, `gamma=0.459`.
- **Dependencies:** Same Farrow macro/type infrastructure; relies heavily on precise fixed-point behavior due very large center coefficients.
- **Integration role:** High-order fractional conversion table for non-harmonically related rates; likely one of the most frequently hit ASRC routes.
- **Risks:** Contains coefficients near ±1.1e9 (still `int32_t` range), so 64-bit accumulation in convolution is critical.
- **Study notes:** Expected size `7*64=448`; visible mirror-like regions around middle taps suggest linear-phase prototype properties after quantization.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_08000Hz.h`
- **Purpose:** 48 kHz → 8 kHz (6:1) heavy decimation table focused on anti-alias suppression before large rate drop.
- **Important symbols/config:** `coeff48000to08000[]`; `NUM_FILTERS=4`, `FILTER_LENGTH=128`, `alpha=5.6`, `gamma=0.4155`.
- **Dependencies:** Standard SOF ASRC coefficient macros and fixed-point representation.
- **Integration role:** Selected for telephony-grade down-conversion from 48 kHz streams.
- **Risks:** Large dynamic range across taps means sensitivity to coefficient corruption and accumulator width; this path is especially alias-sensitive.
- **Study notes:** Size should be `4*128=512`; layout is interleaved by filter branch per coefficient pair.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_11025Hz.h`
- **Purpose:** 48 kHz → 11.025 kHz (147/640) fractional downsampling table.
- **Important symbols/config:** `coeff48000to11025[]`; `NUM_FILTERS=4`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.417`.
- **Dependencies:** Uses common ASRC quantization/storage macros.
- **Integration role:** Supports legacy/consumer audio target rate (11.025 kHz) from 48 kHz sources.
- **Risks:** Non-integer ratio plus long taps increases sensitivity to table ordering mistakes; audible pitch/phase errors if wrong table is bound.
- **Study notes:** Expected entries `4*96=384`; formatting differs (less indentation) but structure matches other generated tables.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_12000Hz.h`
- **Purpose:** 48 kHz → 12 kHz (4:1) decimation coefficients.
- **Important symbols/config:** `coeff48000to12000[]`; `NUM_FILTERS=4`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.424`.
- **Dependencies:** Same fixed-point macro/data placement pipeline.
- **Integration role:** Integer-ratio downsample path retained in Farrow table form for unified ASRC engine handling.
- **Risks:** Mid-section high coefficients can clip/overflow if scaling regressions are introduced; table/manual edit errors are hard to detect without spectral tests.
- **Study notes:** Size target `384`; compare with 48k→11.025k to isolate integer-vs-fractional design differences under similar tap length.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_16000Hz.h`
- **Purpose:** 48 kHz → 16 kHz (3:1) conversion table with higher polynomial order than 4-branch sets.
- **Important symbols/config:** `coeff48000to16000[]`; `NUM_FILTERS=5`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.443`.
- **Dependencies:** Shared ASRC coefficient macros/types; fixed-point MAC path requirements are stricter due large center values.
- **Integration role:** Common wideband speech/music downsample route; 5-branch Farrow improves fractional-delay modeling quality.
- **Risks:** Coefficient magnitudes reach hundreds of millions in center region; accumulator precision and saturation policy are critical.
- **Study notes:** Expected entries `5*96=480`; some center-tap symmetry/repetition patterns are useful checkpoints for corruption detection.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_22050Hz.h`
- **Purpose:** 48 kHz → 22.05 kHz (147/320) fractional downsampling coefficients.
- **Important symbols/config:** `coeff48000to22050[]`; `NUM_FILTERS=5`, `FILTER_LENGTH=80`, `alpha=6.9`, `gamma=0.440`.
- **Dependencies:** Same ASRC macro/type stack, generated numeric constants.
- **Integration role:** Enables CD-family rate output from 48 kHz domains without dedicated polyphase-only path.
- **Risks:** Fractional ratio with large center coefficients makes this route sensitive to phase/index bugs and quantization regressions.
- **Study notes:** Expected size `400`; this file shares the 5-branch shape with 48k→24k but has more aggressive coefficient excursions.

## FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_24000Hz.h`
- **Purpose:** 48 kHz → 24 kHz (2:1) downsampling table.
- **Important symbols/config:** `coeff48000to24000[]`; `NUM_FILTERS=5`, `FILTER_LENGTH=80`, `alpha=7.5`, `gamma=0.440`.
- **Dependencies:** Standard ASRC coefficient macro conversion and cold-rodata storage.
- **Integration role:** Half-rate conversion path used for bandwidth reduction while preserving unified ASRC processing flow.
- **Risks:** Even with simple ratio, incorrect branch/tap ordering will introduce phase and alias artifacts; large center terms still require safe accumulator width.
- **Study notes:** Size check `5*80=400`; near-midpoint large amplitudes indicate where passband energy shaping is concentrated.

