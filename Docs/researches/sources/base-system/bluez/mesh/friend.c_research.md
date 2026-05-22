# Research: sources/base-system/bluez/mesh/friend.c

## Purpose
Implements Low Power Node (LPN) friendship negotiation, maintenance, polling response, clear/retry handling, and subscription list updates.

## Important symbols/config
- Tuning constants: relay window/cache/sublist sizes and response timing bounds.
- Negotiation lifecycle: `friend_request` -> delayed offer (`response_delay`) -> timeout cleanup.
- Friendship lifecycle: `friend_poll`, `friend_poll_timeout`, `friend_clear`, `clear_retry`.
- Forwarding path: `friend_delay_rsp` transmits cached control/segmented packets or Friend Update when empty.
- Group updates: `friend_sub_add` / `friend_sub_del` manage LPN group list and send confirm.

## Dependencies
- `mesh_net_*`, `mesh_friend_*`, `mesh_net_transport_send`, ack/seg send helpers.
- Uses queue/timeouts heavily (`l_queue`, `l_timeout`).

## Integration role
Provides mesh Friend feature reliability for sleeping LPN devices, including cache replay and poll pacing.

## Risks
- Complex timeout/retry transitions can leak stale state if edge branches are modified carelessly.
- Subscription list and retired-LPN handling are sensitive to duplicate/old clear sequences.

## Study notes
Track `negotiations` queue and `retired_lpns` queue separately; both are active in clear flows.
