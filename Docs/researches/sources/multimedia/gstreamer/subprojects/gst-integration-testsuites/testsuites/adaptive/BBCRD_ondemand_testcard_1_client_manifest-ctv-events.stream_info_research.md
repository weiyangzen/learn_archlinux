# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-ctv-events.stream_info

Source group: `group-024137-c51ca02c5532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-audio.override`
- **Purpose:** Test expectation override for BBC R&D DASH audio-only manifest.
- **Important symbols/config:** `change-severity` for `caps::field-unexpected-value` to `warning`.
- **Dependencies:** GStreamer validation issue taxonomy (`caps::*`) and adaptive DASH test harness.
- **Integration role:** Prevents known caps-mismatch noise from failing this fixture.
- **Risks:** Can hide real caps regressions if new failures share the same issue-id.
- **Study notes:** Comment explicitly cites `aacparse`/container bogus stream reporting as rationale.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-audio.stream_info`
- **Purpose:** Golden stream metadata snapshot for BBC audio-only MPD playback.
- **Important symbols/config:** `duration="3600040000000"` (~1h), two AAC-LC audio streams (2ch @48k and 6ch @48k), `caps="application/dash+xml"`.
- **Dependencies:** Remote MPD `rdmedia.bbc.co.uk`, DASH demux/parsers, AAC caps extraction.
- **Integration role:** Baseline for validating discovered streams/tags and caps against expected output.
- **Risks:** External URI availability and evolving metadata can break deterministic validation.
- **Study notes:** Stream IDs include hashed prefix + representation path, useful for adaptation-set identity tracking.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-ctv-events.override`
- **Purpose:** Overrides expected issues for BBC CTV events manifest test.
- **Important symbols/config:** Demotes `caps::field-unexpected-value` and `buffer::wrong-flow-return` to `warning`.
- **Dependencies:** Validation runner’s buffer/caps issue classes.
- **Integration role:** Keeps event-related playback tests non-fatal despite known transient flow/caps behavior.
- **Risks:** `wrong-flow-return` demotion may mask pipeline flow-control regressions.
- **Study notes:** Broader suppression than audio-only case, indicating known instability around events path.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-ctv-events.stream_info`
- **Purpose:** Expected stream graph for BBC CTV events MPD.
- **Important symbols/config:** One H.264 video (384x216, ~24.75fps) + two AAC audio renditions (2ch/6ch), 1-hour duration.
- **Dependencies:** DASH MPD at BBC endpoint, H.264/AAC parser caps resolution.
- **Integration role:** Verifies mixed A/V adaptive manifests with event-related metadata.
- **Risks:** Unusual `framerate=99/4` and network-hosted fixture can cause parser/version sensitivity.
- **Study notes:** Container tags include timestamps and nominal bitrates per stream for regression detection.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-events.override`
- **Purpose:** Issue-severity policy for BBC events manifest.
- **Important symbols/config:** Same two demotions as CTV events (`caps` and `buffer::wrong-flow-return`).
- **Dependencies:** GStreamer validate issue matching.
- **Integration role:** Stabilizes this events test against known parser/flow noise.
- **Risks:** Could underreport meaningful flow-return failures in future changes.
- **Study notes:** Symmetry with CTV override suggests shared failure mode family.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/BBCRD_ondemand_testcard_1_client_manifest-events.stream_info`
- **Purpose:** Golden metadata for BBC events MPD with multiple audio variants.
- **Important symbols/config:** One low-res H.264 video (192x108 @ `6000/1001`) + three AAC audio streams (24k stereo, 48k stereo, 48k 5.1).
- **Dependencies:** BBC MPD endpoint, DASH adaptation handling, AAC profile parsing.
- **Integration role:** Exercises rendition switching and multi-audio enumeration in adaptive tests.
- **Risks:** Very low-bitrate video/audio combinations may expose decoder/parser edge cases.
- **Study notes:** Different AAC `codec_data`/levels provide useful coverage for profile negotiation.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_1a_netflix_exMPD_BIP_TC1.override`
- **Purpose:** Override for DASH-IF Netflix example MPD test.
- **Important symbols/config:** Demotes only `caps::field-unexpected-value`.
- **Dependencies:** DASH-IF test content and GStreamer validation issue map.
- **Integration role:** Keeps conformance-style fixture usable despite known caps inconsistencies.
- **Risks:** Single-rule suppression is broad across all caps field mismatches.
- **Study notes:** No buffer-flow override here, implying cleaner runtime behavior than BBC events cases.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_1a_netflix_exMPD_BIP_TC1.stream_info`
- **Purpose:** Expected streams for DASH-IF TC1 sample.
- **Important symbols/config:** Duration `654000000000` (~10m54s), AAC-LC stereo @24k, H.264 constrained-baseline 480x360, includes empty `<segments>` nodes.
- **Dependencies:** `dash.akamaized.net` fixture, parser capability extraction including `lcevc=(boolean)false`.
- **Integration role:** Conformance regression anchor for classic DASH-IF sample.
- **Risks:** Remote content drift/outage; empty segment listings may reduce strictness on segment-level assertions.
- **Study notes:** Uses simple IDs (`/audio_00/001`), unlike hashed BBC IDs.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_1a_qualcomm_2_MultiRate.override`
- **Purpose:** Override policy for Qualcomm MultiRate DASH-IF case.
- **Important symbols/config:** Demotes `caps::field-unexpected-value` to warning.
- **Dependencies:** Validation framework issue routing.
- **Integration role:** Prevents known caps mismatches from failing multirate fixture.
- **Risks:** May blur signal when true caps regressions are introduced.
- **Study notes:** Minimal override indicates otherwise expected stable playback behavior.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_1a_qualcomm_2_MultiRate.stream_info`
- **Purpose:** Golden stream info for Qualcomm multirate sample.
- **Important symbols/config:** H.264 main profile 1280x720@24fps + AAC stereo 48k, 10m54s duration, includes `skip-parsers="0"`.
- **Dependencies:** Akamaized DASH-IF content, H.264/AAC parser outputs and track-id tagging.
- **Integration role:** Coverage for higher-resolution video with low-bitrate AAC pair.
- **Risks:** External hosting and parser differences around `codec_data` byte-exactness.
- **Study notes:** Both streams tagged with `container-specific-track-id=1`, potentially interesting for mux metadata interpretation.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_2a_qualcomm_1_MultiResMPEG2.override`
- **Purpose:** Override for Qualcomm multi-resolution MPEG2-labeled test case.
- **Important symbols/config:** Single demotion of `caps::field-unexpected-value`.
- **Dependencies:** Shared adaptive validation ruleset.
- **Integration role:** Allows stable pass criteria for this DASH-IF variant.
- **Risks:** Same generic caps-warning masking concern as other overrides.
- **Study notes:** No `buffer::wrong-flow-return` override, so flow-return is expected clean.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_2a_qualcomm_1_MultiResMPEG2.stream_info`
- **Purpose:** Expected A/V metadata for MultiResMPEG2 MPD.
- **Important symbols/config:** H.264 main 512x288 @47/2fps progressive + mono AAC @24k; 10m54s duration.
- **Dependencies:** DASH-IF source, demux/parsers, tag extraction (`Lavf55.16.101`).
- **Integration role:** Adds coverage for mono audio and mid-res video profile in adaptive suite.
- **Risks:** Case name mentions MPEG2 but caps are H.264/AAC; naming can mislead maintainers.
- **Study notes:** Audio stream omits explicit AAC profile/base-profile fields vs other fixtures.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_5c_nomor_4_1a.override`
- **Purpose:** Override for DASH-IF 5c nomor sample.
- **Important symbols/config:** Demotes `caps::field-unexpected-value`.
- **Dependencies:** Same validate issue machinery as peer tests.
- **Integration role:** Keeps fixture usable under known caps jitter.
- **Risks:** Broad warning demotion can reduce sensitivity to caps regressions.
- **Study notes:** Matches common override pattern used across many adaptive fixtures.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_TestCases_5c_nomor_4_1a.stream_info`
- **Purpose:** Golden stream definition for DASH-IF 5c sample.
- **Important symbols/config:** H.264 main 1280x720 @47/2fps + AAC stereo 48k; duration `704000000000` (~11m44s).
- **Dependencies:** Akamaized DASH fixture, parser outputs and tag fingerprints.
- **Integration role:** Extends bitrate/resolution coverage with higher nominal video bitrate (~1.62 Mbps).
- **Risks:** Network dependency and exact caps/tag matching fragility.
- **Study notes:** Encoded with Lavf metadata, similar lineage to Qualcomm samples.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_livestream_testpic_2s.override`
- **Purpose:** Override for DASH-IF live simulation test (`testpic_2s`).
- **Important symbols/config:** Demotes `caps::field-unexpected-value`.
- **Dependencies:** Live DASH handling in validate runner.
- **Integration role:** Stabilizes live test expectations where caps can fluctuate.
- **Risks:** Live streams are inherently variable; warning demotion plus live variability can hide regressions.
- **Study notes:** Live fixture likely used to exercise timeline/clock behavior rather than strict static metadata.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHIF_livestream_testpic_2s.stream_info`
- **Purpose:** Expected stream metadata for live DASH-IF `testpic_2s`.
- **Important symbols/config:** `live="true"`, URI includes `#t=posix:now`, enormous duration placeholder, AAC 48k stereo + H.264 high 640x360 @59/2.
- **Dependencies:** `vm2.dashif.org` livesim endpoint and live clock-based MPD resolution.
- **Integration role:** Validates live adaptive pipeline discovery and caps publication.
- **Risks:** Highly non-deterministic availability/timing; duration is synthetic/non-human-scale.
- **Study notes:** Good fixture for testing live seekability semantics (`seekable="true"` on live content).

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHLIVE_manifest_e_mp4a_300.override`
- **Purpose:** Override for Dash Live Streams manifest (`manifest_e` with AAC).
- **Important symbols/config:** Demotes `caps::field-unexpected-value`.
- **Dependencies:** Dash-live-streams service behavior + validate issue mapping.
- **Integration role:** Keeps live AAC/H.264 test from failing on expected caps inconsistencies.
- **Risks:** Service-side changes or downtime can dominate failures; caps warnings may obscure genuine breakage.
- **Study notes:** Query parameter `depth=300` suggests finite live window depth under test.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/adaptive/DASHLIVE_manifest_e_mp4a_300.stream_info`
- **Purpose:** Golden metadata for live `manifest_e` AAC stream.
- **Important symbols/config:** `live="true"`, duration `13900000000000` (~3h51m40s), video 896x504 constrained-baseline H.264, AAC 48k stereo with bitrate min/nominal/max tags.
- **Dependencies:** `dash-live-streams.appspot.com` endpoint, live MPD parser and adaptive demux.
- **Integration role:** Coverage for live profile with explicit AAC codec selection (`acodec=mp4a`) and bitrate metadata fields.
- **Risks:** Live endpoint volatility and atypical bitrate relationships (`minimum-bitrate` > `nominal-bitrate`) may confuse strict validators.
- **Study notes:** Includes both stream-level and file-level aggregated tags; useful for checking tag propagation logic.

