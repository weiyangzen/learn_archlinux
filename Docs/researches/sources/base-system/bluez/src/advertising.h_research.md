# Research: sources/base-system/bluez/src/advertising.h

## Purpose
Minimal public API for LE advertising manager lifecycle and refresh operations.

## Important symbols/config
- Opaque manager type: `struct btd_adv_manager`.
- APIs: `btd_adv_manager_new`, `btd_adv_manager_destroy`, `btd_adv_manager_refresh`.

## Dependencies
- Forward references `btd_adapter` and shared `mgmt` transport.

## Integration role
- Called by adapter initialization/teardown and configuration refresh code to manage LE advertising subsystem per adapter.

## Risks
- Small header, but hides substantial asynchronous behavior in implementation; callers must avoid assumptions about immediate effect.

## Study notes
- Map where `btd_adv_manager_refresh` is triggered (power mode, discoverability, config changes).
