# Research: sources/base-system/bluez/tools/avtest.c

## Purpose
`avtest` is an AVDTP/AVCTP protocol exerciser that can emulate accept/reject server behavior or send crafted client commands (including invalid/fragmented cases).

## Important Symbols and Config
- Protocol tables: AVDTP command/message IDs, AVCTP header and control constants.
- Main engines: `process_avdtp()`, `do_avdtp_send()`, `process_avctp()`, `do_avctp_send()`.
- CLI modes: `--reject`, `--send`, `--invalid`, `--fragment`, `--avctp`, `--preconf`, `--aac`.

## Dependencies
- BlueZ L2CAP and SDP constants (`AV_REMOTE_SVCLASS_ID` for AVCTP PID).
- Uses direct socket operations and manual packet shaping.

## Integration Role
- Interop and negative-testing utility for AV profile implementations, especially state-machine and error-code behavior.

## Risks
- Recursive preconfiguration path can produce unintuitive sequencing.
- Minimal bounds/semantic checks on crafted payloads.
- Fragment mode forces tiny MTU and may trigger stack-specific behaviors.

## Study Notes
- Includes explicit handling for open/start/close/suspend/abort behaviors and synthetic reject codes.
- Accept path opens a media L2CAP channel when AVDTP open succeeds.
- Dumps raw bytes plus parsed headers, useful for trace correlation.
