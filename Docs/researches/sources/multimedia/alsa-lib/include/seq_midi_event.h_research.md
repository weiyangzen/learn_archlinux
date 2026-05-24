# Research: sources/multimedia/alsa-lib/include/seq_midi_event.h

Source group: `group-022881-7f543de10ffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-lib/include/pcm_rate.h`
- **Purpose:** External PCM sample-rate-converter plugin SDK for ALSA (`snd_pcm_rate_*` ABI between alsa-lib core and converter plugins).
- **Key symbols/config:** `SND_PCM_RATE_PLUGIN_VERSION` (`0x010003`), `snd_pcm_rate_info_t`, `snd_pcm_rate_ops_t`, flags `SND_PCM_RATE_FLAG_INTERLEAVED` / `SND_PCM_RATE_FLAG_SYNC_FORMATS`, entry macros `SND_PCM_RATE_PLUGIN_ENTRY` and `_CONF_ENTRY`.
- **Dependencies:** ALSA core types from `asoundlib.h` (`snd_pcm_format_t`, `snd_pcm_channel_area_t`, `snd_output_t`, config objects).
- **Integration role:** Plugins implement `open` + ops table; alsa-lib calls lifecycle hooks (`init/reset/convert/input_frames/output_frames/...`) during PCM hw/sw params and streaming.
- **Risks:** ABI/version mismatch across `old_ops`/`v2_ops`/current ops; `convert` vs `convert_s16` exclusivity; frame math errors can desync buffers.
- **Study notes:** Track protocol evolution fields added in v0x010002 and v0x010003 (`get_supported_rates`, `dump`, `get_supported_formats`).

### `sources/multimedia/alsa-lib/include/rawmidi.h`
- **Purpose:** Public ALSA RawMIDI API (open/IO/poll/params/status/info) for byte-stream MIDI I/O.
- **Key symbols/config:** stream enum (`INPUT`/`OUTPUT`), open flags (`APPEND`, `NONBLOCK`, `SYNC`), read modes (`STANDARD`, `TSTAMP`), clock types, UMP info flag `SND_RAWMIDI_INFO_UMP`.
- **Dependencies:** `asoundlib.h`, `pollfd`, `timespec`, ALSA opaque containers (`snd_rawmidi_info_t`, params/status).
- **Integration role:** Base transport layer used directly by apps and indirectly by UMP/sequencer tooling.
- **Risks:** Blocking/nonblocking misuse; timestamp mode/clock mismatch; confusion between device/subdevice vs stream direction.
- **Study notes:** API pattern repeats ALSA style: `*_sizeof`, `*_alloca`, `*_malloc/free/copy`, then getters/setters + apply call.

### `sources/multimedia/alsa-lib/include/search.h`
- **Purpose:** Bundled System V / GNU search API declarations (`hsearch`, `tsearch`, `lsearch`, etc.), effectively libc-style compatibility header.
- **Key symbols/config:** `ENTRY`, `ACTION` (`FIND`/`ENTER`), `VISIT`, comparator/action typedefs, reentrant `*_r` interfaces under `__USE_GNU`.
- **Dependencies:** `features.h`, `stddef.h`, legacy macros `__P`, `__PMT`, feature-test macros (`__USE_SVID`, `__USE_XOPEN_EXTENDED`, `__USE_GNU`).
- **Integration role:** Utility declarations for tree/hash/list search primitives used by code that expects these APIs through ALSA include surface.
- **Risks:** Feature-macro-dependent visibility; non-reentrant `hsearch/hcreate/hdestroy` use global table; old macro style may be fragile on non-glibc systems.
- **Study notes:** Distinguish thread-safe `_r` family from classic global-state APIs.

### `sources/multimedia/alsa-lib/include/seq.h`
- **Purpose:** Main ALSA sequencer client API (MIDI routing, ports, subscriptions, queues, events).
- **Key symbols/config:** `snd_seq_t`; open modes (`SND_SEQ_OPEN_*`); special addresses (`SUBSCRIBERS`, `BROADCAST`); large object families (`client_info`, `port_info`, `queue_*`, `remove_events`); event-type check macros.
- **Dependencies:** `asoundlib.h`; relies on sequencer event/address/time types from `seq_event.h`; poll + timer + config types.
- **Integration role:** User-space control plane for MIDI graph management and event flow; interfaces with kernel sequencer and now UMP-aware paths.
- **Risks:** High API surface complexity; capability/type bitmask misuse; queue timing semantics (tick vs realtime) easy to get wrong.
- **Study notes:** Newer UMP hooks are present (`snd_seq_ump_event_*`, UMP client/port fields), so legacy MIDI and UMP coexist in one API.

