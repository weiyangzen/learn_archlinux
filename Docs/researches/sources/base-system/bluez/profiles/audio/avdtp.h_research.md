# Research: sources/base-system/bluez/profiles/audio/avdtp.h

## Purpose
`avdtp.h` is the public interface for BlueZ's AVDTP subsystem. It defines protocol constants, stream/session state types, callback contracts, and the exported API used by A2DP sink/source/control code.

## Important Symbols and Configuration
- Error/category constants:
  - Service categories (`AVDTP_MEDIA_CODEC`, `AVDTP_DELAY_REPORTING`, etc.)
  - Error codes (`AVDTP_BAD_ACP_SEID`, `AVDTP_UNSUPPORTED_CONFIGURATION`, `AVDTP_BAD_STATE`)
  - `AVDTP_ERRNO` bridging POSIX errors into `struct avdtp_error`
- State and wire-capability structs:
  - `avdtp_session_state_t`, `avdtp_state_t`
  - `struct avdtp_service_capability`
  - `struct avdtp_media_codec_capability` (byte-order-specific bitfields)
- Callback interfaces:
  - `struct avdtp_sep_ind` for incoming command policy/acceptance
  - `struct avdtp_sep_cfm` for completion callbacks of sent commands
  - Stream/session observer callbacks (`avdtp_stream_state_cb`, `avdtp_session_state_cb`)
- Exported operations:
  - SEP/session creation and registration APIs
  - Stream control APIs (`avdtp_open/start/suspend/close/abort/delay_report`)
  - Query APIs for transport, codec, delay reporting, state, and error decoding

## Dependencies
- Requires GLib types (`gboolean`, `GSList`) and BlueZ device/adapter types.
- Strongly coupled with `avdtp.c` implementation and A2DP endpoint implementations that fill callback tables.

## Integration Role
- Provides the stable contract between protocol core and profile-specific behavior.
- Encapsulates codec/capability interchange and stream state observation for higher audio layers.

## Risks and Edge Cases
- Bitfield layouts are endian-dependent; portability relies on strict compiler/layout behavior.
- Many APIs expose raw pointers/lists owned by internals; misuse can lead to lifetime bugs.
- Callback-rich contract requires strict sequencing discipline by callers (especially around `IDLE` teardown).

## Study Notes
- Treat `avdtp_sep_ind` as "policy hooks" and `avdtp_sep_cfm` as "transport result hooks".
- When using error helpers, branch on `avdtp_error_category()` before reading specific error payload.
