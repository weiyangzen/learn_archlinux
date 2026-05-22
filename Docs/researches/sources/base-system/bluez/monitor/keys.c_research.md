# Research: `sources/base-system/bluez/monitor/keys.c`

## Purpose
Maintains an in-memory list of identity resolving keys (IRKs) and identity addresses so monitor decoders can resolve LE private addresses to identities.

## Important symbols/config
- `struct irk_data { key[16], addr[6], addr_type }`.
- Global state:
  - `static struct bt_crypto *crypto;`
  - `static struct queue *irk_list;`
- Lifecycle:
  - `keys_setup()`: initializes crypto + queue.
  - `keys_cleanup()`: releases both.
- Update APIs:
  - `keys_update_identity_key(...)`
  - `keys_update_identity_addr(...)`
  - `keys_add_identity(...)`
- Resolution API:
  - `keys_resolve_identity(...)` via `bt_crypto_ah(...)` hash check.

## Dependencies
- Shared helpers: `src/shared/util.h`, `queue.h`, `crypto.h`.
- Heap allocation helpers (`new0`, `free`) and queue primitives.

## Integration role
Used by SMP decoding in `l2cap.c` (`smp_ident_info`, `smp_ident_addr_info`) to store received identity material, enabling later address resolution in monitor output paths.

## Risks
- Global mutable state, no locking; assumes single-threaded monitor execution.
- `keys_setup()` failure paths are not surfaced (no return value), so low-memory/crypto-init failures are silent.
- List growth is unbounded for long-running captures with many distinct IRKs.

## Study notes
- Matching logic is key-centric first (`keys_add_identity`) and hash-centric for resolving RPAs.
- Empty placeholder constants (`empty_key`, `empty_addr`) are used to pair split key/address updates.

