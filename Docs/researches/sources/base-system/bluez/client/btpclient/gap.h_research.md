# Research: sources/base-system/bluez/client/btpclient/gap.h

## Purpose
Public GAP service interface and D-Bus proxy callback hooks used by the btpclient core.

## Important symbols/config
- Lifecycle:
  - `gap_register_service(...)`, `gap_unregister_service(void)`, `gap_is_service_registered(void)`.
- Event bridging hooks:
  - `gap_proxy_added(...)`
  - `gap_property_changed(...)`

## Dependencies
- Depends on ELL D-Bus types and BTP type visibility from includers.
- Included by `core.c` and `btpclient.c`.

## Integration role
GAP module exposes both registration API and passive hooks so global proxy handlers in `btpclient.c` can forward Device1/property updates when GAP service is active.

## Risks
- Hook API exposes raw proxy/message objects; callers must ensure invocation order and service state checks.

## Study notes
`gap.h` defines the key decoupling between global D-Bus object-manager callbacks and GAP-specific event translation logic.
