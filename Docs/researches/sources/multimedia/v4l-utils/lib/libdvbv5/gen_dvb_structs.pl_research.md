# Research: sources/multimedia/v4l-utils/lib/libdvbv5/gen_dvb_structs.pl

Source group: `group-026281-113a94f707c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-scan.c`
- **Purpose:** Core transport-stream scanning pipeline: read DVB/ATSC SI tables (PAT/PMT/NIT/SDT/VCT), parse sections, and derive/update transponder entries.
- **Important symbols/config:** `dvb_read_sections()`, `dvb_parse_section()`, `dvb_get_ts_tables()`, `dvb_scan_transponder()`, `dvb_estimate_freq_shift()`, `dvb_scan_add_entry_ex()`, NIT descriptor callbacks (`add_update_nit_*`), `allow_section_gaps`, `other_nit`, timeout tables per delivery system.
- **Dependencies:** Demux/filter I/O (`dvb_set_section_filter`, `dvb_dmx_stop`, `read`, `select`), table initializers/free/print helpers (`pat/pmt/nit/sdt/vct` APIs), CRC (`dvb_crc32`), frontend parameter APIs, optional VB2 path (`dvb_v5_stream_*`).
- **Integration role:** High-level “discover + enrich” layer connecting tuner lock, demux section capture, table decoding, and scan-list growth/update for multi-standard DVB/ATSC/ISDB flows.
- **Risks:**  
  - `realloc` pattern in extension growth overwrites original pointer on failure (leak/loss path).  
  - Section completion bitmap logic (`is_all_bits_set`) effectively assumes one-word mask; fragile when `last_section` exceeds word width.  
  - `select(FD_SETSIZE, ...)` instead of `fd+1` can misbehave for large fds.  
  - Several descriptor handlers assume descriptor fields are valid/range-safe from parsed tables.
- **Study notes:** Good entry point for understanding scan behavior differences by standard and where NIT-driven transponder expansion occurs.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-v5-std.c`
- **Purpose:** Declares per-delivery-system property sets and metadata lookup tables for property/value naming.
- **Important symbols/config:** `sys_*_props` arrays, `dvb_v5_delivery_system[]`, `dvb_v5_attr_names[]`, `dvb_user_name[]`, `dvb_stat_name[]`, `dvb_user_attr_names[]`.
- **Dependencies:** Kernel DVB property enums (`DTV_*`, `SYS_*`) and string arrays exported by `dvb-v5.c` (`fe_*_name`, `delivery_system_name`).
- **Integration role:** Shared mapping layer used by parsing/printing/config code to know which properties apply and how to render values.
- **Risks:** Duplicate designated initializer for `[SYS_ATSCMH]` in `dvb_v5_delivery_system` (first set to `sys_atscmh_props`, later `NULL`) means final value is `NULL`; likely unintended capability loss.
- **Study notes:** Treat as a policy table: if behavior differs per standard, check here first.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-v5.c`
- **Purpose:** Auto-generated constant/name tables converting DVB enums/flags to printable strings or numeric bandwidth values.
- **Important symbols/config:** `fe_caps_name`, `fe_status_name`, `fe_code_rate_name`, `fe_modulation_name`, `fe_*_name`, `dvb_v5_name`, `delivery_system_name`.
- **Dependencies:** Generated against kernel DVB headers/enums; included via `dvb-v5.h`.
- **Integration role:** Central stringification/lookup source for logs, format conversions, and user-visible reporting.
- **Risks:** Generated table sizes/indexes are tightly coupled to header versions; stale generation can silently misalign names with enum values.
- **Study notes:** Don’t edit manually; regenerate from `gen_dvb_structs.pl` when kernel API changes.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-v5.h`
- **Purpose:** Auto-generated declarations for the enum/name lookup tables defined in `dvb-v5.c`.
- **Important symbols/config:** `struct fe_caps_name`, `struct fe_status_name`, extern declarations for all `fe_*_name`, `dvb_v5_name`, `delivery_system_name`.
- **Dependencies:** Includes public `libdvbv5/dvb-frontend.h` for enum constants.
- **Integration role:** Public/internal bridge so other libdvbv5 units can use generated lookup tables.
- **Risks:** Header/source generation drift causes link/runtime mismatches.
- **Study notes:** Regeneration pipeline is authoritative; manual edits are intentionally discouraged.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-vb2.c`
- **Purpose:** Implements DVB demux videobuf2 streaming helpers (request/map/qbuf/dqbuf/deinit) and stream-to-file copy loop.
- **Important symbols/config:** `xioctl()` retry logic (`EINTR`/`EAGAIN`, 1s cap), `dvb_v5_stream_init/deinit`, `dvb_v5_stream_qbuf/dqbuf/expbuf`, `dvb_v5_stream_to_file`, `STREAM_BUF_CNT/SIZ`.
- **Dependencies:** Linux DMX ioctls (`DMX_REQBUFS`, `DMX_QUERYBUF`, `DMX_QBUF`, `DMX_DQBUF`, `DMX_EXPBUF`), `mmap/munmap`, file I/O.
- **Integration role:** Optional high-throughput buffer path used by scanner and recorder-style flows instead of plain `read()`.
- **Risks:**  
  - No cleanup rollback in partial init failures (mapped buffers may leak until process exit).  
  - `munmap` uses `sc->buf_size` rather than queried `buf.length` (assumes equal).  
  - Minimal bounds validation around buffer indices/driver-returned metadata.
