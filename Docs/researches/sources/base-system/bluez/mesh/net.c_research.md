# Research: sources/base-system/bluez/mesh/net.c

## Purpose
Implements mesh network layer core: subnet/key management, IV update/key refresh procedures, replay/message cache, segmentation/reassembly, friend queueing, heartbeat pub/sub, RX parse/decrypt/dispatch, and relaying.

## Important Symbols
- `struct mesh_net`: central per-node network state (subnets, friends, sar queues, caches, IV/seq/relay settings).
- `mesh_net_new/free/cleanup()`: lifecycle and queue initialization.
- Key APIs: `mesh_net_add_key`, `mesh_net_update_key`, `mesh_net_del_key`, `mesh_net_set_key`, phase transitions.
- IV update state machine: `mesh_net_iv_index_update()`, `iv_upd_to()`, `update_iv_ivu_state()`.
- RX pipeline: `net_msg_recv()` -> `net_rx()` -> `packet_received()` -> ctl/seg/msg handlers.
- SAR logic: `seg_rxed`, `ack_received`, `send_seg`, in/out timeouts and retransmissions.
- Friend support: `mesh_friend_new`, friend queueing (`friend_packet_queue`, `enqueue_friend_pkt`), friend control opcode handling.
- Relay and caches: `msg_in_cache`, `fast_cache`, `send_relay_pkt`.
- Heartbeat APIs: `mesh_net_set_heartbeat_sub/pub` plus timer callbacks.

## Dependencies
- Crypto parse/build/encrypt/decrypt helpers.
- Net key module (`net-keys.c`), model layer (`mesh_model_rx`), appkey/friend/rpl/node/config modules.
- Mesh IO callbacks for beacon and data AD types.

## Integration Role
- Core runtime data path between radio transport and access/model logic.
- Enforces protocol security/state rules (replay, IV index behavior, key refresh transitions).

## Risks / Observations
- Very stateful and timing-heavy; bugs in SAR timers, ACK handling, or IV update transitions can cause hard-to-debug delivery failures.
- Mixed local-delivery and OTA-send paths require careful sequence-number handling to avoid duplicates/replays.
- Some policy checks are subtle (e.g., TTL==1 drop filters, friend queue ACK replacement, relay advice ranking).
- Global `nets` and `fast_cache` make behavior cross-network-instance aware; ordering effects are possible.

## Study Notes
- Outbound segmented unicast messages are serialized per destination (`sar_out` + `sar_queue`) to keep reliable SAR tractable.
- RX decryption attempts previous/current IV based on IVI bit, then maps key ID to subnet or friend credentials.
- Key refresh handling affects both subnet transmit keys and friend-derived keys in coordinated phases.
