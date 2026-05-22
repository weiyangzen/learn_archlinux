# Research: sources/base-system/bash/lib/sh/gettimeofday.c

## Purpose
Gnulib-derived fallback `gettimeofday` implementation for missing/broken systems.

## Important symbols/config
- Built only when `!HAVE_GETTIMEOFDAY`.
- Windows native path:
  - prefers `GetSystemTimePreciseAsFileTime` (dynamically resolved pre-Win8).
  - converts FILETIME (1601 epoch) to Unix epoch microseconds.
- Non-Windows fallback:
  - fills `tv_sec` with `time()` and sets `tv_usec = 0`.

## Dependencies
- `windows.h` on native Windows.
- `posixtime.h`, `time()` elsewhere.

## Integration role
Provides minimal time-of-day API for modules expecting POSIX-like timeval source.

## Risks
- Non-Windows non-native fallback has only second precision.
- Ignores timezone argument (`tz`) by design.

## Study notes
License header indicates LGPL/gnulib origin, unlike many GPL-only Bash-local files.
