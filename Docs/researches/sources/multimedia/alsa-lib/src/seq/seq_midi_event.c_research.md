# Research: sources/multimedia/alsa-lib/src/seq/seq_midi_event.c

Source group: `group-022906-60142713b704`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-lib/src/seq/Makefile.am`
- **Purpose:** Defines how the sequencer sub-library (`libseq.la`) is built inside alsa-lib.
- **Important symbols/config:** `EXTRA_LTLIBRARIES`, `libseq_la_SOURCES`, conditional `KEEP_OLD_SYMBOLS` (adds `seq_old.c`), `AM_CPPFLAGS=-I$(top_srcdir)/include`.
- **Dependencies:** Automake/libtool; source set includes hardware backend, core API, MIDI/event conversion, symbol glue, compatibility stubs.
- **Integration role:** Build-time composition point for the sequencer stack; determines whether legacy ABI placeholders are shipped.
- **Risks:** Mis-setting `KEEP_OLD_SYMBOLS` can break legacy binary compatibility expectations.
- **Study notes:** Treat this file as the module boundary map before reading implementation files.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq.c`
- **Purpose:** Main public sequencer API implementation plus extensive in-file docs for sequencer concepts (clients/ports/queues/events/subscriptions, MIDI2/UMP).
- **Important symbols/config:** `snd_seq_open*`, `snd_seq_close`, `snd_seq_*_info_*` getters/setters, queue/port/subscription APIs, output/input buffering (`obuf/ibuf/tmpbuf`), `snd_seq_remove_events`, UMP wrappers (`snd_seq_ump_*`), `snd_seq_open_conf` dynamic backend loader.
- **Dependencies:** `seq_local.h` (`snd_seq_t`, `snd_seq_ops_t`), ALSA config/dlopen helpers, POSIX `poll`, backend ops table (`seq->ops`).
- **Integration role:** High-level façade; marshals arguments/state and dispatches to transport backend (`seq_hw.c`) through function pointers.
- **Risks:**
  - Buffer/event-length correctness is central; variable-length events rely on careful pointer math.
  - Legacy/UMP interoperability uses flag rewriting (`clear_ump_for_legacy_apps`), easy area for subtle regressions.
  - `snd_seq_query_subscribe_get_time_real()` checks `SNDRV_SEQ_PORT_SUBS_TIMESTAMP` instead of `...TIME_REAL` in this snapshot, which looks like a likely logic bug.
- **Study notes:** Follow critical path `snd_seq_open -> snd_seq_open_noupdate -> snd_seq_open_conf -> backend open`, then `snd_seq_event_output*`/`snd_seq_event_input*` for runtime data flow.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_event.c`
- **Purpose:** Declares static event-type classification table used to describe event payload/storage semantics.
- **Important symbols/config:** `snd_seq_event_types[256]`, macros `FIXED_EV`, `_SND_SEQ_TYPE`, `_SND_SEQ_TYPE_OPT`.
- **Dependencies:** ALSA event constants/macros from `local.h`.
- **Integration role:** Central metadata table for event behavior (fixed vs variable, note/control/queue/message classes).
- **Risks:** Table drift when new event constants are added can cause mismatched parsing/handling.
- **Study notes:** Useful as a compact “event taxonomy” reference before tracing encoding/decoding paths.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_hw.c`
- **Purpose:** Hardware/backend implementation of sequencer operations using `/dev/snd/seq` ioctl/read/write/fcntl.
- **Important symbols/config:** `snd_seq_hw_t {fd, version}`, `snd_seq_hw_ops` vtable, `snd_seq_hw_open`, protocol checks (`SNDRV_SEQ_IOCTL_PVERSION`, `SNDRV_PROTOCOL_VERSION`), UMP info ioctls.
- **Dependencies:** Kernel sequencer ioctl ABI (`SNDRV_SEQ_IOCTL_*`), device open helper `snd_open_device`, POSIX `ioctl/read/write/fcntl`.
- **Integration role:** Concrete transport layer plugged into `seq.c` via `seq->ops`; all real kernel interaction lives here.
- **Risks:**
  - Strong kernel-version gating; unsupported fields/features return `-EINVAL`/`-ENOTTY`.
  - ABI assumptions in UMP info buffer handling (`*(int *)buf.info = -1`) are layout-sensitive.
  - Partial-write/read behavior is delegated upward; robustness depends on `seq.c` buffer loops.
