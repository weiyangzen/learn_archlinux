# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegtsdescriptor.c

Source group: `group-024401-7e87f1eba04f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-scte-section.c`
- **Purpose:** Implements SCTE-35 Splice Information Table (SIT) parsing, object construction, and packetization for `GstMpegtsSection`.
- **Important symbols/config:** `_parse_sit`, `_parse_splice_event`, `_parse_splice_component`, `_packetize_sit`, `gst_mpegts_section_get_scte_sit`, `gst_mpegts_section_from_scte_sit`, constructors like `gst_mpegts_scte_splice_in_new/out_new/cancel_new`; boxed types for SIT/event/component; `MPEGTIME_TO_GSTTIME`.
- **Dependencies:** Uses internal helpers from `gstmpegts-private.h` (`_calc_crc32`, `__common_section_checks`, `_packetize_common_section`, `_packetize_descriptor_array`) and descriptor parser `gst_mpegts_parse_descriptors`.
- **Integration role:** SCTE-specific extension layer on top of generic section framework; selected by table id `GST_MTS_TABLE_ID_SCTE_SPLICE` and consumed as `GST_MPEGTS_SECTION_SCTE_SIT`.
- **Risks:** Encrypted SIT is only partially handled (`fully_parsed = FALSE`), private splice command not implemented, unknown command types degrade parsing completeness, and time-base conversion (`is_running_time`) requires careful upstream/downstream handling.
- **Study notes:** Strong bounds checks are present; section-length and CRC validation are central; command-length computation must remain in lockstep with write logic to avoid malformed output.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-scte-section.h`
- **Purpose:** Public SCTE API/types: stream/table IDs, splice command enums, splice event/component/SIT structs, and SIT helper constructors/parsers.
- **Important symbols/config:** `GstMpegtsScteStreamType`, `GstMpegtsSectionSCTETableID`, `GstMpegtsSCTESpliceEvent`, `GstMpegtsSCTESpliceComponent`, `GstMpegtsSCTESIT`, splice command/descriptor enums, and API entrypoints.
- **Dependencies:** Publicly depends on core section/descriptor headers.
- **Integration role:** Contract between applications/elements and SCTE implementation in `gst-scte-section.c`.
- **Risks:** Many fields are conditionally valid (insert vs schedule, program vs component splice); misuse can produce invalid SITs if callers don’t follow flag semantics.
- **Study notes:** `fully_parsed` and `is_running_time` are key behavioral flags exposed to users.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegts-private.h`
- **Purpose:** Internal interface for section/descriptor subsystems.
- **Important symbols/config:** CRC routine, common section checks, section init/packetization helpers, descriptor builders/packetizers, encoding utilities, descriptor validation macros.
- **Dependencies:** Bridges multiple C units via non-public APIs (`G_GNUC_INTERNAL`).
- **Integration role:** Shared private glue; section and descriptor modules rely on these declarations for consistency.
- **Risks:** Macro-based validation is convenient but can hide control flow and make error handling harder to audit.
- **Study notes:** This header defines the internal lifecycle boundaries (parse, packetize, validate, destroy).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegtsdescriptor.c`
- **Purpose:** Core descriptor parsing/building utilities plus text encoding conversion and selected descriptor-specific parsers/builders (registration, CA, ISO-639, logical-channel, metadata, JPEG-XS).
- **Important symbols/config:** `gst_mpegts_parse_descriptors`, `_new_descriptor(_with_extension)`, `gst_mpegts_descriptor_copy/free`, `dvb_text_from_utf8`, `get_encoding_and_convert`, metadata descriptor APIs, JPEG-XS parse/build APIs, PES metadata `GstMeta` registration.
- **Dependencies:** GLib iconv conversion (`GIConv`), GStreamer buffer/meta APIs, byte writer/reader helpers, private validation macros.
- **Integration role:** Shared descriptor engine used by PMT/CAT/SIT and other table parsers/packetizers.
- **Risks:** Iconv cache is initialized but not explicitly closed; encoding fallback can be lossy; some metadata/JPEG-XS paths are explicitly partial (`FIXME`/unsupported branches).
- **Study notes:** Two-pass descriptor parsing (count then copy) helps structural validation; extended descriptor handling depends on both tag and tag extension.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegtsdescriptor.h`
- **Purpose:** Public descriptor API surface and enum registry for MPEG-TS descriptor tags/types.
- **Important symbols/config:** `GstMpegtsDescriptor`, descriptor enums (base, extended, SCTE/misc), parse/find/create APIs, metadata structs/APIs, JPEG-XS descriptor API, PES metadata meta API.
- **Dependencies:** Uses `mpegts-prelude.h` export macros and GStreamer core types.
- **Integration role:** Stable(ish) header contract for descriptor operations across mpegts library and users.
- **Risks:** Header documents intentionally incomplete metadata structures; callers may assume full standard coverage when only subset is implemented.
- **Study notes:** Extension descriptors use `tag=0x3f`/`0x7f` plus `tag_extension`; this is critical for correct lookup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegtssection.c`
- **Purpose:** Generic MPEG-TS section object lifecycle, CRC, parse/packetize framework, PAT/PMT/CAT implementations, and message/event transport helpers.
- **Important symbols/config:** `_calc_crc32`, `__common_section_checks`, `_identify_section`, `_packetize_common_section`, `gst_mpegts_section_new`, `gst_mpegts_section_packetize`, PAT/PMT/CAT parse+packetize functions, section-to-message/event helpers.
- **Dependencies:** Descriptor parser module, internal section helpers, GStreamer miniobject/event/message APIs.
- **Integration role:** Central dispatch and serialization layer; SCTE module plugs into this via section type/table id and shared packetization rules.
- **Risks:** Some tables are unimplemented (`TSDT` parse FIXME); `gst_mpegts_section_new` expects ownership/shape-correct raw data from caller; malformed lengths can still be frequent failure point.
- **Study notes:** `short_section` logic controls CRC and header layout; section identification couples `table_id` with expected PID ranges.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gstmpegtssection.h`
- **Purpose:** Public section API/types for generic sections plus PAT/PMT/CAT structures and APIs.
- **Important symbols/config:** `GstMpegtsSection`, `GstMpegtsSectionType`, `GstMpegtsSectionTableID`, `GstMpegtsStreamType`, PAT/PMT structs and constructors, section/event/message APIs.
- **Dependencies:** Depends on descriptor API (`gstmpegtsdescriptor.h`) and GStreamer core.
- **Integration role:** Main public model for section-level PSI/SI handling across the library.
- **Risks:** Exposes many fields directly; incorrect manual mutation by callers can bypass invariants expected by packetizers.
- **Study notes:** Stream-type enum covers standard and selected newer/private values (e.g., JPEG-XS, VVC, user-private).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/meson.build`
- **Purpose:** Build/install manifest for the `gstmpegts` library, enum codegen, pkg-config metadata, and GIR generation.
- **Important symbols/config:** `mpegts_sources/headers`, inclusion of `gst-scte-section.c`, compile defs (`GST_USE_UNSTABLE_API`, `BUILDING_GST_MPEGTS`), `gnome.mkenums_simple`, `pkgconfig.generate`, dependency override.
- **Dependencies:** Requires `gst_dep`, `gstbase_dep`, GNOME Meson helpers, and optional GIR tooling.
- **Integration role:** Binds all parsed modules into `libgstmpegts-<api_version>` and exports headers/introspection.
- **Risks:** Header/source lists are authoritative for install/API exposure; omissions here silently break consumers.
- **Study notes:** `meson.override_dependency` makes subproject integration cleaner for in-tree dependents.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/mpegts-prelude.h`
- **Purpose:** Defines `GST_MPEGTS_API` visibility macro for shared-library export/import.
- **Important symbols/config:** `BUILDING_GST_MPEGTS` switch between `GST_API_EXPORT` and `GST_API_IMPORT`.
- **Dependencies:** Relies on GStreamer core headers/macros.
- **Integration role:** Included by public headers to control symbol visibility consistently.
- **Risks:** Misconfigured build defines can cause missing/hidden symbols at link/runtime.
- **Study notes:** Small but critical ABI boundary header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/mpegts.c`
- **Purpose:** Library initialization entrypoint.
- **Important symbols/config:** `gst_mpegts_initialize`, debug category init, calls to `__initialize_sections` and `__initialize_descriptors`.
- **Dependencies:** Internal init hooks from private header.
- **Integration role:** Required setup step before using helper library functionality (debug category, descriptor converter tables, section type transforms).
- **Risks:** If not called, behavior may be degraded/uninitialized in parts relying on explicit init.
- **Study notes:** Very thin orchestration file; most logic is delegated to section/descriptor subsystems.

