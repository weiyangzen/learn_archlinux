# Research: sources/multimedia/v4l-utils/lib/libdvbv5/dvb-legacy-channel-format.c

Source group: `group-026280-19dc16390f89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/README`
- **Purpose:** High-level map of `libdvbv5` components: MPEG-TS descriptor/table parsing, frontend control, scanning, demux, and channel file formats.
- **Important symbols/config:** Mentions compatibility goal (DVBv5 with DVBv3 fallback), bundled `dvb-frontend.h`, and generated `dvb-v5.h`.
- **Dependencies:** `iconv` for charset conversion; Linux DVB API headers and frontend ioctls.
- **Integration role:** Acts as module-level contract for how parsing, scan, frontend, and file I/O pieces fit together.
- **Risks/study notes:** Document is dated (2012) and partially stale (typos, incomplete status like “Patches are welcome”); treat as orientation, verify behavior in code.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/compat-soname.c`
- **Purpose:** ABI/soname compatibility shims preserving old exported symbols.
- **Important symbols/config:** Stubbed functions (`dvb_desc_service_location_*`, `dvb_desc_service_list_*`) and alias wrappers (`*_seek_by_sysname` -> `*_seek_by_adapter`).
- **Dependencies:** `descriptors.h`, `dvb-fe.h`, `dvb-dev.h`.
- **Integration role:** Keeps older binaries linkable across soname transitions without full feature behavior.
- **Risks/study notes:** Several shims are intentional no-ops/`-1`; callers expecting real parsing behavior may silently lose functionality.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/countries.c`
- **Purpose:** ISO-3166 country mapping and locale-based country guess.
- **Important symbols/config:** `country_list[]`, `dvb_country_a2_to_id`, `dvb_country_a3_to_id`, `dvb_guess_user_country`; `secure_getenv` fallback.
- **Dependencies:** libc (`bsearch`, `strcasecmp`, env vars, locale strings).
- **Integration role:** Supplies country defaults used by frontend/profile logic (notably ISDB defaults).
- **Risks/study notes:** `dvb_country_a3_to_id` uses `bsearch` over a table sorted by alpha-2, not alpha-3; alpha-3 lookups may be unreliable. Locale guessing is heuristic and intentionally skips generic English/POSIX locales.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/crc32.c`
- **Purpose:** MPEG-style CRC32 computation helper.
- **Important symbols/config:** `crctab[256]`; `dvb_crc32(uint8_t *data, size_t len, uint32_t crc)`.
- **Dependencies:** `libdvbv5/crc32.h`.
- **Integration role:** Used by table/section validation paths.
- **Risks/study notes:** Caller must provide correct initial seed/polynomial convention; function is minimal and does not enforce usage policy.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors.c`
- **Purpose:** Central descriptor and PSI/SI table parsing/dispatch infrastructure.
- **Important symbols/config:** `dvb_desc_parse`, `dvb_desc_print`, `dvb_desc_free`, global `dvb_descriptors[]`, `dvb_table_initializers[256]`, helper `dvb_bcd`, `dvb_hexdump`.
- **Dependencies:** Large set of descriptor/table-specific modules (`pat`, `pmt`, `nit`, `sdt`, ATSC/ISDB descriptor handlers, logging).
- **Integration role:** Core registry/dispatcher that connects raw section bytes to typed descriptor structs used across scan/file export logic.
- **Risks/study notes:** Many descriptor IDs remain unimplemented (`size=0`, `init=NULL`), so behavior falls back or errors depending on entry. Parse errors return early and can leave partially built chains if caller doesn’t handle cleanup carefully.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-demux.c`
- **Purpose:** Basic local demux utility functions (open/close/filter/read PMT PID).
- **Important symbols/config:** `xioctl` retry macro with `MAX_TIME`; `dvb_set_pesfilter`, `dvb_set_section_filter`, `dvb_get_pmt_pid`.
- **Dependencies:** Linux demux ioctls (`DMX_*`), device discovery via `dvb-dev`.
- **Integration role:** Legacy/simple demux control helper used by tools outside the higher abstraction layer.
- **Risks/study notes:** PAT parsing assumes one section contains full PAT. Error reporting mixes `perror`/`fprintf` and returns inconsistent errno style.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-dev-local.c`
- **Purpose:** Local backend implementing `dvb_dev_ops` over udev + direct device nodes.
- **Important symbols/config:** `dvb_local_find/open/close/read/...`, udev monitor thread, `dvb_dev_local_init`.
- **Dependencies:** `libudev`, optional `pthread`, frontend private helpers, demux ioctls.
- **Integration role:** Default concrete implementation behind generic `dvb-dev` API.
- **Risks/study notes:** Complex hotplug path has ownership/realloc edge cases; monitor thread cancellation and callback ownership must be handled carefully by users.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-dev-priv.h`
- **Purpose:** Private interface between `dvb-dev` core and backend implementations.
- **Important symbols/config:** `struct dvb_dev_ops`, `struct dvb_open_descriptor`, `struct dvb_device_priv`.
- **Dependencies:** Public `dvb-dev.h` plus private FE struct forward declarations.
- **Integration role:** Defines pluggable backend contract (local vs remote).
- **Risks/study notes:** API shape is broad; backend parity gaps (e.g., unsupported ops) can surface as runtime `NULL` handler behavior.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-dev-remote.c`
- **Purpose:** Remote backend using socket protocol to a `dvbv5-daemon`.
- **Important symbols/config:** protocol codec (`prepare_data`, `scan_data`), queued message/sequence matching, receive thread, ringbuffer for streamed reads, `dvb_dev_remote_init`.
- **Dependencies:** sockets, pthreads, endian helpers, remote daemon version handshake.
- **Integration role:** Enables frontend/demux operations over network via same `dvb_dev_ops` abstraction.
- **Risks/study notes:** High complexity and several FIXME markers; protocol parser/formatter is custom and fragile. Some command mappings appear copy/paste-prone, and memory ownership of remote `dvb_dev_list` results is explicitly unresolved.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-dev.c`
- **Purpose:** Backend-agnostic `dvb_dev_*` public wrappers and lifecycle management.
- **Important symbols/config:** `dvb_dev_alloc/free`, operation dispatch (`ops` table), logging setup, frontend override bridges (`dvb_set_sys`, `dvb_fe_get_parms`, etc.).
- **Dependencies:** local backend init, FE dummy context, private backend header.
- **Integration role:** Core glue layer exposing a stable API while delegating behavior to local/remote backend.
- **Risks/study notes:** Correctness relies on backend implementations honoring ownership and return conventions consistently.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-fe-priv.h`
- **Purpose:** Private FE state model and internal function declarations.
- **Important symbols/config:** `dvb_v5_fe_parms_priv`, stats/counter structs, country/satellite fields, internal `__dvb_*` function prototypes.
- **Dependencies:** public FE API + country enum + Linux DTV property types.
- **Integration role:** Shared internal contract for FE operations across local and remote implementations.
- **Risks/study notes:** Layout-sensitive (`public struct first`) for casting; misuse can break ABI assumptions internally.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-fe.c`
- **Purpose:** Frontend control: open/close, delivery system management, parameter get/set, stats, quality, SEC/DiSEqC helpers.
- **Important symbols/config:** `dvb_fe_open*`, `dvb_add_parms_for_sys`, `__dvb_set_sys`, `__dvb_fe_get_parms`, `__dvb_fe_set_parms`, `__dvb_fe_get_stats`, quality/CNR tables, engineering formatter.
- **Dependencies:** Linux FE ioctls, delivery-system metadata (`dvb-v5-std.h`), satellite helper module, NLS/logging.
- **Integration role:** Main tuning/stats engine used by scan/zap/file workflows.
- **Risks/study notes:** Large compatibility surface (DVBv3/v5) with many branches; legacy fallbacks and derived quality logic are error-prone and should be regression-tested across delsys/driver variants.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-file.c`
- **Purpose:** Read/write channel/transponder files (native + legacy formats) and build entries from scanned SI/PSI data.
- **Important symbols/config:** `dvb_read_file`, `dvb_write_file`, `dvb_parse_format_oneline`, `dvb_write_format_oneline`, `dvb_store_channel`, `adjust_delsys`, `fill_entry`.
- **Dependencies:** FE params, scan descriptors (PAT/PMT/NIT/SDT/VCT), descriptor helpers, country conversion.
- **Integration role:** Persistence/interchange layer between runtime scan results and user-facing channel files.
- **Risks/study notes:** Many parsing branches and realloc-based accumulators; malformed inputs or partial scan tables can produce partial entries or fallback naming.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-legacy-channel-format.c`
- **Purpose:** Declarative schema for legacy one-line channel formats (A/C/S/S2/T/T2).
- **Important symbols/config:** token tables (`channel_parse_*`), per-delsys parse table arrays, exported `channel_file_format`.
- **Dependencies:** `dvb-file` parser/writer and DTV enum names.
- **Integration role:** Format adapter that lets generic parser/writer handle legacy tools’ syntax.
- **Risks/study notes:** Mappings are table-driven and necessarily incomplete for new standards/features; unsupported values depend on fallback behavior in `dvb-file.c`.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-log.c`
- **Purpose:** Default logger with optional severity labels and ANSI colors.
- **Important symbols/config:** `loglevels[]`, `dvb_default_log`.
- **Dependencies:** stdio, tty detection, optional gettext.
- **Integration role:** Shared logging backend used across library when custom log callback is not installed.
- **Risks/study notes:** Not synchronized; concurrent threads can interleave log lines/colors.

## FILE: `sources/multimedia/v4l-utils/lib/libdvbv5/dvb-sat.c`
- **Purpose:** Satellite-specific logic: LNB catalog, LO/frequency conversion, DiSEqC/SEC command sequencing, satellite tuning prep.
- **Important symbols/config:** `lnb_array`, `dvb_sat_search_lnb/get_lnb`, `dvb_sat_set_parms`, `dvb_sat_real_freq`, DiSEqC frame builders.
- **Dependencies:** FE control functions (`dvb_fe_sec_*`, `dvb_fe_diseqc_*`), delivery-system constants.
- **Integration role:** Satellite specialization called from FE set/get parameter flows.
- **Risks/study notes:** Behavior depends heavily on correct LNB profile and sat/polarization settings; misconfiguration can silently produce wrong L-band frequency or DiSEqC routing.

