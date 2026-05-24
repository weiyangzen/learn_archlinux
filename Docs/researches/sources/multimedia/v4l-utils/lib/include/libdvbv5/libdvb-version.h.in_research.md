# Research: sources/multimedia/v4l-utils/lib/include/libdvbv5/libdvb-version.h.in

Source group: `group-026279-22058e4c43a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-v5-std.h`
- **Purpose:** Defines libdvbv5-specific frontend property IDs and quality/polarization enums that extend kernel DVB property space.
- **Important symbols/config:** `DTV_USER_COMMAND_START` (256), user props (`DTV_POLARIZATION`, `DTV_VIDEO_PID`, `DTV_COUNTRY_CODE`, etc.), stats props (`DTV_STATUS`, `DTV_BER`, `DTV_QUALITY`), sizing macros (`DTV_USER_NAME_SIZE`, `DTV_STAT_NAME_SIZE`), `enum dvb_sat_polarization`, `enum dvb_quality`.
- **Dependencies:** `dvb-frontend.h`; external translation tables (`dvb_user_name`, `dvb_stat_name`, delivery-system prop arrays) defined elsewhere.
- **Integration role:** Shared constants bridge scan/parse metadata (PIDs, LNB/DiSEqC info, quality estimates) with frontend control and reporting APIs.
- **Risks:** Numeric command-space coupling can break ABI if reordered; `DTV_NUM_KERNEL_STATS` is hardcoded (kernel evolution risk); relies on external name tables being aligned with macro indexes.
- **Study notes:** Verify implementations of `dvb_cmd_name()`/attribute-name lookups and where `DTV_QUALITY` is computed from kernel stats.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-vb2.h`
- **Purpose:** Public API for DVB streaming via videobuf2/demux buffers.
- **Important symbols/config:** `DVB_V5_MAX_STREAM_BUF_CNT` (10), `struct dvb_v5_stream_ctx`, queue/dequeue/export/init/deinit helpers, `dvb_v5_stream_to_file()`.
- **Dependencies:** `<linux/dvb/dmx.h>` (`struct dmx_buffer`), POSIX FDs.
- **Integration role:** Runtime streaming utility layer used by tools to mmap/request/export demux buffers and pipe stream to file.
- **Risks:** Fixed max buffer count; fd/resource lifecycle errors (unmap/close/export fd leaks); thread-safety not indicated.
- **Study notes:** Check implementation for timeout handling, nonblocking behavior, and `error`/`exit_flag` semantics.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/eit.h`
- **Purpose:** Parser model/API for DVB EIT (Event Information Table), including schedule/current event metadata.
- **Important symbols/config:** Table IDs/PID (`0x4E`, `0x4F`, PID `0x12`, schedule ranges), `struct dvb_table_eit_event`, `struct dvb_table_eit`, iterator macro, `dvb_time()`, `dvb_eit_running_status_name`.
- **Dependencies:** `header.h`, descriptors (`struct dvb_desc`), `time.h`, frontend params logging context.
- **Integration role:** Supplies EPG/event data for service presentation and scan metadata pipelines.
- **Risks:** Packed bitfields + endianness conversions; linked-list ownership/free correctness; buffer may be mutated during parse per docs.
- **Study notes:** Validate MJD/BCD time conversion path in `dvb_time()` and event descriptor parsing coverage.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/header.h`
- **Purpose:** Core MPEG-TS packet/table header structures and base parse/print hooks.
- **Important symbols/config:** `struct dvb_ts_packet_header`, `struct dvb_table_header`, `dvb_table_header_init()`, `dvb_table_header_print()`.
- **Dependencies:** stdint/ssize_t; consumed by most DVB/ATSC table parsers.
- **Integration role:** Foundational binary layout used across PAT/PMT/NIT/SDT/EIT/VCT/MGT decoders.
- **Risks:** Compiler/ABI sensitivity of packed bitfields; assumes parser corrects host endianness before field use.
- **Study notes:** Confirm bitfield ordering assumptions against target compilers/architectures used by project.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/libdvb-version.h.in`
- **Purpose:** Build-time template exposing library semantic version macros.
- **Important symbols/config:** `LIBDVBV5_VERSION_MAJOR/MINOR/PATCH`, `LIBDVBV5_VERSION`.
- **Dependencies:** Build system token substitution (`@MAJOR@`, etc.).
- **Integration role:** Compile-time/version-reporting metadata for consumers and diagnostics.
- **Risks:** Mis-substitution in build scripts can produce invalid macros/types.
- **Study notes:** Check generated `libdvb-version.h` in build output and where version macros are surfaced in CLI/API.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/mgt.h`
- **Purpose:** Parser model/API for ATSC MGT (Master Guide Table).
- **Important symbols/config:** `ATSC_TABLE_MGT` (`0xC7`), `struct atsc_table_mgt_table`, `struct atsc_table_mgt`, iterator macro, init/free/print APIs.
- **Dependencies:** `atsc_header.h`, descriptors (`struct dvb_desc`), frontend params context.
- **Integration role:** Discovers ATSC table types/PIDs/versions to drive further ATSC table acquisition.
- **Risks:** Iterator macro appears suspicious (`if (_mgt && _mgt->_table)` likely typo); packed bitfield/endian sensitivity; linked-list lifetime handling.
- **Study notes:** Inspect implementation and callsites for iterator macro usage/possible bug workaround.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/mpeg_es.h`
- **Purpose:** Structures/helpers for parsing MPEG Elementary Stream sequence/picture start headers.
- **Important symbols/config:** ES start codes (`SEQ_START`, `PIC_START`, etc.), GCC range macro `DVB_MPEG_ES_SLICES 0x01 ... 0xaf`, `struct dvb_mpeg_es_seq_start`, `struct dvb_mpeg_es_pic_start`, `enum dvb_mpeg_es_frame_t`, init/print APIs.
- **Dependencies:** stdint/ssize_t; frontend params for logging.
- **Integration role:** Low-level codec/header inspection for stream characterization.
- **Risks:** Uses GNU range-case style macro syntax (non-portable outside GCC-compatible toolchains); packed bitfields/endian conversions.
- **Study notes:** Verify intended usage of range macros (likely `switch case`), and confirm frame-type/string mapping consistency.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/mpeg_pes.h`
- **Purpose:** Parser model/API for MPEG PES headers including optional timing fields.
- **Important symbols/config:** PES magic/stream-id constants, GNU range macros for audio/video stream ID classes, `struct ts_t`, `struct dvb_mpeg_pes_optional`, `struct dvb_mpeg_pes`, init/free/print APIs.
- **Dependencies:** stdint/ssize_t; frontend params logger.
- **Integration role:** Decodes PES packet metadata (stream type, PTS/DTS) used by demux/analysis tools.
- **Risks:** Non-portable range macros; flexible array plus external buffer ownership can be error-prone; bitfield packing/endian assumptions.
- **Study notes:** Review `dvb_mpeg_pes_init()` bounds checks for optional header length and timestamp extraction correctness.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/mpeg_ts.h`
- **Purpose:** Parser model/API for MPEG Transport Stream packet header/adaptation field.
- **Important symbols/config:** `DVB_MPEG_TS` (`0x47`), packet size `188`, `struct dvb_mpeg_ts_adaption`, `struct dvb_mpeg_ts`, init/free/print APIs.
- **Dependencies:** stdint/ssize_t; frontend params logger.
- **Integration role:** First-stage TS packet decoding before PSI/SI table extraction or PES parsing.
- **Risks:** Typo-prone naming (`adaption`), variable-length adaptation data parsing complexity, packed bitfield ABI assumptions.
- **Study notes:** Inspect how `table_length` is computed/returned and how payload offset is derived when adaptation exists.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/nit.h`
- **Purpose:** Parser/API for DVB NIT (Network Information Table) and descriptor-driven callbacks.
- **Important symbols/config:** NIT IDs/PID (`0x40/0x41`, PID `0x10`), `struct dvb_table_nit`, `struct dvb_table_nit_transport`, iterator macro, descriptor callback typedefs, `dvb_table_nit_descriptor_handler()`.
- **Dependencies:** `header.h`, `descriptors.h`, descriptor enum/type system, frontend params.
- **Integration role:** Network/transponder discovery during scanning; callback mechanism integrates descriptor-specific scan expansion logic.
- **Risks:** Callback misuse can cause side effects/reentrancy issues; descriptor length parsing bugs can corrupt linked-list traversal.
- **Study notes:** Track concrete descriptor handlers (e.g., delivery-system descriptors) to understand scan growth behavior.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/pat.h`
- **Purpose:** Parser model/API for PAT (Program Association Table).
- **Important symbols/config:** `DVB_TABLE_PAT`, PID `0x0000`, `struct dvb_table_pat`, `struct dvb_table_pat_program`, iterator macro, init/free/print APIs.
- **Dependencies:** `header.h`; frontend params context.
- **Integration role:** Root PSI mapping from `service_id` to PMT PID; entry point for service graph construction.
- **Risks:** Linked-list parse/free correctness; reliance on accurate section length/version handling.
- **Study notes:** Confirm how `service_id==0` (NIT PID mapping case in MPEG-TS spec) is handled in implementation.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/pmt.h`
- **Purpose:** Parser model/API for PMT (Program Map Table) and stream-type identification.
- **Important symbols/config:** `DVB_TABLE_PMT`, extensive `enum dvb_streams`, `pmt_stream_name[]`, `struct dvb_table_pmt`, `struct dvb_table_pmt_stream`, iterator macro, init/free/print APIs.
- **Dependencies:** `header.h`, descriptors (`struct dvb_desc`), frontend params.
- **Integration role:** Maps each service to elementary streams and descriptors (audio/video/subtitle/CA/etc.).
- **Risks:** Stream-type enum is partial and includes vendor/private values; packed bitfields/endian handling; descriptor length fields are common parser failure points.
- **Study notes:** Check how unknown stream types are printed/mapped and where CA/descriptors are consumed by higher-level scan logic.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/sdt.h`
- **Purpose:** Parser model/API for SDT (Service Description Table).
- **Important symbols/config:** SDT IDs/PID (`0x42/0x46`, PID `0x0011`), `struct dvb_table_sdt`, `struct dvb_table_sdt_service`, iterator macro, init/free/print APIs.
- **Dependencies:** `header.h`, descriptors via `struct dvb_desc`, frontend params.
- **Integration role:** Provides service-level metadata and running/CA flags complementing PAT/PMT mappings.
- **Risks:** Bitfield interpretation for running status/free_CA_mode; linked-list descriptor lifecycle.
- **Study notes:** Correlate SDT `service_id` usage with PAT programs and EIT metadata fusion in scan results.

### `sources/multimedia/v4l-utils/lib/include/libdvbv5/vct.h`
- **Purpose:** Parser model/API for ATSC VCT (TVCT/CVCT) channel metadata.
- **Important symbols/config:** `ATSC_TABLE_TVCT`/`ATSC_TABLE_CVCT`, PID `0x1ffb`, `struct atsc_table_vct_channel`, `struct atsc_table_vct`, iterator macro, init/free/print APIs.
- **Dependencies:** `atsc_header.h`, descriptors (`struct dvb_desc`), frontend params, locale/charset conversion (noted in comments).
- **Integration role:** ATSC channel lineup mapping (major/minor numbers, modulation, frequency, flags) for tuning and UI/service naming.
- **Risks:** UTF-16 short-name conversion correctness and locale dependence; packed bitfield/endian fragility; CVCT-only flags present in shared struct.
- **Study notes:** Inspect `vct.c` conversion path for `__short_name` to `short_name` and validate descriptor-length bounds handling.

