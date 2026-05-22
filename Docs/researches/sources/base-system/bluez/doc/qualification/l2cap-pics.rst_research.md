# Research: `sources/base-system/bluez/doc/qualification/l2cap-pics.rst`

## Purpose
Provides the formal L2CAP ICS/PICS capability matrix (TCRL 2023-1) used to scope qualification for BR/EDR and LE data-channel behavior.

## Important symbols/config
- Transport mode selected: `TSPC_L2CAP_0_3` (`BR/EDR/LE`), while pure `0_1` and `0_2` are not individually selected.
- Roles selected: data initiator/acceptor (`1_1`, `1_2`), LE central/peripheral (`1_3`, `1_4`), LE data channel acceptor (`1_6`), but not LE data channel initiator (`1_5`).
- General operations selected include:
  - BR/EDR signaling/configuration/channel (`2_1..2_3`)
  - ERTM (`2_12`) and Streaming (`2_13`)
  - LE signaling and LE credit flow control (`2_40`, `2_46`, `2_47`)
- Not selected: AMP family (`2_29`, `2_31..2_34`), enhanced credit-based flow control (`2_48*`), many QoS extensions.
- Configurable parameters selected include timers (`3_1`, `3_2`), MTU variants (`3_3`, `3_4`, `3_12`), and multi-simultaneous LE channels (`3_16`).
- Security aspect tables show encryption support selected for LE (`4_3`); BR/EDR auth/authorization entries are not selected in this file.

## Dependencies
- Strongly tied to SUM/GAP ICS cross-conditions (`C.x` rules).
- Depends on both controller capabilities and kernel/BlueZ channel-mode implementation.

## Integration role
Core qualification declaration for L2CAP behavior; this file determines the expected PTS workload and conditional mandatory paths.

## Risks
- High conditional complexity (`C.1`..`C.27`) can drift from actual implementation if not maintained with code changes.
- Mixed BR/EDR+LE declaration increases regression risk for mode negotiation/fallback.

## Study notes
- Useful to map expected supported channel modes before debugging PTS failures.
- Explicitly indicates a conservative stance on AMP/extended features despite broad baseline support.
