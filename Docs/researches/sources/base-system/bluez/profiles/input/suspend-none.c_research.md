# Research: sources/base-system/bluez/profiles/input/suspend-none.c

## Purpose
No-op fallback implementation of suspend integration hooks for builds/environments without a suspend backend plugin.

## Important Symbols
- `suspend_init(suspend_event suspend, resume_event resume)` returns success (`0`) without registering callbacks.
- `suspend_exit()` no-op.

## Dependencies
- `suspend.h` interface and BlueZ logging macro `DBG`.

## Integration Role
Allows `hog.c` to compile and run even when actual system suspend signaling support is absent.

## Risks
- Runtime will appear to support init path, but devices will not receive suspend/resume HID control-point updates.

## Study Notes
- Check build/system packaging to determine whether a real suspend backend replaces this stub.
