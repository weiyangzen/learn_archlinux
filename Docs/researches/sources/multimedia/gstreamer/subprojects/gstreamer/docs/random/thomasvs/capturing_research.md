# Research: sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/thomasvs/capturing

Source group: `group-025225-b993408304e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/thomasvs/capturing`

**Purpose**
- Design note for live capture timing/sync policy across `v4lsrc`, `alsasrc`, `osssrc`, with emphasis on clock ownership, underrun handling, and A/V post-correction strategy.

**Important symbols/configuration**
- Core concepts: `nominal rate`, `contiguous data flow` (offset continuity), `contiguous time flow` (`T1 + D1 = T2`), and `perfect stream` (both contiguous and rate-matching).
- Clock-provider mode: source timestamps from device/internal clock progression (sample/frame counting or device-provided capture timestamp), not by naïve external clock query.
- Non-clock-provider mode: always timestamp against provided pipeline clock/base time; do not add/drop in source.
- Underrun policy: preserve detectable offset gaps; if dropped amount unknown, estimate via elapsed time on fallback clock.
- Separate “adjuster” element concept: make stream time-contiguous by resampling/interpolating or frame select/add-drop.
- Network section proposes NTP-derived `GstClock` subclass and timestamp-driven playback clocking.
- Live pipeline change cases define base-time behavior for newly added branches.

**Dependencies**
- Relies on `GstClock`, base-time semantics, pad offsets/durations, source element behavior, and device APIs (example: V4L2 timestamp from `gettimeofday`).
- Assumes downstream elements/muxers can consume precise timestamps and, where needed, true timestamp-bearing containerization (example mention: GDP).

**Integration role**
- Architectural guidance for implementing/fixing capture sources and sync/correction elements.
- Bridges low-level device capture semantics with pipeline-level A/V sync, mux readiness, and network streaming behavior.

**Risks**
- Timestamping after dequeue with buffered devices can misrepresent true capture time (queued-frame burst problem).
- If source both captures and corrects cadence aggressively, it can violate separation of concerns and introduce drift artifacts.
- Underrun estimation when dropped samples are unknown can accumulate clock skew.
- Some proposals are exploratory/legacy; behavior may differ from current GStreamer implementations.

**Study notes**
- Treat source responsibilities as: accurate timestamp + truthful discontinuity signaling.
- Treat continuity repair as downstream transform responsibility.
- Validate against modern source code paths for `v4l2src`/audio sources and current clock/slaving mechanisms.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/thomasvs/metadata`

**Purpose**
- Early proposal for a unified GStreamer media-information abstraction/API: content tags, codec-level mediainfo, raw format info, and caching strategy.

**Important symbols/configuration**
- Terminology split:
  - `metadata`: conceptual/content tags (artist/title/year).
  - `mediainfo`: codec-parameter data (bitrate mode, nominal bitrate).
  - `format`: raw stream properties from caps (samplerate/channels/width/height/fps).
- Track model: one physical stream may contain multiple sequential tracks; each track has its own tags/fixed raw properties.
- Proposed API surface includes:
  - `gst_metadata_read`, `gst_metadata_read_props`
  - `gst_metadata_read_cached`, `..._many`
  - `gst_metadata_content_write`
- Proposed struct: `GstMetadata` with `location`, `type`, `streams`, `values`.
- Cache policy ideas: timestamp or partial hash validation, per-directory XML, possible size/eviction controls.

**Dependencies**
- Depends on GStreamer query/caps/tag mechanisms, likely demux/parser/tag plugins, GLib containers (`GList`, `GHashTable`), and filesystem cache handling.
- Mentions optional VFS abstraction consideration (historical `gnome-vfs` note).

**Integration role**
- Conceptual contract for app-facing media info retrieval/writing without forcing direct codec-library dependencies in applications.
- Positions GStreamer as both playback/capture framework and metadata service layer.

**Risks**
- API in this note appears historical/non-final; names/types may not match current public APIs.
- Standardization gaps (tag naming collisions, multi-stream scoping) can cause interoperability issues.
- Cache coherence and invalidation complexity can negate performance gains if implemented poorly.

**Study notes**
- Useful as design rationale for separation of concerns: tags vs codec params vs raw caps/query data.
- Cross-check with modern `GstTagList`, discoverer APIs, and current plugin metadata paths before implementation decisions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/docs/random/thomasvs/packaging`

**Purpose**
- Packaging policy for parallel-installable GStreamer versions and plugin distribution strategy (historical distro/RPM-oriented guidance).

**Important symbols/configuration**
- Two version notions:
  - Source version: `x.y.z` or `x.y.z.n` (with `n` indicating CVS/prerelease).
  - Interface version: `x.y` used in library/tool/plugin/registry paths.
- Stability convention: even `y` stable, odd `y` development.
- Parallel-install rules: versioned libs, plugin dirs, headers, registries, tools, and man pages.
- Naming recommendation:
  - Latest stable uses base name `gstreamer`.
  - Other branches use suffixed form like `gstreamer07`.
- RPM tips:
  - `%define gstreamer gstreamer07`
  - `%define majorminor 0.7`
  - Use versioned `gst-register-x.y` in post scripts.
  - Use virtual provides for specific plugin capabilities (example `gstreamer07-mad`).

**Dependencies**
- Depends on distro package manager behavior (especially RPM spec mechanics), plugin registry update tooling, and consistent filesystem layout conventions.

**Integration role**
- Ensures multiple ABI lines can coexist; lets apps target required major/minor interfaces while users still get a sane “latest stable” default package.
- Defines how plugin capability dependency should be expressed via package metadata.

**Risks**
- Document reflects old release/process terms (CVS-era, `gst-register` tooling) and may not map to current GStreamer packaging practices.
- Incorrect versioned-tool invocation can break plugin registry consistency.
- Poor split/provides strategy can leave runtime plugin requirements unsatisfied despite package installation.

**Study notes**
- Keep the conceptual takeaway: strict ABI-line isolation + explicit plugin capability dependencies.
- Verify modern equivalents in current distro packaging guidelines and contemporary GStreamer toolchain names before applying.

