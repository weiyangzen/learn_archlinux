# Research: sources/multimedia/v4l-utils/include/linux/dvb/frontend.h

Source group: `group-026275-07f11b3bf44a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/include/linux/dvb/dmx.h`

**Purpose**
Defines the Linux DVB demux userspace ABI: enums, structs, and ioctls for configuring TS/PES/section filtering, streaming buffer workflows, and STC retrieval.

**Important symbols / configuration**
- Core routing enums: `enum dmx_output`, `enum dmx_input`, `enum dmx_ts_pes`.
- Section filter model:
  - `DMX_FILTER_SIZE` (16-byte filter/mask/mode arrays).
  - `struct dmx_filter`, `struct dmx_sct_filter_params`.
  - Section flags: `DMX_CHECK_CRC`, `DMX_ONESHOT`, `DMX_IMMEDIATE_START`.
- PES filter model: `struct dmx_pes_filter_params` with `pid/input/output/pes_type/flags`.
- Timing: `struct dmx_stc` (STC counter + base divisor).
- Streaming/MMAP queue API:
  - `struct dmx_requestbuffers`, `struct dmx_buffer`, `struct dmx_exportbuffer`.
  - Buffer flags in `enum dmx_buffer_flags` (CRC discard, TEI, continuity/counter issues).
- Ioctls:
  - Legacy/control/filtering: `DMX_START`, `DMX_STOP`, `DMX_SET_FILTER`, `DMX_SET_PES_FILTER`, `DMX_ADD_PID`, `DMX_REMOVE_PID`, etc.
  - Buffer queue path: `DMX_REQBUFS`, `DMX_QUERYBUF`, `DMX_QBUF`, `DMX_DQBUF`, `DMX_EXPBUF`.

**Dependencies**
- `#include <linux/types.h>` for fixed ABI integer types.
- `#include <time.h>` (not heavily used in shown declarations).
- Uses ioctl encoding macros (`_IO`, `_IOR`, `_IOW`, `_IOWR`) from broader kernel userspace headers.

**Integration role**
- Contract between DVB demux drivers and userspace tools/libs in `v4l-utils`.
- Supports both classic read-based demux output and modern queued buffer / dmabuf export flow.
- Works alongside frontend tuning APIs (`frontend.h`): frontend locks signal, demux extracts relevant PIDs/sections.

**Risks / pitfalls**
- ABI-sensitive layouts: packed semantics and exact field widths must not drift.
- Flag misuse can silently change behavior (`DMX_IMMEDIATE_START`, oneshot semantics).
- PID routing/output mode confusion (`DMX_OUT_TAP` vs `DMX_OUT_TS_TAP` vs `DMX_OUT_TSDEMUX_TAP`) can direct data to wrong device path.
- Buffer lifecycle misuse (`QBUF/DQBUF` ordering, `index` ownership) risks data loss.
- Legacy typedefs may mask newer API intent.

**Study notes**
- Treat this header as stable UAPI; prioritize compatibility over cleanup.
- Understand two planes: filter setup ioctls and stream buffer ioctls.
- When debugging stream loss, inspect `dmx_buffer.flags` and `count` first.

---

## `sources/multimedia/v4l-utils/include/linux/dvb/frontend.h`

**Purpose**
Defines Linux DVB frontend userspace ABI for tuner/demod control: capabilities, tuning properties (DVBv5), signal statistics, DiSEqC/LNB control, and legacy DVBv3 compatibility types.

**Important symbols / configuration**
- Capability and status bitmasks:
  - `enum fe_caps` (frontend feature support).
  - `enum fe_status` (`FE_HAS_LOCK`, `FE_TIMEDOUT`, `FE_REINIT`, etc.).
- Tuning parameter enums:
  - `fe_spectral_inversion`, `fe_code_rate`, `fe_modulation`, `fe_transmit_mode`,
    `fe_guard_interval`, `fe_hierarchy`, `fe_pilot`, `fe_rolloff`, `fe_delivery_system`.
- DVBv5 property command IDs:
  - `DTV_*` constants (`DTV_FREQUENCY`, `DTV_SYMBOL_RATE`, `DTV_DELIVERY_SYSTEM`, `DTV_ENUM_DELSYS`, stats commands, etc.).
  - `DTV_MAX_COMMAND` currently bound to `DTV_SCRAMBLING_SEQUENCE_INDEX`.
- Property/stat structs:
  - `struct dtv_stats`, `struct dtv_fe_stats`, `struct dtv_property`, `struct dtv_properties`.
  - `DTV_IOCTL_MAX_MSGS` limits property count per ioctl.
- Frontend metadata and control structs:
  - `struct dvb_frontend_info`, `dvb_diseqc_master_cmd`, `dvb_diseqc_slave_reply`.
- Ioctls:
  - Core v5: `FE_GET_INFO`, `FE_SET_PROPERTY`, `FE_GET_PROPERTY`, status reads, DiSEqC/tone/voltage.
  - Legacy v3: `FE_SET_FRONTEND`, `FE_GET_FRONTEND` plus deprecated v3 structs/enums.

**Dependencies**
- `#include <linux/types.h>` for ABI-safe integer types.
- Relies on ioctl macros and Linux DVB device node semantics in surrounding system headers/drivers.

**Integration role**
- Primary userspace entry point for tuning/monitoring DVB frontends before demux consumption.
- Couples with demux API: frontend selects delivery system/frequency/modulation; demux then filters TS/PES/sections.
- `v4l-utils` tooling likely uses `FE_SET/GET_PROPERTY` as canonical path, with v3 kept for compatibility.

**Risks / pitfalls**
- Mixed legacy/modern APIs in one header can cause accidental use of deprecated DVBv3 path.
- Many enums are delivery-system-specific; invalid combinations may fail silently or degrade lock behavior.
- Units differ by system (notably satellite frequency conventions); wrong units produce tuning failures.
- `dtv_property` union/packing and pointer field (`buffer.reserved2`) are ABI-sensitive.
- Capability bits and command IDs are numeric ABI; reordering/changing values is unsafe.

**Study notes**
- Prefer DVBv5 workflow (`DTV_DELIVERY_SYSTEM` + property batch + `DTV_TUNE`), avoid new code on DVBv3.
- Read `fe_caps` and `DTV_ENUM_DELSYS` early to constrain valid tune parameters.
- For quality diagnostics, use `DTV_STAT_*` with `dtv_fe_stats.scale` handling, not legacy scalar reads alone.

