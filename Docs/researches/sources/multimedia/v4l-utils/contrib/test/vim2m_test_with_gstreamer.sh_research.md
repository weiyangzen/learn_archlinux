# Research: sources/multimedia/v4l-utils/contrib/test/vim2m_test_with_gstreamer.sh

Source group: `group-026268-f164e61f473a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/contrib/test/vim2m_test_with_gstreamer.sh`

**Purpose**
- End-to-end test harness for V4L2 mem2mem transform drivers (notably `vim2m`) through GStreamer’s V4L2 convert element.
- Verifies format conversion path and that actual transform occurs (not passthrough), then streams JPEG over TCP to a remote receiver.

**Important symbols / configuration**
- Connection/runtime defaults: `HOST=127.0.0.1`, `PORT=8632`, `COUNT=120`.
- Device/format defaults: `VDEV=""`, `OUTFMT=RGB`, capture/output sizes (`CAPWIDTH/HEIGHT`, `OUTWIDTH/HEIGHT`).
- Dynamic plugin name handling:
  - For older GStreamer minor versions (`<15`), defaults `VDEV=video0`.
  - Element name constructed as `M2M="v4l2${VDEV}convert"`.
- Capability discovery via `gst-inspect-1.0` + Perl parsing:
  - `SUP_CAPFMTS` from SRC template formats.
  - `SUP_OUTFMTS` from SINK template formats.
- Passthrough control:
  - Detects `disable-passthrough` property and appends `disable-passthrough=1` when available.
- Bayer handling:
  - `BAYERFMTS="bggr gbrg grbg rggb"`.
  - Uses `bayer2rgb` when available; otherwise excludes Bayer tests.

**Dependencies**
- Runtime tools: `gst-launch-1.0`, `gst-inspect-1.0`, `grep`, `cut`, `perl`, `sleep`.
- GStreamer plugins/elements: V4L2 convert element (`v4l2*convert`), `videotestsrc`, `videoconvert`, `jpegenc`, `tcpclientsink`, optionally `bayer2rgb`.
- Kernel/device precondition: `vim2m` loaded and corresponding `/dev/video*` nodes present.

**Integration role**
- Sits in `contrib/test` as a manual compatibility/regression script bridging kernel V4L2 mem2mem behavior and userspace GStreamer negotiation/conversion.
- Encodes transformed output to JPEG and ships to TCP server for visual verification on another host/process.

**Risks / caveats**
- Version-sensitive behavior and comments indicate known GStreamer limitations/required historical patches.
- Format parsing from `gst-inspect` text output is brittle to output-format changes.
- In explicit `--capfmt` path, script still rebuilds `CAPFMT` from supported formats and filters, which may surprise users expecting strict user-specified list.
- No numeric/input validation for CLI args; malformed values propagate to pipeline.
- Requires manual receiver setup and network/firewall openness; failures may look like pipeline issues.

**Study notes**
- Good example of pragmatic capability-gated test logic (feature detection over hardcoding).
- Demonstrates mem2mem transform verification technique: force differing in/out geometry + flip controls + disable passthrough.
- Useful reference for constructing adaptive GStreamer command lines around plugin/property availability.

---

### `sources/multimedia/v4l-utils/contrib/test/vim2m_test_with_qvidcap.sh`

**Purpose**
- Simple looped test script for `vim2m` using `v4l2-ctl` streaming to a remote `qvidcap` listener.
- Exercises output-to-capture transform across one or multiple capture pixel formats.

**Important symbols / configuration**
- Defaults: `COUNT=45`, `VDEV=video0`, `HOST=127.0.0.1`, `PORT=8632`, `OUTFMT=RGB3`.
- Geometry defaults: output `320x200`, capture `340x240`.
- `CAPFMT` behavior:
  - If unspecified, auto-populates from `v4l2-ctl --list-formats` parsed fourcc list.
  - If specified, accepts multiple `--capfmt` occurrences.
- Stream command core:
  - `--stream-mmap --stream-out-mmap`
  - `--stream-to-host HOST:PORT`
  - `--stream-lossless`
  - `--stream-out-hor-speed 1`
  - paired `--set-fmt-video-out` and `--set-fmt-video`.

**Dependencies**
- Tools: `v4l2-ctl`, standard shell utilities (`grep`, `cut`, `sleep`).
- Receiver side expectation: `qvidcap -p${PORT}` loop on remote/local host.
- Kernel/device precondition: loaded `vim2m` and accessible `/dev/${VDEV}`.

**Integration role**
- Lightweight non-GStreamer validation path for the same driver class, isolating V4L2 ioctl/streaming behavior from GStreamer negotiation complexity.
- Useful as baseline when GStreamer-based test fails, to separate kernel/driver issues from multimedia framework issues.

**Risks / caveats**
- Format list parsing depends on `v4l2-ctl --list-formats` textual layout.
- No argument validation or device existence checks before streaming.
- Requires external listener and firewall/network readiness.
- `OUTFMT=RGB3` may not be supported on all driver/device combos; failures occur at runtime per format.

**Study notes**
- Clear example of iterating device-advertised formats for broad smoke coverage.
- Shows direct V4L2 streaming test pattern with simultaneous output and capture format programming.
- Complements the GStreamer script for differential diagnosis (framework vs driver path).