- **Study notes:** Useful for performance/latency investigations and DMX buffer lifecycle debugging.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-vdr-format.c`
- **Purpose:** Writes channel lists in VDR `channels.conf`-style format from internal `dvb_file` entries.
- **Important symbols/config:** Parse/format token maps (`vdr_parse_*`), per-standard field tables (`sys_*_table`), `vdr_file_format`, `dvb_write_format_vdr()`.
- **Dependencies:** `dvb-file` entry/property APIs, DVB enum name/value tables (`fe_bandwidth_name`, `DTV_*`, `SYS_*`).
- **Integration role:** Export adapter from normalized scan data to legacy VDR ecosystem format.
- **Risks:**  
  - Skips unsupported/malformed entries silently except stderr warnings.  
  - Some defaults are hardcoded (e.g., symbol-rate fallback), potentially lossy.  
  - Limited standards coverage (no generalized modern delsys superset).
- **Study notes:** Good reference for field ordering and per-standard unit conversions (kHz/MHz, PID serialization).

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-zap-format.c`
- **Purpose:** Defines zap-style channel file parsing schema/tokens for ATSC, DVB-C Annex A, DVB-S, DVB-T.
- **Important symbols/config:** `zap_parse_*` token tables, `sys_*_table` parse layouts, exported `channel_file_zap_format`.
- **Dependencies:** Shared parsing framework types (`dvb_parse_table`, `dvb_parse_file`) and DVB enums.
- **Integration role:** Input-format descriptor used by generic channel file parser to interpret legacy zap configs.
- **Risks:** Limited delsys support and static token sets can reject newer modulation/parameter values.
- **Study notes:** Pure schema file (no procedural parser logic); quickest place to confirm expected field order/tokens.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/gen_dvb_structs.pl`
- **Purpose:** Code generator that parses kernel `frontend.h` and emits `dvb-v5.h`/`dvb-v5.c` lookup tables.
- **Important symbols/config:** Mode-driven parser (`FE_CAPS`, `FE_STATUS`, etc.), `gen_fe()`, natural-like `sort_func()`, `output_arrays()`.
- **Dependencies:** Perl runtime; kernel headers layout/regex compatibility.
- **Integration role:** Build-time maintenance tool ensuring libdvbv5 enum/name tables track kernel API evolution.
- **Risks:** Regex-based parsing is brittle to header formatting/enum structure changes; generation failures can be subtle.
- **Study notes:** If enum mappings look wrong, validate generator input path normalization and regex assumptions first.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/meson.build`
- **Purpose:** Meson build definition for `libdvbv5` library, install headers, and pkg-config metadata.
- **Important symbols/config:** `libdvbv5_option` gate, source list, installed API header list, dependencies (`libudev`, `intl`, `rt`, threads), compile defines (`HAVE_DVBV5_REMOTE`, `LIBDVBV5_DOMAIN`), `pkg.generate`.
- **Dependencies:** Meson options and external libs; hard gate on `dep_libudev` presence.
- **Integration role:** Controls whether libdvbv5 is built/exported and what ABI/API artifacts are installed.
- **Risks:** If `libudev` missing, subdir exits early and disables library entirely; source/header lists are manual and can drift.
- **Study notes:** First stop for build inclusion/exclusion issues and missing symbol/source compilation surprises.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/parse_string.c`
- **Purpose:** DVB SI text decoding and charset conversion (including EN 300 468 control/emphasis handling) to configured output charset.
- **Important symbols/config:** `dvb_parse_string()`, `dvb_iconv_to_charset()`, `charset_conversion()`, `en300468_latin_00_to_utf8` table, `CS_OPTIONS="//TRANSLIT"`.
- **Dependencies:** `iconv`, frontend params (`default_charset`, `output_charset`), logging (`dvb-log`), charset specs (ISO-6937, ISO-8859 variants, UCS2, ARIB).
- **Integration role:** Common text normalization path for table descriptors (service/provider names, etc.) before storage/printing.
- **Risks:**  
  - Multiple allocations/reallocations lack comprehensive NULL checks.  
  - In charset selector `0x10` branch, bounds check is weak vs `src+2` access.  
  - UCS2 handling has explicit endianness FIXME.  
  - On iconv-open failure, raw copy may preserve control bytes/encoding artifacts.
- **Study notes:** Critical for internationalization correctness; test with non-Latin broadcasts and ARIB environments (`GCONV_PATH` hint).

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/parse_string.h`
- **Purpose:** Internal header exposing string conversion/parsing helpers with hidden visibility controls.
- **Important symbols/config:** `dvb_iconv_to_charset()` and `dvb_parse_string()` declarations; `#pragma GCC visibility push(hidden)`.
- **Dependencies:** `size_t`, forward decl of `struct dvb_v5_fe_parms`, build macro `HAVE_VISIBILITY`.
- **Integration role:** Shared internal contract for descriptor/table parsing units that need charset-safe string extraction.
- **Risks:** Signature drift vs implementation would break many table parsers; visibility macros depend on compiler support.
- **Study notes:** Small but central ABI seam for text handling internals.

