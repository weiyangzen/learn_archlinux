# Research: sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-input-output.cpp

Source group: `group-026329-5787e43da6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-colors.cpp`

- **Purpose:** Validates that captured frames are dominantly red/green/blue (configurable) across many pixel formats, including RGB, packed/planar YUV, Bayer, and multi-plane variants.
- **Important symbols/config:** `setupPlanes`, `getColor`, `ycbcr2rgb`, matrices (`bt601`, `rec709`, `smpte240m`, `bt2020`), `testColorsFmt`, `testColorsAllFormats`; thresholds via `component`, `skip`, `perc`.
- **Dependencies:** `cv4l_fmt`, `cv4l_queue`, `cv4l_buffer`, node ioctls/streaming paths (`read`, `dqbuf/qbuf`, `streamon`), V4L2 pixel format and colorspace enums.
- **Integration role:** Format-agnostic color sanity test invoked per format in compliance flow after format negotiation.
- **Risks:** Large manual format decoding table is easy to drift from kernel semantics; quantization/YCbCr defaults and PAL first-half-line skip can cause borderline pass/fail behavior; test is heuristic (dominant-channel percentage), not exact colorimetry.
- **Study notes:** Two-stage decode (raw component extraction then optional YCbCr->RGB conversion); special-cases `DEFAULT` YCbCr encoding by colorspace before scoring.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-controls.cpp`

- **Purpose:** Exhaustive validation of control APIs: `QUERY_EXT_CTRL`, legacy `QUERYCTRL`, simple/extended get-set ioctls, event subscriptions, vivid-specific dynamic-array and disconnect behavior, and deprecated JPEG compression ioctls.
- **Important symbols/config:** `checkQCtrl`, `testQueryExtControls`, `testSimpleControls`, `testExtendedControls`, `testEvents`, `checkVividDynArray`, `testVividDisconnect`, `testJpegComp`; heavy use of control flags (`READ_ONLY`, `WRITE_ONLY`, `HAS_PAYLOAD`, `DYNAMIC_ARRAY`, `HAS_WHICH_MIN_MAX`).
- **Dependencies:** `node->controls` map population, `doioctl`, global env flags (`is_vivid`, `is_uvcvideo`, codec masks), POSIX process/event APIs (`fork`, `select`, `epoll`, `waitpid`).
- **Integration role:** Core compliance coverage for V4L2 control plane correctness and error-code semantics.
- **Risks:** Intentionally tolerates some driver non-conformance as warnings (step alignment); vivid-only paths can hide generic-driver gaps; many side-effecting sets may perturb device runtime state.
- **Study notes:** Good reference for expected errno behavior per ioctl/type; dynamic-array tests are unusually strict about size negotiation (`ENOSPC`, `EFAULT`) and buffer overwrite safety.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-debug.cpp`

- **Purpose:** Checks privileged debug-register ioctls and `VIDIOC_LOG_STATUS`.
- **Important symbols/config:** `testRegister`, `testLogStatus`; root vs non-root behavior checks (`geteuid`, expected `EPERM`/`EINVAL`/`ENOTTY`).
- **Dependencies:** Debug ioctls (`VIDIOC_DBG_G_REGISTER`, `VIDIOC_DBG_S_REGISTER`, `VIDIOC_DBG_G_CHIP_INFO`), compliance `doioctl`.
- **Integration role:** Small gate ensuring debug ioctls enforce privilege and basic struct correctness.
- **Risks:** Avoids write-register testing as root to prevent hardware side effects, so write-path validation is intentionally limited.
- **Study notes:** This module is minimal but important for security/permission compliance.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-formats.cpp`

- **Purpose:** Broad format compliance suite: enumerate formats/frame sizes/frame intervals, validate G/TRY/S_FMT semantics, colorspace fields, m2m coupling, global format behavior across filehandles, PARM, crop/compose/selection, and scaling detectability.
- **Important symbols/config:** `buftype2cap`, `testEnumFormatsType`, `testFormatsType`, `testTryFormats`, `testSetFormats`, `testM2MFormats`, `testParmType`, `testCropping`, `testComposing`, `testScaling`.
- **Dependencies:** Extensive V4L2 ioctl surface (`ENUM_FMT`, `ENUM_FRAMESIZES`, `ENUM_FRAMEINTERVALS`, `G/S/TRY_FMT`, `G/S_PARM`, `G/S_SELECTION`, legacy crop ioctls), node capability flags and codec mask.
- **Integration role:** Central structural validator for data format negotiation and geometry controls.
- **Risks:** Very broad and stateful; certain legacy-driver deviations are downgraded to warnings; behavior differs by m2m/stateful encoder/JPEG path; false positives possible around optional features and quirks.
- **Study notes:** Key pattern is cross-checking capabilities vs callable ioctls; also enforces consistency between enum lists and set/get results.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-input-output.cpp`

