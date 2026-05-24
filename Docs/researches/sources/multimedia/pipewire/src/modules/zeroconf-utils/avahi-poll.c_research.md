# Research: sources/multimedia/pipewire/src/modules/zeroconf-utils/avahi-poll.c

Source group: `group-025651-93b5d10bbdce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/src/modules/zeroconf-utils/avahi-poll.c`

- **Purpose**
  - Adapts Avahi’s `AvahiPoll` interface onto PipeWire’s main loop (`pw_loop`) and timer queue (`pw_timer_queue`), so Avahi I/O watches and timeouts run inside PipeWire’s event system.

- **Important symbols / configuration**
  - `struct impl`: owns exported `AvahiPoll api`, `pw_context`, `pw_loop`, `pw_timer_queue`.
  - `struct AvahiWatch`: maps Avahi watch to `spa_source`; uses `dispatching` guard to avoid use-after-free during callback.
  - `struct AvahiTimeout`: maps Avahi timeout to `pw_timer`.
  - Event translators: `from_pw_events()` / `to_pw_events()`.
  - Public API: `pw_avahi_poll_new()` / `pw_avahi_poll_free()`.

- **Dependencies**
  - PipeWire loop/timer APIs (`pw_loop_add_io`, `pw_loop_update_io`, `pw_loop_destroy_source`, `pw_timer_queue_add/cancel`).
  - Avahi callback contracts (`AvahiPoll`, watch/timeout callbacks).
  - `gettimeofday()` for Avahi-compatible realtime timeout math.

- **Integration role**
  - Foundational glue used by zeroconf client creation (`avahi_client_new(zc->poll, ...)` in `zeroconf.c`).

- **Risks**
  - Timeout base uses wall clock (`gettimeofday`): clock jumps can skew scheduling.
  - `timeout_update()` ignores `schedule_timeout()` error return.
  - Lifetime correctness depends on `dispatching` discipline in callbacks.

- **Study notes**
  - Good example of cross-loop adaptation and deferred free pattern (`dispatching` + `source == NULL` check).

---

## FILE: `sources/multimedia/pipewire/src/modules/zeroconf-utils/avahi-poll.h`

- **Purpose**
  - Small public bridge header exposing Avahi poll adapter construction/destruction.

- **Important symbols / configuration**
  - `AvahiPoll* pw_avahi_poll_new(struct pw_context *context);`
  - `void pw_avahi_poll_free(AvahiPoll *p);`

- **Dependencies**
  - Avahi client types and PipeWire context type.

- **Integration role**
  - Included by `zeroconf.c` to instantiate Avahi client with PipeWire loop integration.

- **Risks**
  - No ownership notes in header; callers must infer lifecycle rules from implementation.

- **Study notes**
  - API surface is intentionally minimal; all behavior is in `avahi-poll.c`.

---

## FILE: `sources/multimedia/pipewire/src/modules/zeroconf-utils/zeroconf.c`

- **Purpose**
  - Implements PipeWire zeroconf announce/browse manager over Avahi.
  - Tracks configured entries (announce or browse), discovered services, and emits listener events (`added`, `removed`, `error`, `destroy`).

- **Important symbols / configuration**
  - Core structs:
    - `pw_zeroconf`: global state (`AvahiClient`, `AvahiPoll`, listeners, entry list, `discover_local`, refcount).
    - `entry`: per user-keyed action (`TYPE_ANNOUNCE`/`TYPE_BROWSE`) with properties and Avahi group/browser handles.
    - `service`: resolved discovered service + derived `pw_properties`.
  - Key flows:
    - Browse: `do_browse()` → `browser_cb()` → `avahi_service_resolver_new()` → `resolver_cb()` → `service_new()` + `added` event.
    - Announce: `do_announce()` builds TXT from props and commits `AvahiEntryGroup`.
  - Config parsing from dict keys (defined in header): interface/proto/type/domain/name/host/port/subtypes/resolve-proto.
  - Local discovery toggle: `zeroconf.discover-local` (default `true`).

- **Dependencies**
  - Avahi client/browser/publish/lookup APIs.
  - PipeWire properties, context, logging, hook-list/event dispatch.
  - SPA JSON parser for `zeroconf.subtypes` array text.

- **Integration role**
  - Higher-level utility module likely consumed by PipeWire zeroconf-enabled modules to publish services and observe discovered peers via callback listeners.

- **Risks**
  - `STR_TO_PROTO(s)` uses `atoi`; invalid strings silently map to IPv4 (`!=6` path), which may mask config errors.
  - `port = atoi(...)` lacks range validation (uint16 target).
  - Partial failure behavior in announce/browse updates may leave prior state active.
  - Discovery filtering (`AVAHI_LOOKUP_RESULT_LOCAL`) depends on Avahi flags; behavior should be validated in mixed network setups.

- **Study notes**
  - `set_entry()` uses `(type,user)` as identity; `user` pointer stability is critical for update/remove semantics.
  - Address formatting adds `%ifindex` zone suffix for link-local IPv6 and 169.254/16 IPv4, improving connectability.

---

## FILE: `sources/multimedia/pipewire/src/modules/zeroconf-utils/zeroconf.h`

- **Purpose**
  - Public API and property-key contract for zeroconf utility.

- **Important symbols / configuration**
  - Property keys:
    - Control inputs: `PW_KEY_ZEROCONF_IFINDEX`, `...PROTO`, `...NAME`, `...TYPE`, `...DOMAIN`, `...HOST`, `...PORT`, `...SUBTYPES`, `...RESOLVE_PROTO`, `...DISCOVER_LOCAL`.
    - Output/discovery fields: `...HOSTNAME`, `...ADDRESS`, `...PORT`.
  - Event interface: `struct pw_zeroconf_events` with `destroy/error/added/removed`.
  - Lifecycle/operations:
    - `pw_zeroconf_new`, `pw_zeroconf_destroy`
    - `pw_zeroconf_set_announce`, `pw_zeroconf_set_browse`
    - `pw_zeroconf_add_listener`

- **Dependencies**
  - PipeWire core headers/types and SPA dict/hook types (via includes).

- **Integration role**
  - Defines the module boundary for external callers configuring announcements/discovery and receiving results.

- **Risks**
  - Comment typo: `"4" ot "6"` in `PW_KEY_ZEROCONF_PROTO` description.
  - API docs are brief; caller-side expectations (ownership/threading) are implicit.

- **Study notes**
  - Header establishes stable key namespace (`zeroconf.*`) used both as input controls and emitted metadata.

