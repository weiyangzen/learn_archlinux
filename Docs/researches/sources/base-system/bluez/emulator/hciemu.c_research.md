# Research: sources/base-system/bluez/emulator/hciemu.c

## Purpose
Builds a full emulator instance by combining one VHCI controller and one or more client host/device pairs; manages event loops, debug forwarding, and hook plumbing.

## Important Symbols / Config
- Core structs: `struct hciemu`, `struct hciemu_client`.
- Construction: `hciemu_new_*` variants map `enum hciemu_type` to `btdev_type`.
- Bridging: socketpair + GLib `GIOChannel` watches in `create_source_btdev` and `create_source_bthost`.
- Command hooks: `post_command_hooks` queue and `hciemu_add_hook`/`hciemu_del_hook` mapping to btdev hooks.
- Flow control utility: `hciemu_flush_client_events` pauses VHCI reads until client queues drain.

## Dependencies
- GLib (`GIOChannel`, sources), BlueZ shared queue/util, emulator modules `vhci`, `btdev`, `bthost`.

## Integration Role
- Main programmatic API for test suites needing connected emulated peers.
- Exposes central/client addresses, features, scan state, and direct host/device access.

## Risks
- Async interaction between GLib sources and socket buffers can race under high traffic.
- Buffer growth fallback in `writev_callback` handles `EAGAIN` but may hide throughput pathologies.
- Refcounted object with multiple source IDs; teardown sequencing is sensitive.

## Study Notes
- Start with `hciemu_new_num_debug` then `hciemu_client_new` to understand topology.
- `hciemu_flush_client_events` is key for deterministic test ordering.