- **Purpose:** Validates tuner/modulator/input/output/audio routing and frequency handling, including frequency bands, RDS capability coherence, and vivid-specific pixel-array control reset behavior on input switch.
- **Important symbols/config:** `checkEnumFreqBands`, `checkTuner`, `testTunerFreq`, `testInput`, `testOutput`, `checkInputAudioSet`, `checkOutputAudioSet`, `checkVividPixelArray`.
- **Dependencies:** Tuner/modulator ioctls (`G/S_TUNER`, `G/S_FREQUENCY`, `ENUM_FREQ_BANDS`, `S_HW_FREQ_SEEK`, `G/S_MODULATOR`), input/output/audio ioctls (`ENUMINPUT/OUTPUT`, `G/S_INPUT/OUTPUT`, `ENUMAUDIO/AUDOUT`, `G/S_AUDIO/AUDOUT`), node capability bits.
- **Integration role:** Ensures signal-routing and RF control plane aligns with advertised capabilities.
- **Risks:** Strong assumptions on radio vs TV capability combinations may expose many legacy quirks; setting frequencies/modes is intrusive and may affect external signal state.
- **Study notes:** Band-boundary clamping expectations are explicit (`rangelow-1`/`rangehigh+1` mapping), useful for driver behavior audits.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-io-config.cpp`

- **Purpose:** Tests standards (STD), DV timings, timing capabilities, and EDID handling across inputs/outputs and subdev pads.
- **Important symbols/config:** `checkStd`, `testStd`, `checkTimings`, `checkSubDevEnumTimings`, `checkTimingsCap`, `checkEdid`.
- **Dependencies:** Ioctls for standards/timings/EDID (`G/S/QUERY_STD`, `ENUMSTD`, `G/S/QUERY/ENUM_DV_TIMINGS`, `DV_TIMINGS_CAP`, `G/S_EDID`), node subdev/media topology metadata (`entity.pads`, `pads` flags).
- **Integration role:** Verifies I/O configuration metadata/control correctness and pad-aware behavior in MC/subdev setups.
- **Risks:** EDID paths depend on MMU/access checks (`EFAULT`) and may differ on output vs input semantics; timing-to-format size assertions are heuristic ranges (not exact).
- **Study notes:** Distinguishes classic video node and subdev behavior carefully; good reference for expected `ENOTTY` vs `ENODATA` vs `EINVAL` patterns.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-media.cpp`

- **Purpose:** Validates media controller API v1/v2 topology consistency, entity/interface/pad/link integrity, setup-link behavior, and optional recursive topology walking into connected devnodes.
- **Important symbols/config:** `testMediaDeviceInfo`, `testMediaTopology`, `testMediaEnum`, `testMediaSetupLink`, `walkTopology`; global topology caches/maps (`v2_entity_map`, `v2_pad_map`, sets for ids/names).
- **Dependencies:** Media ioctls (`MEDIA_IOC_DEVICE_INFO`, `MEDIA_IOC_G_TOPOLOGY`, `MEDIA_IOC_ENUM_ENTITIES`, `MEDIA_IOC_ENUM_LINKS`, `MEDIA_IOC_SETUP_LINK`), sysfs `/sys/dev/char`, media helper functions (`mi_*`), node open/test routines.
- **Integration role:** Cross-validates graph-level media topology against both APIs and enforces referential integrity.
- **Risks:** Uses many static globals, so reentrancy/thread-safety is weak; v1/v2 API mismatches include historical kernel workarounds; topology walking can open many devices and trigger side effects.
- **Study notes:** The strictest checks are around uniqueness (IDs, names, pad indices), legal link types, and one-enabled-incoming-link invariants.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-subdevs.cpp`

- **Purpose:** Subdev ioctl compliance for capabilities, mbus code/size/interval enumeration, frame interval set/get, format set/get, selection/crop, and stream routing.
- **Important symbols/config:** `testSubDevCap`, `testSubDevEnum`, `testSubDevFormat`, `testSubDevFrameInterval`, `testSubDevSelection`, `testSubDevRouting`; `VALID_SUBDEV_CAPS`, `targets[]` selection matrix.
- **Dependencies:** Subdev ioctls (`VIDIOC_SUBDEV_*` family), node pad/entity metadata, read-only subdev capability (`V4L2_SUBDEV_CAP_RO_SUBDEV`), stream support capability.
- **Integration role:** Main compliance layer for MC/subdev-centric pipelines where video-node tests are insufficient.
- **Risks:** Assumes consistent pad/stream validity and may flag drivers with partial ioctl support; some passthrough subdevs skip colorspace validation by design.
- **Study notes:** Explicitly checks argument validation (`which`, `pad`, `index`) and errno contracts, making it useful for robustness regression tracking.

## FILE: `sources/multimedia/v4l-utils/utils/v4l2-compliance/v4l2-test-time32-64.cpp`

- **Purpose:** Verifies compatibility of event timestamp ABI variants (time32/time64 layouts) against native `VIDIOC_DQEVENT`.
- **Important symbols/config:** custom structs `v4l2_event_time32`, `v4l2_event_time64`, ioctl aliases `VIDIOC_DQEVENT_TIME32/TIME64`, `testTime32_64`.
- **Dependencies:** Control-event subscription flow (`VIDIOC_SUBSCRIBE_EVENT`, `VIDIOC_DQEVENT`, `VIDIOC_UNSUBSCRIBE_EVENT`), populated `node->controls`.
- **Integration role:** ABI-safety check for mixed userspace/kernel time struct interpretations on 32-bit transitions.
- **Risks:** Only tests first non-class control then exits; timestamp comparison allows up to 500 ms delta, so subtle drift bugs may pass.
- **Study notes:** Good targeted guard for Y2038-era compatibility paths without requiring full buffer time32/time64 queueing tests.

