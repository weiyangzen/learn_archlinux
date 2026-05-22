# Research: sources/base-system/bluez/attrib/gattrib.c

## Purpose
Implements `GAttrib` object lifecycle, ATT request dispatch/re-dispatch, callback registration, notification forwarding, and MTU buffer management.

## Important symbols/config
- `struct _GAttrib`: owns `bt_att`, optional cloned `bt_gatt_client`, GLib IO channel, callback queues, reusable MTU buffer, and tracked request IDs.
- `struct attrib_callbacks`: binds result/notify/destroy functions with per-request metadata.
- Key flows:
  - `g_attrib_new`: create wrapper, set ATT MTU, allocate reusable buffer and queues.
  - `g_attrib_send`: send/resend ATT PDUs and attach result callbacks through `bt_att`.
  - `g_attrib_register`: register opcode/handle-based notifications; bridges client notify events via `client_notify_cb`.
  - `g_attrib_cancel_all`: iterates tracked IDs and cancels each.
  - `g_attrib_get_buffer`/`g_attrib_set_mtu`: resizes reusable PDU buffer to current MTU.

## Dependencies
- BlueZ shared layers: `src/shared/att.h`, `gatt-client.h`, `queue.h`, `gatt-helpers.h`.
- GLib and utility alloc helpers (`new0`, `malloc0`, `newa`, etc.).

## Integration role
This is the compatibility bridge from legacy attrib APIs to the modern shared ATT backend; all higher-level GATT operations pass through it.

## Risks
- In `g_attrib_send`, callback node is allocated/queued before send/resend; if underlying send fails, cleanup path is not explicit and may leak callback bookkeeping.
- Request tracking relies on `track_ids` only when callbacks are present; non-callback sends are not part of cancel-all scope.
- Complex callback ownership means misuse of destroy callbacks can cause user-data lifecycle bugs.

## Study notes
Understanding this file is essential for diagnosing callback ordering, cancellation behavior, and notification routing anomalies.
