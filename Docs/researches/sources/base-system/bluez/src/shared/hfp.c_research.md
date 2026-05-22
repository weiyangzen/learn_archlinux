# Research: sources/base-system/bluez/src/shared/hfp.c

## Purpose
Implements Hands-Free Profile shared logic for both roles:
- Gateway side (`hfp_gw_*`): parse incoming AT commands, dispatch registered handlers, send result/info/error lines.
- Hands-Free side (`hfp_hf_*`): send AT commands, parse AG responses/events, run SLC setup state machine, and maintain call/indicator state.

## Important symbols/config
- Core structs: `hfp_gw`, `hfp_hf`, `hfp_context`, `cmd_handler`, `event_handler`, `cmd_response`, `hf_call`, `indicator`.
- Uses ring buffers for framed CR/LF AT stream IO and queue-based command/event handler registries.
- SLC feature constant `HFP_HF_FEATURES` and multi-step responders (`slc_brsf_resp`, `slc_cind_resp`, `slc_cmer_resp`, `slc_chld_resp`, ...).

## Key behavior
- GW parser categorizes AT command type (read/set/test/command) and dispatches by normalized prefix.
- HF parser differentiates final responses (`OK`, `ERROR`, `+CME ERROR`, etc.) vs unsolicited events by prefix.
- Robust context parsing helpers (`hfp_context_get_*`) support numbers, ranges, quoted/unquoted strings, containers.
- Call model tracks call id/status/line-id/multiparty and updates callbacks on add/remove/status/line/mpty changes.
- Implements call-control helpers (`dial`, `answer`, `hangup`, `swap`, `release_and_accept`) with syntax and capability checks.

## Dependencies
- Shared BlueZ `io`, `ringbuf`, `queue`, `util` modules; standard C string/ctype handling.

## Integration role
Provides reusable AT/HFP session and state-management engine for BlueZ components that implement AG/HF behavior over RFCOMM-like streams.

## Risks / edge cases
- AT framing across ringbuffer wrap boundaries has specialized handling; parser regressions can silently drop/merge lines.
- Command queue assumes well-formed response sequencing; out-of-order modem behavior could desync pending command callbacks.
- Multiple paths depend on feature-bit interpretation (`HFP_AG_FEAT_*`) and indicator index mapping correctness.
- Call-state fallback logic differs when enhanced call status is unsupported.

## Study notes
- Read by role first (`hfp_gw_*` then `hfp_hf_*`).
- For HF, follow SLC creation end-to-end (`AT+BRSF` -> `AT+CIND=?` -> `AT+CIND?` -> `AT+CMER` -> optional `AT+CHLD=?` -> operator/CLIP/CCWA/CMEE/NREC).
- Call handling logic is mostly driven by `+CIEV`, `+CLCC`, `+CCWA`, `+CLIP` event handlers.