### `sources/multimedia/alsa-lib/include/seq_event.h`
- **Purpose:** Core sequencer event model definitions (event IDs, payload structs/unions, flags, timestamps, addresses).
- **Key symbols/config:** `enum snd_seq_event_type`, `snd_seq_event_t`, `snd_seq_ump_event_t`, flag bits (`TIME_STAMP_*`, `TIME_MODE_*`, `EVENT_LENGTH_*`, `PRIORITY`, `EVENT_UMP`).
- **Dependencies:** ALSA base include path; primitive C types; shared by `seq.h` and `seqmid.h`.
- **Integration role:** Data contract for all sequencer send/receive APIs and MIDI/queue/system notifications.
- **Risks:** Variable-length payload handling (`snd_seq_ev_ext_t`) and pointer lifetime; mixed fixed/variable event flags must match payload content.
- **Study notes:** UMP compatibility is achieved by extending event shape (`snd_seq_ump_event_t`) while keeping legacy fields aligned.

### `sources/multimedia/alsa-lib/include/seq_midi_event.h`
- **Purpose:** Converter API between raw MIDI byte streams and ALSA sequencer events.
- **Key symbols/config:** `snd_midi_event_t` parser state; `snd_midi_event_encode/decode`, byte-at-a-time encode, reset/init/no-status controls.
- **Dependencies:** `snd_seq_event_t` and ALSA base headers.
- **Integration role:** Bridge layer for applications/devices that speak bytes but want sequencer event semantics.
- **Risks:** Stateful parser misuse (not resetting encoder/decoder when stream boundaries change); buffer size sizing issues.
- **Study notes:** `no_status` toggles running-status behavior, important for interoperability/debugging of unusual MIDI streams.

### `sources/multimedia/alsa-lib/include/seqmid.h`
- **Purpose:** “Middle-level” convenience API/macros for constructing and routing sequencer events.
- **Key symbols/config:** event setup macros (`snd_seq_ev_set_*`), scheduling helpers (`_schedule_tick/_real`), queue control wrappers, simple port/connect helpers, UMP helpers (`snd_seq_ev_set_ump_data`).
- **Dependencies:** `seq.h`/`seq_event.h` types, `memset/memcpy`, errno (`-EINVAL`).
- **Integration role:** Reduces boilerplate for common sequencer tasks and encapsulates correct flag/field setup patterns.
- **Risks:** Macro side effects (arguments evaluated directly), easy accidental overwrite of prior flags/fields, pointer lifetime for variable data macros.
- **Study notes:** Prefer these helpers to manual field twiddling when building events, but audit macro-expanded behavior in complex expressions.

### `sources/multimedia/alsa-lib/include/sys.h`
- **Purpose:** Deprecated compatibility shim.
- **Key symbols/config:** compile-time `#warning` and unconditional include of `<alsa/asoundlib.h>`.
- **Dependencies:** `asoundlib.h`.
- **Integration role:** Keeps legacy includes building while nudging migration.
- **Risks:** Warning noise in strict builds; no standalone API content.
- **Study notes:** Safe migration target is direct `asoundlib.h` inclusion.

### `sources/multimedia/alsa-lib/include/timer.h`
- **Purpose:** ALSA timer/query API for timer discovery, configuration, control, and event reads.
- **Key symbols/config:** timer classes/slave classes, timer events (`START/STOP/...`), open flags (`NONBLOCK`, `TREAD`), query and runtime handles (`snd_timer_query_t`, `snd_timer_t`), params/status getters/setters.
- **Dependencies:** ALSA config/async/poll/timestamp types from `asoundlib.h`.
- **Integration role:** Timing backbone for sequencer and precise scheduling/clocking use cases.
- **Risks:** Event-read mode mismatch (`read` vs `tread` payload); queue/ticks configuration can cause overruns/latency if mis-set.
- **Study notes:** Distinguish global timer query path (`snd_timer_query_*`) from opened timer instance control path (`snd_timer_*`).

