# Research: sources/multimedia/alsa-utils/seq/aseqdump/Makefile.am

Source group: `group-023241-65aaba0d61fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/seq/aseqdump/Makefile.am`
**Purpose**
- Autotools build fragment for the `aseqdump` utility and its man page.

**Important symbols/configuration**
- `AM_CPPFLAGS = -I$(top_srcdir)/include`: adds project-wide include path.
- `bin_PROGRAMS = aseqdump`: declares binary target.
- `man_MANS = aseqdump.1`: installs man page.
- `EXTRA_DIST = aseqdump.1`: ensures man page is distributed in release tarballs.

**Dependencies**
- Relies on top-level autotools setup and include tree.
- Implicitly depends on ALSA build/link config elsewhere in the project.

**Integration role**
- Connects this subdir to packaging/install pipeline: executable in `bin`, docs in man section 1.

**Risks**
- Minimal; mostly metadata.
- If top-level include layout changes, `AM_CPPFLAGS` can become stale.

**Study notes**
- Good anchor for locating install surface (`aseqdump` + docs) before code-level analysis.

---

### `sources/multimedia/alsa-utils/seq/aseqdump/aseqdump.1`
**Purpose**
- User-facing CLI manual for `aseqdump` (ALSA sequencer event monitor).

**Important symbols/configuration**
- Declares options: `-h/-V/-l/-u/-r/-R/-N/-P/-p`.
- Documents MIDI client mode switching via `--ump=0|1|2`.
- Describes display semantics for raw vs normalized vs percent views.
- Defines port selector format `client:port,...` with client name/number support.

**Dependencies**
- Should stay synchronized with getopt handling in `aseqdump.c`.
- Semantics depend on ALSA sequencer + UMP support behavior.

**Integration role**
- Primary interface contract for users and downstream packagers.

**Risks**
- Drift risk: if code behavior changes without man-page updates.
- Numeric normalization claims should match conversion formulas in code (especially percent/normalized edge cases).

**Study notes**
- This man page already captures modern UMP-related options, indicating `aseqdump` has evolved beyond legacy MIDI event dumping.

---

### `sources/multimedia/alsa-utils/seq/aseqdump/aseqdump.c`
**Purpose**
- Implements `aseqdump`: opens ALSA sequencer client, optionally lists readable ports, subscribes to source ports, polls events, and prints decoded legacy MIDI + UMP event streams.

**Important symbols/configuration**
- Global state:
  - `snd_seq_t *seq`, `port_count`, `ports`, `stop`, `ump_version`, `view_mode`.
- CLI parsing:
  - `short_options = "hVlp:NPRu:r"` and matching `long_options`.
  - `--ump` sets client MIDI version (`0..2`) via `snd_seq_set_client_midi_version`.
  - `--raw` disables conversion via `snd_seq_set_client_ump_conversion(seq, 0)`.
- Core flow:
  - `init_seq()` -> `create_port()` -> `connect_ports()` -> nonblocking + `poll()` loop.
  - Input path selected by `ump_version`: `snd_seq_event_input` (legacy) vs `snd_seq_ump_event_input` (UMP).
- Decoding/formatting:
  - Legacy decoder: `dump_event`.
  - UMP dispatch: `dump_ump_event` by message type.
  - Specialized decoders: utility/system/MIDI1/MIDI2/SysEx7/SysEx8/mixed data/flex data/stream.
  - View conversion helpers: `midi1_data`, `midi1_pitchbend`, `midi2_velocity`, `midi2_data`, `midi2_pitchbend`, plus 0-based/1-based channel/group mapping.

**Dependencies**
- ALSA userspace API: `alsa/asoundlib.h`, sequencer APIs (`snd_seq_*`).
- UMP parsing helpers/types: `alsa/ump_msg.h`.
- Build-time config/version headers: `aconfig.h`, `version.h`.
- POSIX runtime: `poll`, signals, `getopt_long`.

**Integration role**
- Acts as an inspection/debugging tool in ALSA utilities suite.
- Bridges kernel/device MIDI events to human-readable diagnostics across legacy MIDI and MIDI 2.0 UMP domains.

**Risks**
- Likely field-selection bug:
  - In `dump_ump_midi2_event`, `SND_UMP_MSG_PITCHBEND` prints `m->channel_pressure.data` instead of pitchbend field.
- Likely formatting/data bug in Flex chord print:
  - `bass_alter1_type` and `bass_alter2_degree` are repeated; suggests copy/paste mismatch.
- Potential arithmetic/bitmask bug in stream FB info:
  - `(... >> 8) * 0xff` looks suspicious (likely intended masking, not multiplication).
- `parse_ports` grows `ports` with per-item `realloc`; fine for small lists, but inefficient.
- Several decode paths show raw hex/default fallbacks; unsupported/new statuses may appear opaque.
- TODO markers for SMF time/key signature decoding indicate known incompleteness.

**Study notes**
- Architecture is decoder-centric: one poll loop, many protocol-specific pretty-printers.
- `view_mode` significantly affects interpretation (raw vs normalized vs percent), so validation should test all three.
- Good targets for regression tests: MIDI2 pitchbend print path, flex chord formatting, FB info field extraction, and edge-value normalization boundaries.

