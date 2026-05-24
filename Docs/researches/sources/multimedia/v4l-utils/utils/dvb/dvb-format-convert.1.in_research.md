# Research: sources/multimedia/v4l-utils/utils/dvb/dvb-format-convert.1.in

Source group: `group-026301-d20062862524`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/utils/dvb/README`
- **Purpose:** High-level overview of DVB utilities (`dvb-fe-tool`, `dvb-format-convert`, `dvbv5-scan`, `dvbv5-zap`), shared channel/service file format, and satellite usage notes.
- **Important symbols/configuration:** INI-like channel format (`[name]`, `KEY=VALUE`), mixed channel+service model, satellite knobs (`-l`, `-S`, `-U`, `-W`) and DISEqC/LNB behavior assumptions.
- **Dependencies:** Conceptual dependency on Linux DVB API v5 (with v3 compatibility path), MPEG-TS tables, DISEqC/LNB support in libdvbv5.
- **Integration role:** Entry-point documentation tying CLI tools to shared parsing/tuning/scanning behavior and expected file interchange.
- **Risks:** Documentation age (2013) and explicit “yet to be tested”/“experimental” statements imply potential drift from current code and incomplete satellite edge-case handling.
- **Study notes:** Treat as design intent, then verify actual option support and behavior in each tool’s `.c` and `.1.in` files.

### `sources/multimedia/v4l-utils/utils/dvb/dvb-fe-tool.1.in`
- **Purpose:** Man page for frontend inspection/control utility.
- **Important symbols/configuration:** Core modes are capability display (default), `--set-delsys`, `--get`, `--femon`, optional acoustic bell.
- **Dependencies:** Documents frontend stats exposure from DVB API and terminal behavior (colors/bell).
- **Integration role:** User-facing contract for `dvb-fe-tool` CLI.
- **Risks:** Appears partially stale versus code (man page mentions `-3/--dvbv3`; code adds remote/device-monitor/count options not documented here).
- **Study notes:** Cross-check with `dvb-fe-tool.c` before relying on automation or scripts.

### `sources/multimedia/v4l-utils/utils/dvb/dvb-fe-tool.c`
- **Purpose:** Implements frontend introspection/change, stats monitoring, optional remote daemon connection, and device-change monitor.
- **Important symbols/configuration:** `parse_opt`, `print_frontend_stats`, `get_show_stats`, `dev_change_monitor`; globals for `adapter`, `frontend`, `delsys`, `femon`, `count`, `server/port`.
- **Dependencies:** `libdvbv5` device/frontend APIs (`dvb_dev_*`, `dvb_fe_*`), `argp`, signals, optional NLS/gettext.
- **Integration role:** Lightweight CLI wrapper around libdvbv5 primitives; can operate local or via `dvbv5-daemon` (`-H/-T`).
- **Risks:** Option/docs mismatch; `set_params` path is stubbed (`#if 0`); some early returns skip cleanup; signal timeout logic is coarse and may force exit.
- **Study notes:** Good reference for minimal frontend-stat rendering and quality-color mapping.

### `sources/multimedia/v4l-utils/utils/dvb/dvb-format-convert.1.in`
- **Purpose:** Man page for converting channel/service files among `dvbv5`, `channel`, `zap`, `vdr`.
- **Important symbols/configuration:** `-I/-O` format selectors, `-s` required for ZAP-related conversions due to missing standard metadata in legacy format.
- **Dependencies:** Relies on libdvbv5 format readers/writers and delivery-system mapping semantics.
- **Integration role:** Defines migration path between legacy dvb-apps artifacts and newer dvbv5 format.
- **Risks:** Legacy format information loss is explicit (single audio/video PID assumptions, missing fields).
- **Study notes:** Useful for understanding fidelity limits when round-tripping old configs.

### `sources/multimedia/v4l-utils/utils/dvb/dvb-format-convert.c`
- **Purpose:** Thin CLI adapter around `dvb_read_file_format` + `dvb_write_file_format`.
- **Important symbols/configuration:** `struct arguments`, `parse_opt`, `convert_file`; validation gate rejects unknown formats and invalid/missing ZAP delivery system.
- **Dependencies:** `libdvbv5/dvb-file.h` plus `argp` and i18n scaffolding.
- **Integration role:** Batch conversion utility used in toolchain prep/migration workflows.
- **Risks:** Very limited error detail propagation; excludes `SYS_ISDBS` for ZAP path; some included headers are unused, suggesting historical carry-over.
- **Study notes:** Clean example of centralized format conversion via libdvbv5 APIs rather than ad-hoc parsing.