### `sources/multimedia/alsa-lib/include/topology.h`
- **Purpose:** ALSA topology builder/decoder API and extensive format documentation for DSP/control/DAI graph descriptions.
- **Key symbols/config:** `snd_tplg_t`; parser/build/decode/save APIs; object type enum (`SND_TPLG_TYPE_*`); many template structs (`*_template`) for controls, widgets, streams, PCM, links, DAIs.
- **Dependencies:** `stdint.h`; ALSA + SoC topology types (e.g., `snd_soc_tplg_private` expected from broader ALSA/kernel UAPI context).
- **Integration role:** Converts human-readable topology configs to kernel-consumable binary topology blobs and back.
- **Risks:** Very complex schema with cross-references and index/group semantics; flexible-array template structures require careful allocation/lifetime.
- **Study notes:** Header doubles as spec reference; useful to map text syntax sections to corresponding template structs before coding generators.

### `sources/multimedia/alsa-lib/include/type_compat.h`
- **Purpose:** Portability shim for missing errno and kernel-style scalar typedefs on non-Linux/libc variants.
- **Key symbols/config:** fallback defines (`EBADFD`, `ESTRPIPE`), type aliases (`__u16/__u32/__u64`, `__le*`, `__kernel_pid_t`, etc.), no-op `__bitwise`.
- **Dependencies:** standard integer/sys types must already be available via prior includes.
- **Integration role:** Normalizes expected kernel-like type names so ALSA sources compile across platforms (notably BSD ports).
- **Risks:** Macro/type redefinition conflicts if include order differs; hides platform differences that may still matter semantically.
- **Study notes:** Minimal shim by design; treat as compile-compat layer, not behavior-compat guarantee.

### `sources/multimedia/alsa-lib/include/ump.h`
- **Purpose:** ALSA user API for UMP (MIDI 2.0 Universal MIDI Packet) devices layered over rawmidi.
- **Key symbols/config:** `snd_ump_t`; open/read/write/poll/drain/drop; endpoint/block info containers with extensive get/set API; constants for groups/blocks/protocol capability flags.
- **Dependencies:** rawmidi types (`snd_rawmidi_*`), `timespec`, poll structs, ALSA config/types.
- **Integration role:** High-level UMP endpoint/block management plus packet I/O, bridging ALSA infrastructure to MIDI 2.0 semantics.
- **Risks:** Protocol capability/selection mismatches; interpreting block direction/group ranges incorrectly; partial migration confusion with legacy MIDI APIs.
- **Study notes:** Endpoint info and block info APIs are symmetric (alloc/clear/copy/get/set/info), enabling discovery/config tooling patterns.

### `sources/multimedia/alsa-lib/include/ump_msg.h`
- **Purpose:** Wire-level UMP packet layout definitions and helpers (MIDI1/MIDI2/utility/stream/flex-data/mixed-data structs/unions).
- **Key symbols/config:** many packed bitfield structs; enums for message types/statuses; inline extractors (`snd_ump_msg_hdr_*`, sysex helpers, byte extraction), `snd_ump_packet_length`.
- **Dependencies:** endianness macros (`__BYTE_ORDER`, `__LITTLE_ENDIAN`, `__BIG_ENDIAN`), fixed-width ints, ALSA base include.
- **Integration role:** Canonical representation for encoding/decoding UMP packets across ALSA components and applications.
- **Risks:** Bitfield + endianness portability hazards; compiler-specific packing/bit ordering can break ABI expectations if assumptions change.
- **Study notes:** Prefer provided inline accessors over direct bitfield access when possible to reduce endian/packing mistakes.

### `sources/multimedia/alsa-lib/include/use-case.h`
- **Purpose:** ALSA UCM (Use Case Manager) API for policy-driven audio routing/profile control (verbs/devices/modifiers).
- **Key symbols/config:** standard verb/device/modifier strings, TQ tags, manager handle `snd_use_case_mgr_t`, list/get/set/query functions, parser helpers for ctl/mixer IDs.
- **Dependencies:** includes `alsa/asoundlib.h`; uses control/mixer identifier types.
- **Integration role:** Policy/configuration layer above raw PCM/control APIs; selects route/mixer state based on scenario (HiFi, Voice Call, headset, etc.).
- **Risks:** Identifier-string protocol is flexible but error-prone; precedence/search behavior (`=` exact lookup, verb/device/modifier scopes) can confuse callers.
- **Study notes:** Header docs are operationally important: they define supported query keys, naming conventions, and semantics for linked cards, priorities, and jack metadata.

