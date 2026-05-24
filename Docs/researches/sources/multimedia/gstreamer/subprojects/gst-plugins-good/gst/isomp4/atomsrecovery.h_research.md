# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/atomsrecovery.h

Source group: `group-024994-6f52101bc391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/GstQTMux.prs`
- **Purpose:** Preset metadata for `GstQTMux` element.
- **Important config:** `Profile YouTube` sets `faststart=true` (moves/optimizes moov placement for progressive playback).
- **Dependencies:** Consumed by GStreamer preset system; tied to `GstQTMux` property model.
- **Integration role:** Provides user-facing preset defaults instead of requiring manual property tuning.
- **Risks:** Preset is minimal; only one profile, so no guidance for other distribution targets.
- **Study notes:** Good anchor for understanding expected “web delivery” behavior of this muxer (`faststart`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/LEGAL`
- **Purpose:** Legal/patent boundary statement for QuickTime demux/mux feature scope.
- **Important policy:** Notes patent sensitivity around QuicktimeVR and RTP hinting; suggests moving risky features to `-ugly` or optional add-ins.
- **Dependencies:** Project module policy (`good` vs `ugly`) and feature gating decisions.
- **Integration role:** Non-code guardrail for maintainers deciding whether new container features can stay in `gst-plugins-good`.
- **Risks:** Statement is dated (June 19, 2007); patent landscape assumptions may be stale.
- **Study notes:** Treat as historical intent, not current legal clearance.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/atoms.c`
- **Purpose:** Core MP4/MOV atom model implementation: construction, mutation, serialization, and cleanup for moov/trak/stbl and fragmented MP4 (`moof`/`traf`/`trun`/`mfra`).
- **Important symbols/configuration:** `AtomsContext` flavor switch (`MOV/ISOM/3GP/ISML`), `atom_*_init/new/free/copy_data`, sample-table builders (`stts/stsz/stsc/stco64/ctts/stss`), metadata/tag writers (`udta/meta/ilst`), codec extension builders (`esds`, `avc/vvc/vpx/opus/ac3/eac3`, etc.), timecode/caption support.
- **Dependencies:** `atoms.h`, `descriptors.*`, `properties.*`, `fourcc.h`, GLib lists/allocators, GStreamer core/video/tag/pbutils helpers.
- **Integration role:** Serialization engine used by qtmux-style elements to emit valid container structure and maintain timing/chunk tables during muxing and fragmentation.
- **Risks:**
  - Multiple serializers return `original_offset - *offset` (unsigned underflow) instead of `*offset - original_offset`; inconsistent contract can mask failures and mislead size-based callers.
  - `if (tc->config.flags &= GST_VIDEO_TIME_CODE_FLAGS_DROP_FRAME)` mutates flags (`&=`) instead of testing (`&`), likely unintended.
  - `atoms_get_current_qt_time()` comment admits non-UTC handling (`FIXME`), so timestamp semantics may drift by locale/time setting.
  - Many format-specific branches are assumption-heavy (MOV vs ISOM string formats, optional atoms, fixed defaults), raising compatibility risk on uncommon players.
- **Study notes:** Read as layered architecture: atom lifecycle helpers -> per-atom serializers -> track/movie update logic -> codec/tag extension builders. The flavor-dependent branches are key to behavior differences.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/atoms.h`
- **Purpose:** Public/semipublic schema for atom/descriptors integration and mux-time APIs.
- **Important symbols/configuration:** `ATOM_ARRAY` macros, `AtomsTreeFlavor`, core structs (`Atom*`, `AtomTRAK`, `AtomMOOV`, fragment structs), flags enums (`TrFlags`, `TfFlags`, `TcFlags`), and helper entry structs (`VisualSampleEntry`, `AudioSampleEntry`, `SubtitleSampleEntry`).
- **Dependencies:** GLib types, GStreamer video types, and local headers `descriptors.h`, `properties.h`, `fourcc.h`.
- **Integration role:** Contract surface between muxer logic and atom serialization code; defines how caller code sets media type, sample tables, metadata, fragmentation state.
- **Risks:** Macro-based dynamic arrays have no bounds abstraction beyond manual discipline; misuse can corrupt state. API exposes many mutable internals, increasing coupling.
- **Study notes:** Use this header as the map of container features supported by `atoms.c`; function groups naturally match mux pipeline phases (init, feed samples, finalize, serialize).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/atomsrecovery.c`
- **Purpose:** Crash-recovery path for in-progress muxes by persisting enough metadata to rebuild `moov` and salvage media data.
- **Important symbols/configuration:** Recovery file versioning (`ATOMS_RECOV_FILE_VERSION`), fixed buffer-entry record format, parser/writer for recovery + mdat files, reconstruction flow (`moov_recov_write_file`).
- **Dependencies:** `atomsrecovery.h`, `atoms.h` serializers, stdio, GLib error handling, GStreamer endian helpers.
- **Integration role:** Used by qtmux + `qtmoovrecover` workflow; bridges runtime mux state to offline repair.
- **Risks:**
  - Parser assumes specific atom ordering/layout and fixed offsets (notably tkhd/mdhd version-0 style offsets), fragile for variant files.
  - Explicitly does not preserve all metadata (e.g., tags/EDTS noted as incomplete).
  - Uses large in-memory reads/copies during rebuild; potential memory pressure on large files.
- **Study notes:** Recovery format is intentionally minimal and append-only; correctness depends on ordered per-buffer metadata matching actual mdat payload.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/atomsrecovery.h`
- **Purpose:** API and data model for writing/reading recovery metadata and rebuilding files.
- **Important symbols/configuration:** `ATOMS_RECOV_FILE_VERSION`, error code constants, `TRAK_BUFFER_ENTRY_INFO_SIZE` (34 bytes), `TrakRecovData`, `MdatRecovFile`, `MoovRecovFile`.
- **Dependencies:** `atoms.h`, GLib/GStreamer/stdio.
- **Integration role:** Shared interface between mux-time recorder and recovery tool/parser.
- **Risks:** Tight coupling to binary layout and fixed-size records; format changes require strict version migration.
- **Study notes:** Header comments describe on-disk schema clearly; use as authoritative spec when validating recovery compatibility.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/descriptors.c`
- **Purpose:** Builds and serializes MPEG-4 descriptor structures (ESDS/decoder config/SL config/decoder-specific info).
- **Important symbols/configuration:** Expandable-size encoding helpers, descriptor init/clear/allocation paths, `desc_es_descriptor_copy_data`.
- **Dependencies:** `descriptors.h`, `properties.h` copy helpers, GLib memory.
- **Integration role:** Provides payload for `esds` atom generation in `atoms.c`, especially for AAC/MPEG-style sample descriptions.
- **Risks:**
  - `memset (ptr, 0, sizeof (array_size))` likely bug (`sizeof(array_size)` not `array_size`), so buffer zeroing is incorrect.
  - `desc_base_descriptor_copy_data` returns `original_offset - *offset` (inverted for unsigned), mirroring return-value inconsistency seen elsewhere.
  - Expandable-size packing order appears atypical; correctness depends on matching reader expectations.
- **Study notes:** Descriptor sizing is two-pass (`get_size` called twice) to stabilize nested variable-length size fields.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/isomp4/descriptors.h`
- **Purpose:** Type/constant declarations for MPEG-4 descriptor serialization.
- **Important symbols/configuration:** Descriptor tag constants, ESDS object/stream type constants, `BaseDescriptor`/`ESDescriptor` and related structs, public APIs for init/serialize/free.
- **Dependencies:** GLib and `properties.h`.
- **Integration role:** Defines codec descriptor contract consumed by atom extension builders (`build_esds_extension` path).
- **Risks:** Bitfield semantics are manual (packed flags and expandable sizes), so misuse is easy without strict tests.
- **Study notes:** Pair this header with `atoms.c` `build_esds_extension()` to trace full codec-config embedding path.

