# Research: sources/base-system/bluez/mesh/mesh-main.conf

## Purpose
Default configuration template for `meshd` global mesh behavior (`[General]` section).

## Important Settings
- `Beacon` (default true): default secure beacon behavior for local nodes.
- `Relay` (default true): whether relay feature can be configured per node.
- `Friendship` (default true): whether friendship feature can be configured per node.
- `CRPL` (default 100, range 1-65535): replay protection list depth per node.
- `FriendQueueSize` (default 32, range 0-32 in comments): friend queue capacity.
- `ProvTimeout` (default 60s, zero disables timeout).

## Dependencies
- Parsed by `parse_settings()` in `mesh.c` using `l_settings`.

## Integration Role
- Provides runtime defaults used when creating/importing nodes and handling provisioning timing.

## Risks / Observations
- Comments document constraints; enforcement in code is not perfectly aligned (`FriendQueueSize` check in `mesh.c` allows `<127`).
- File is mostly commented defaults; deployments must explicitly uncomment to override.

## Study Notes
- Effective settings become part of node behavior before IO attach and DBus operations begin.
