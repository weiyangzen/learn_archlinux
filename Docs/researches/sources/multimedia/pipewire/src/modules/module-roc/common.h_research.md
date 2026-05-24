# Research: sources/multimedia/pipewire/src/modules/module-roc/common.h

Source group: `group-025642-3a3796b1d642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-roc/common.c`

**Purpose**
- Bridges Roc logging into PipeWire logging for `module-roc`.
- Normalizes log levels between SPA/PipeWire and Roc, then installs a Roc log callback.

**Important symbols / configuration**
- `PW_LOG_TOPIC(roc_log_topic, "mod.roc.lib")`: dedicated topic namespace for Roc-side logs.
- `pw_roc_log_level_pw_2_roc(...)`: maps PipeWire log level to Roc.
- `pw_roc_log_level_roc_2_pw(...)`: maps Roc log level back to PipeWire level.
- `pw_roc_log_handler(...)`: Roc callback; forwards messages via `pw_log_logt(...)` when topic/level enabled.
- `pw_roc_log_init()`: installs handler with `roc_log_set_handler(...)` and sets Roc log level from either topic custom level or global `pw_log_level`.

**Dependencies**
- PipeWire logging API: `pipewire/log.h` (`pw_log_topic_enabled`, `pw_log_logt`, topic/global levels).
- Roc logging API: `roc/log.h` (`roc_log_set_handler`, `roc_log_set_level`, `roc_log_message`).

**Integration role**
- Central adapter so all Roc library diagnostics appear in PipeWire logs with file/line/module metadata preserved.
- Called once during module setup (via exported `pw_roc_log_init()` declaration in header).

**Risks / edge cases**
- `SPA_LOG_LEVEL_WARN` maps to `ROC_LOG_ERROR` (not warn). This can inflate severity and reduce granularity.
- Unknown levels fall back to `NONE`, potentially dropping unexpected future levels.
- Handler uses `message->...` fields directly; assumes Roc always provides valid pointers.

**Study notes**
- Verify whether Roc has a WARN-equivalent level; if yes, mapping may merit correction.
- Check initialization order in module startup to ensure Roc logs are captured before other Roc operations.

---

### `sources/multimedia/pipewire/src/modules/module-roc/common.h`

**Purpose**
- Shared constants and inline helpers for Roc module configuration parsing, endpoint creation, FEC/protocol mapping, and logging init declaration.

**Important symbols / configuration**
- Defaults:
  - `PW_ROC_DEFAULT_IP "0.0.0.0"`
  - Ports: source `10001`, repair `10002`, control `10003`
  - Session latency `200`, sample rate `44100`
  - Control proto `ROC_PROTO_RTCP`
  - Packet length `5000000` ns (5 ms)
- Stream/channel constants:
  - `PW_ROC_MULTITRACK_ENCODING_ID 100`
  - `PW_ROC_STEREO_POSITIONS "[ FL FR ]"`
- Parsing helpers (string -> Roc enum, `0` on success, `-EINVAL` on unknown):
  - `pw_roc_parse_fec_encoding`
  - `pw_roc_parse_resampler_profile`
  - `pw_roc_parse_resampler_backend`
  - `pw_roc_parse_latency_tuner_backend`
  - `pw_roc_parse_latency_tuner_profile`
- Endpoint helper:
  - `pw_roc_create_endpoint(...)`: allocate + set protocol/host/port, cleanup on failure.
- FEC to protocols:
  - `pw_roc_fec_encoding_to_proto(...)`: chooses audio and repair protocol pair.

**Dependencies**
- Roc config/endpoint APIs: `<roc/config.h>`, `<roc/endpoint.h>`.
- SPA utilities/log types: `<spa/utils/string.h>`, `<spa/support/log.h>`.
- Uses standard error codes (`-EINVAL`, `-ENOMEM`) expected to be available via transitive includes in this build context.

**Integration role**
- Header-only utility surface reused by ROC module components to keep option parsing and protocol setup consistent.
- Encodes module defaults and accepted user-facing option strings (`default`, `disable`, `rs8m`, `ldpc`, etc.).

**Risks / edge cases**
- Parsing is strict and case-sensitive; non-exact user config strings hard-fail with `-EINVAL`.
- `pw_roc_create_endpoint` collapses diverse setter failures into `-EINVAL`, losing precise cause.
- For disabled/unknown FEC path in `pw_roc_fec_encoding_to_proto`, `repair` becomes `0`; callers must treat as “no repair protocol”.
- Inline helpers in header can duplicate logic across translation units; behavior changes require full rebuild consistency.

**Study notes**
- Track where parsed errors are surfaced to users; strict parsing is only usable if diagnostics are clear.
- Confirm all callers handle `repair == 0` correctly and skip repair endpoint creation in that case.

