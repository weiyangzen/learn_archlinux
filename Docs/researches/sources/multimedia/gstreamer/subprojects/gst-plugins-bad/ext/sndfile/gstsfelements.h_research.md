# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sndfile/gstsfelements.h

Source group: `group-024332-721627766096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstsf.c`
- **Purpose:** Plugin entrypoint for `sndfile`; initializes and registers elements.
- **Important symbols/config:** `plugin_init()` only calls `GST_ELEMENT_REGISTER(sfdec, plugin)`; `GST_PLUGIN_DEFINE(...)` advertises plugin metadata.
- **Dependencies:** GStreamer core plugin macros, `gstsfelements.h`.
- **Integration role:** Current build/runtime exposes decoder element registration path only (consistent with `meson.build` source list).
- **Risks:** Metadata says “read and write various audio formats,” but this TU registers only `sfdec` in the shown code path.
- **Study notes:** Compare against historical versions if sink/src were intentionally dropped vs temporarily disabled.

### `gstsfdec.c`
- **Purpose:** `sfdec` pull-mode decoder element using libsndfile virtual I/O (`sf_open_virtual`) to decode upstream byte streams into `audio/x-raw`.
- **Important symbols/config:**  
  - Pad templates: sink from `gst_sf_create_audio_template_caps()`, src fixed to interleaved `{F32,S32,S16}`.  
  - Core lifecycle/hooks: `gst_sf_dec_change_state`, sink activation/task loop (`gst_sf_dec_loop`), src event/query handlers.  
  - Virtual IO: `SF_VIRTUAL_IO gst_sf_vio` with custom seek/read/write/tell/filelen callbacks.  
  - Metadata/tagging/TOC: `create_and_send_tags()`, `create_and_send_toc()`.
- **Dependencies:** GStreamer element/pad/task/event/query APIs, `gst/audio/audio.h`, libsndfile (`sf_*`, `SFC_GET_*`, `SF_LOOP_INFO`, `SF_INSTRUMENT`).
- **Integration role:** Decoder bridge between upstream pull-capable byte source and downstream raw audio consumers; handles caps negotiation, segmenting, EOS, tags/TOC emission.
- **Risks:**  
  - `gst_sf_dec_do_seek`: `if ((pos = sf_seek (...) == -1))` has precedence bug; `pos` becomes boolean, breaking seek position logic.  
  - `gst_sf_vio_read`: wraps `ptr` in a buffer, then calls `gst_pad_pull_range` into `&buffer` without explicit copy back to `ptr`; likely semantic mismatch/leak/data-path bug.  
  - Position query uses `self->pos` (byte cursor) scaled as frames/time, likely wrong unit.  
  - Declares `DEFAULT_BUFFER_FRAMES` but loop uses hardcoded `num_frames = 1024`.
- **Study notes:** Highest-value audit points are virtual I/O correctness and seek/position math consistency (`pos` bytes vs `offset` frames).

### `gstsfdec.h`
- **Purpose:** Type and state definition for `GstSFDec`.
- **Important symbols/config:** `GstSFDec` fields split transport cursor (`pos` bytes) vs decoded frame counters (`offset`, `duration`), selected `GstSFReader`, audio params.
- **Dependencies:** GStreamer object macros/types; libsndfile types (`SNDFILE`, `sf_count_t`) via included headers chain.
- **Integration role:** Shared contract for decoder implementation and registration.
- **Risks:** Mixed units in struct fields make misuse easy; code must consistently distinguish byte/frame/time domains.
- **Study notes:** Track every mutation/read of `pos` vs `offset` when debugging seek/query behavior.

### `gstsfelement.c`
- **Purpose:** Common helper utilities for sndfile plugin family.
- **Important symbols/config:**  
  - `gst_sf_create_audio_template_caps()`: builds sink template caps from libsndfile major formats, with explicit allow/skip mapping.  
  - `sf_element_init()`: one-time i18n textdomain setup with `g_once_init_enter/leave`.
- **Dependencies:** libsndfile format enumeration via `sf_command`, GStreamer caps APIs, glib i18n/once.
- **Integration role:** Centralized format exposure policy and shared initialization used by element registration.
- **Risks:** Format mapping is partial and manually curated; unsupported majors log warnings and silently stay unavailable in caps.
- **Study notes:** This file defines what non-raw container/media types `sfdec` can accept on sink pad.

### `gstsfelements.h`
- **Purpose:** Shared public-internal header for sndfile plugin units.
- **Important symbols/config:** Declares `gst_sf_create_audio_template_caps()`, `sf_element_init()`, and `GST_ELEMENT_REGISTER_DECLARE(sfdec)`.
- **Dependencies:** `gst/gst.h`, `sndfile.h`.
- **Integration role:** Connects plugin TU (`gstsf.c`), helper TU, and decoder registration macro plumbing.
- **Risks:** Only `sfdec` register declaration present; if sink/src re-enabled, registration declarations need alignment.
- **Study notes:** Small but authoritative for cross-TU interfaces in this subdir.