- **Study notes:** This file maps almost 1:1 from public API verbs to ioctls, making it the best place to confirm kernel contract details.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_local.h`
- **Purpose:** Internal sequencer-private definitions shared across seq module C files.
- **Important symbols/config:** `snd_seq_ops_t` function-pointer interface, internal `struct _snd_seq` state layout, buffer defaults (`SND_SEQ_OBUF_SIZE`, `SND_SEQ_IBUF_SIZE`), `snd_seq_hw_open` declaration.
- **Dependencies:** `local.h` type universe and ALSA/public structs.
- **Integration role:** Internal contract binding public wrappers (`seq.c`) to backend (`seq_hw.c`) and mid-level helpers.
- **Risks:** Any mismatch between struct fields and users in `.c` files can cause memory/logic errors; not stable as public ABI.
- **Study notes:** Read this header first when reasoning about lifecycle, buffer ownership, and backend dispatch.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_midi_event.c`
- **Purpose:** Stateful MIDI byte-stream ↔ sequencer-event codec.
- **Important symbols/config:** `snd_midi_event_t` parser state, `status_event[]` mapping, `snd_midi_event_encode*`, `snd_midi_event_decode`, running-status control (`snd_midi_event_no_status`), extra decoders for 14-bit/RPN/NRPN.
- **Dependencies:** MIDI constants and sequencer event structs from `local.h`; malloc/free.
- **Integration role:** Bridge between raw MIDI transport bytes and ALSA sequencer event model used by applications.
- **Risks:**
  - `snd_midi_event_encode_byte()` assumes `dev->buf` exists; creating parser with `bufsize=0` then encoding would be unsafe.
  - SYSEX lifetime is tied to parser buffer; callers must copy data if needed after next parser mutation.
- **Study notes:** Track parser state vars (`type`, `qlen`, `read`, `lastcmd`) to understand running status and message assembly.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_old.c`
- **Purpose:** Legacy symbol placeholders to keep old binaries linkable.
- **Important symbols/config:** Stubbed `snd_instr_*` APIs returning neutral values or `-ENXIO`.
- **Dependencies:** Compiled conditionally via `KEEP_OLD_SYMBOLS`.
- **Integration role:** ABI-compatibility shim; intentionally non-functional behavior.
- **Risks:** Legacy callers may “succeed” on no-op functions and fail later semantically; behavior is compatibility-first, not feature-complete.
- **Study notes:** Treat as compatibility surface only; no active sequencer logic here.

## FILE: `sources/multimedia/alsa-lib/src/seq/seq_symbols.c`
- **Purpose:** Static-link symbol retention helper for non-PIC builds.
- **Important symbols/config:** `_snd_module_seq_hw`, `snd_seq_open_objects[]`, `snd_seq_open_symbols()`.
- **Dependencies:** Non-PIC build mode.
- **Integration role:** Ensures backend open symbols are reachable when dynamic loading path is not used.
- **Risks:** If new backends are added but not listed, static builds may miss them.
- **Study notes:** Small but important for understanding why `snd_seq_open_conf` calls `snd_seq_open_symbols()`.

## FILE: `sources/multimedia/alsa-lib/src/seq/seqmid.c`
- **Purpose:** Mid-level convenience APIs built on top of core seq functions.
- **Important symbols/config:** Queue controls (`snd_seq_control_queue`), simple port connect/disconnect/create helpers, client-pool setters, address parser (`snd_seq_parse_address`), UMP endpoint/block creation (`snd_seq_create_ump_endpoint`, `snd_seq_create_ump_block`).
- **Dependencies:** `seq_local.h`, polling, core APIs from `seq.c`, UMP structs/cap flags.
- **Integration role:** Ergonomic wrappers for common workflows and higher-level UMP virtual-device setup.
- **Risks:**
  - `snd_seq_parse_address` uses prefix matching on client names; ambiguous prefixes can pick unintended client.
  - UMP endpoint/block creation has multi-step side effects (client mode, port creation, metadata writes); partial failures require cleanup paths.
- **Study notes:** For MIDI 2.0 virtual device flow, read endpoint creation then `update_group_ports` then block creation; this is the high-level orchestration layer.

