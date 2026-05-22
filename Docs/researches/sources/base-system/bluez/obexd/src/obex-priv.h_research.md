# Research: sources/base-system/bluez/obexd/src/obex-priv.h

## Purpose
Private OBEX session structure shared across internal source files.

## Important symbols/config
- `struct obex_session` stores transport channel, protocol metadata, transfer state, service pointers, and driver/object state.
- Fields include headers/data caches (`apparam`, `nonhdr`), transfer counters (`pending`, `offset`, `size`), and async flags (`aborted`, `checked`, `headers_sent`).
- Declares `obex_session_start(...)` internal constructor.

## Dependencies
- GLib, GObex, service/transport/mimetype abstractions.

## Integration role
Backbone state object passed between command handlers, service drivers, D-Bus manager glue, and transport callbacks.

## Risks
- Large mutable struct with many ownership edges raises regression risk during refactors.

## Study notes
- Distinguishes protocol command state (`cmd`, `action_id`) from storage object state (`object`, `driver`).
