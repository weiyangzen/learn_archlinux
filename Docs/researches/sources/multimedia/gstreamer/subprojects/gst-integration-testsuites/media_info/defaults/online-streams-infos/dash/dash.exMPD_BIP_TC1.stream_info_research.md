# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/dash/dash.exMPD_BIP_TC1.stream_info

Source group: `group-024117-1df4dff53458`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/dash/dash.exMPD_BIP_TC1.override`

- **Purpose:** Per-test override for expected analyzer issues on `exMPD_BIP_TC1`; it downgrades one specific caps mismatch from failure-level handling to a warning.
- **Important symbol/config:**  
  - `issue-id=caps::field-unexpected-value`  
  - `new-severity=warning`
- **Dependencies:** Consumed by the integration-testsuite media-info comparison/reporting logic (the component that classifies discovered-vs-expected diffs by severity).
- **Integration role:** Stabilizes this DASH fixture against known/acceptable caps-field variance so the suite can still pass while surfacing the discrepancy.
- **Risks:** Can mask real regressions if the same issue-id starts indicating a genuine break; severity drift across many overrides can weaken signal quality.
- **Study notes:** Track why this override exists and periodically re-validate whether the underlying mismatch is still expected.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/defaults/online-streams-infos/dash/dash.exMPD_BIP_TC1.stream_info`

- **Purpose:** Golden reference metadata for a DASH MPD test asset (`exMPD_BIP_TC1.mpd`) used by media-info/integration validation.
- **Important symbols/configuration:**
  - File-level attributes: `duration="654000000000"` (nanoseconds), `frame-detection="0"`, `skip-parsers="0"`, `seekable="true"`, URI at local test server `127.0.0.1:8079`.
  - Container stream caps: `application/dash+xml`.
  - Audio stream: AAC LC (`audio/mpeg`, `mpegversion=4`), `rate=24000`, `channels=2`, with bitrate/track-id tags.
  - Video stream: H.264/AVC (`video/x-h264`), constrained-baseline level 3, `480x360`, `PAR 4/3`, `24000/1001` fps, progressive, parsed true.
  - File tags include container format `"ISO fMP4"` and combined audio/video codec metadata.
- **Dependencies:** DASH demux/discovery path, caps negotiation/parsers for AAC/H.264, tag extraction, and the local HTTP fixture host used by tests.
- **Integration role:** Acts as expected output for regression checks; test tooling compares discovered caps/tags against this file.
- **Risks:** Highly specific caps/tag values (including `codec_data`, profile/level, bitrate tags) are sensitive to parser or plugin version changes; local URI dependency can fail if fixture serving changes; empty `<segments>` means segment-level expectations are not asserted here.
- **Study notes:** When failures occur, first distinguish benign caps-field variation (possibly covered by `.override`) from true decoding/demux regressions; verify units and exact caps string formatting before updating this baseline.

