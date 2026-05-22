# sources/base-system/bluez/peripheral/log.h

- Purpose: Header exposing kernel-log FD lifecycle helpers.
- Important symbols/config:
  - `log_open(void)`.
  - `log_close(void)`.
- Dependencies:
  - Implementation in `log.c`; no additional types required.
- Integration role:
  - Included in `main.c` to bracket runtime with log-device setup/teardown.
- Risks:
  - API is intentionally narrow and does not expose log-writing primitives.
- Study notes:
  - Functions are idempotent due internal fd guards in implementation.