### `sources/multimedia/v4l-utils/utils/dvb/dvbv5-daemon.c`
- **Purpose:** Experimental TCP daemon exposing remote DVB device operations via custom RPC framing.
- **Important symbols/configuration:** Length-prefixed protocol with `prepare_data`/`scan_data`, command dispatch table (`methods[]`), async DVR/demux read thread, descriptor tree (`tsearch`/`tfind`), global `dvb_fd` lock-owner concept.
- **Dependencies:** `libdvbv5` private/public internals, pthreads, sockets/TCP, endian helpers, polling, optional backtrace.
- **Integration role:** Backend for remote mode used by tools that call `dvb_dev_remote_init` (`dvb-fe-tool`, `dvbv5-zap`).
- **Risks:** Multiple serious correctness/concurrency issues: thread arg lifetime bug (`&fd` passed to new thread), suspicious mutex unlocks in `dev_open`, non-async-signal-safe signal handler patterns, global shared-state races, no transport security/auth, and protocol fragility.
- **Study notes:** Treat as prototype code path; high-value area for hardening if remote access is needed in production.

### `sources/multimedia/v4l-utils/utils/dvb/dvbv5-scan.1.in`
- **Purpose:** Man page for transponder/service scanning and channel-file generation.
- **Important symbols/configuration:** Input/output format controls, NIT behavior (`-N`, `-p`, `-F`), frontend-derived params (`-G`), satellite/DISEqC knobs, timeout multiplier.
- **Dependencies:** Assumes MPEG-TS table parsing (PAT/PMT/SDT/NIT) and frontend stat polling.
- **Integration role:** User guide for discovery stage that feeds `dvbv5-zap`/other consumers with generated service files.
- **Risks:** Contains options/claims that may not exactly match current implementation (`-3` noted here but absent in code; ZAP support nuance differs).
- **Study notes:** Read together with `run_scan()` to understand when discovered transponders are appended.

### `sources/multimedia/v4l-utils/utils/dvb/dvbv5-scan.c`
- **Purpose:** Scans initial frequency list, tunes each transponder, parses services, writes output config.
- **Important symbols/configuration:** `run_scan`, `check_frontend`, `print_frontend_stats`; arguments for NIT merge policy, timeout scaling, LNB/satellite settings, country charset hints.
- **Dependencies:** `libdvbv5` scan/demux/frontend APIs, DVB demux ioctl abstractions, optional streaming context (`dvb-vb2`).
- **Integration role:** Discovery producer that builds rich dvbv5/channel/zap/vdr outputs for later tuning/recording.
- **Risks:** Doc/code drift on format support (code rejects `FILE_ZAP` input in current checks); potential invalid free (`free(args.demux_dev)` though it points to internal device struct field); some early-error leak paths.
- **Study notes:** The sys-remap block (e.g., Annex C/B to A/ATSC) is important for legacy format compatibility behavior.

### `sources/multimedia/v4l-utils/utils/dvb/dvbv5-zap.1.in`
- **Purpose:** Man page for tuning/monitoring/recording services.
- **Important symbols/configuration:** Channel file selection, PID selection (`-A/-V/-E/-P`), monitor mode (`-m`), recording (`-r/-o/-p`), satellite options, remote options, timeout/exit controls.
- **Dependencies:** Depends on availability of proper service metadata (especially PIDs) in input files.
- **Integration role:** Operational consumer of scan/channel configs for live tune and TS extraction.
- **Risks:** Like other man pages, includes options likely drifted from code (`-3` mention) and may under-document newer flags.
- **Study notes:** Examples clarify real-world workflow: scan -> zap/record -> external player reads DVR/TS.

### `sources/multimedia/v4l-utils/utils/dvb/dvbv5-zap.c`
- **Purpose:** Main tuning tool supporting lock monitoring, PID filtering, TS record to file/stdout/pipe, traffic monitor, and optional remote daemon backend.
- **Important symbols/configuration:** `parse` (channel/frequency resolution), `setup_frontend`, `check_frontend`, `do_traffic_monitor`, `copy_to_file`; many mode flags in `struct arguments`.
- **Dependencies:** `libdvbv5` (frontend, demux, file parsing, stream I/O, country helpers), Linux DVB demux constants, signal timers.
- **Integration role:** Runtime execution point after scan/convert; binds frontend tuning to demux filter programming and output pipeline.
- **Risks:** Complex mode matrix with many branches and error exits; potential resource-leak/error-path fragility; fixed `/tmp/dvr-pipe` behavior for remote DVR can be operationally brittle; documentation mismatch in some long options (`non-numan` typo in code).
- **Study notes:** Strong reference for PID filter setup patterns (`DMX_PES_*`, `DMX_OUT_TS_TAP` vs decoder) and practical TS continuity monitoring.

### `sources/multimedia/v4l-utils/utils/dvb/meson.build`
- **Purpose:** Build definitions for DVB utilities.
- **Important symbols/configuration:** Shared dependency bundle `dvb_common_deps`; executables for `dvb-fe-tool`, `dvbv5-zap`, `dvbv5-scan`, `dvb-format-convert`, `dvbv5-daemon`; daemon gets `-DHAVE_DVBV5_REMOTE`.
- **Dependencies:** `argp`, `intl`, `libdvbv5`, `libudev`, threads, `xmlrpc` are linked broadly via common deps.
- **Integration role:** Connects sources to install targets and man page registration.
- **Risks:** Broad common dependency set may over-constrain builds (tools that do not use XMLRPC still inherit it); no daemon man page registration here.
- **Study notes:** Good map of which binaries are first-class build artifacts in this subtree.

