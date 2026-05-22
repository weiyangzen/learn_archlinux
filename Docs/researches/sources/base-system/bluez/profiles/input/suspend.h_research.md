# Research: sources/base-system/bluez/profiles/input/suspend.h

## Purpose
Defines suspend/resume callback interface used by HoG plugin.

## Important Symbols
- Typedefs:
  - `suspend_event` (`void (*)(void)`)
  - `resume_event` (`void (*)(void)`)
- API:
  - `suspend_init(suspend_event, resume_event)`
  - `suspend_exit()`

## Dependencies
- Implemented by either no-op stub (`suspend-none.c`) or platform-specific backend files.

## Integration Role
Abstraction boundary between input profile logic (`hog.c`) and system power-management event source.

## Risks
- Contract has no error granularity beyond int return; difficult to diagnose partial backend issues.

## Study Notes
- Review build config to see which implementation is selected in this repository build.
