# Research: `sources/base-system/bluez/profiles/audio/vcp.h`

## Purpose
Declares the VCP volume bridge functions used by audio transport code, and provides compile-time fallback inline stubs when VCP support is disabled.

## Important symbols and configuration
- Under `#ifdef HAVE_VCP`:
  - `bt_audio_vcp_get_volume(struct btd_device *device)`.
  - `bt_audio_vcp_set_volume(struct btd_device *device, uint8_t volume)`.
- Without `HAVE_VCP`:
  - Inline stubs return `-ENODEV`, allowing callers to compile without conditional call-site guards.

## Dependencies
- Requires `struct btd_device` visibility from surrounding include graph.
- Coupled implementation resides in `vcp.c` when enabled.

## Integration role
- Serves as a narrow abstraction boundary so `transport.c` can always call VCP volume helpers, while build-time feature flags control runtime availability.

## Risks and edge cases
- Callers must treat `-ENODEV` as expected in non-VCP builds or when no VCP session exists.
- Header expects `errno` constants to be available through include order; unusual include arrangements could require explicit `errno.h` earlier.

## Study notes
- This file is small but important for feature-flag behavior: it ensures LE volume code paths degrade gracefully instead of requiring scattered `#ifdef HAVE_VCP` in transport logic.