### `gstsfsink.c`
- **Purpose:** `sfsink` element implementation (write raw audio to file via libsndfile).
- **Important symbols/config:**  
  - Properties: `location`, `major-type`, `minor-type`, `buffer-frames`.  
  - BaseSink hooks: `start/stop/fixate/set_caps/activate_pull/render/event`.  
  - Writer chosen by negotiated caps (`sf_writef_short/int/float`).
- **Dependencies:** GStreamer `GstBaseSink` + legacy buffer macros (`GST_BUFFER_SIZE/DATA`), libsndfile open/write/sync/close.
- **Integration role:** Intended file-output endpoint for PCM-like streams with configurable container/codec subtype.
- **Risks:** Uses older GStreamer APIs/macros; likely compatibility burden in modern trees. Property changes blocked while open (warn-only). Error strings in open paths mention “writing” even in some source-side analogs (copy/paste quality signal).
- **Study notes:** In current `meson.build`, this source is commented out, so code may be unmaintained/dead in this configuration.

### `gstsfsink.h`
- **Purpose:** Type/state declarations for `GstSFSink` and format enum type getters.
- **Important symbols/config:** `GstSFSink` stores file handle, writer fn pointer, negotiated audio shape, and format selectors.
- **Dependencies:** `gstsf.h` (not shown here), `gst/base/gstbasesink.h`, libsndfile types.
- **Integration role:** ABI contract for `gstsfsink.c`.
- **Risks:** Depends on external `gstsf.h` for enum registrations; missing/changed definitions there would break property enum wiring.
- **Study notes:** Header retained though sink source is disabled in build list.

### `gstsfsrc.c`
- **Purpose:** `sfsrc` element implementation (read audio file from disk via libsndfile using `GstBaseSrc` pull model).
- **Important symbols/config:**  
  - Property: `location`.  
  - BaseSrc hooks: `start/stop/is_seekable/get_size/create/get_caps/set_caps/check_get_range/fixate`.  
  - Reader chosen by negotiated caps (`sf_readf_short/int/float`).
- **Dependencies:** GStreamer `GstBaseSrc` APIs, libsndfile file I/O and seek/read.
- **Integration role:** Intended local-file source that outputs raw audio frames with timestamp/offset metadata.
- **Risks:**  
  - Legacy `GST_BOILERPLATE` and old buffer macros indicate dated API surface.  
  - `create()` sets `GST_BUFFER_OFFSET_END = offset + length` where `length` is requested frames, not actual `bytes_read`; may be inaccurate on short reads.  
  - Error messages in `open_file` use write-oriented wording (`OPEN_WRITE`, “for writing”), suggesting copy/paste defects.
- **Study notes:** Also disabled in current meson source list; likely superseded by other plugins/elements.

### `gstsfsrc.h`
- **Purpose:** Type/state declaration for `GstSFSrc`.
- **Important symbols/config:** Holds file path, libsndfile handle, frame offset, reader callback, bytes-per-frame, channel/rate.
- **Dependencies:** `gstsf.h`, `gst/base/gstbasesrc.h`, libsndfile types.
- **Integration role:** Shared contract for `gstsfsrc.c`.
- **Risks:** No explicit type getter prototype shown in snippet (may be in `gstsf.h` or generated macros elsewhere); verify header completeness in full tree.
- **Study notes:** Struct layout mirrors source-side runtime state and negotiated format selection.

### `meson.build`
- **Purpose:** Build definition for sndfile plugin in `gst-plugins-bad/ext/sndfile`.
- **Important symbols/config:**  
  - `sndfile_dep = dependency('sndfile', version: '>= 1.0.16', required: get_option('sndfile'))`.  
  - `sndfile_sources` currently includes `gstsf.c`, `gstsfelement.c`, `gstsfdec.c`; `gstsfsink.c` and `gstsfsrc.c` commented out.  
  - Builds shared library `gstsndfile` only if dependency found.
- **Dependencies:** Meson, GStreamer deps (`gstaudio_dep`, `gst_dep`), libsndfile.
- **Integration role:** Enforces that only decoder path is compiled/installed in this configuration; still exports doc source paths for disabled headers/sources.
- **Risks:** Source/header/doc lists can drift from actual compiled feature set; plugin description may overstate capabilities if sink/src stay disabled.
- **Study notes:** First place to check when behavior differs from historical docs or expected `sfsrc/sfsink` availability.

