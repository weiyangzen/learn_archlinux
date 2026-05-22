# Research: sources/base-system/bluez/monitor/a2dp.h

## Purpose
Header declaring monitor-facing A2DP codec decode entry points for capability and configuration payload interpretation.

## Important Symbols and Structures
- `bool a2dp_codec_cap(uint8_t codec, uint8_t losc, struct l2cap_frame *frame);`
- `bool a2dp_codec_cfg(uint8_t codec, uint8_t losc, struct l2cap_frame *frame);`

## Dependencies
- Relies on `uint8_t` and `struct l2cap_frame` definitions from including units (indirectly via monitor headers).

## Integration Role
- Minimal ABI surface between AVDTP/monitor packet decoding logic and `a2dp.c` implementation.
- Keeps codec parser independent from caller internals except `l2cap_frame` cursor semantics.

## Risks and Edge Cases
- No include guards in this small header (consistent with project style in this folder) means callers depend on controlled include order/build discipline.
- Function contracts (what `true/false` mean) are implicit in implementation behavior rather than explicitly documented here.

## Study Notes
- Very small, stable interface; unlikely churn point unless codec parser signature changes.
