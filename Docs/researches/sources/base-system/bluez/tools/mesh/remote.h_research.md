# Research: sources/base-system/bluez/tools/mesh/remote.h

## Purpose
Declares remote-node state management API for mesh-cfgclient tooling.

## Important Symbols
- Remote iteration callback: `remote_foreach_t(user_data, dst, model)`.
- Node/key APIs for add/reset/delete, model attach, composition status, key refresh transitions.
- Address-space helpers: `remote_get_next_unicast`, rejected-address management.
- Iterators: `remote_foreach`, `remote_foreach_unicast`, `remote_foreach_model`.

## Dependencies
- Implemented by `remote.c`; called from config client and DB loaders.

## Integration Role
Stable interface enabling provisioning/configuration logic to share a single in-memory view of remote topology and key assignment.

## Risks
- API is stateful/singleton by design; not safe for multiple independent mesh contexts in one process.

## Study Notes
- Function list closely mirrors mesh DB node mutation surface, showing tight coupling between runtime cache and storage.
