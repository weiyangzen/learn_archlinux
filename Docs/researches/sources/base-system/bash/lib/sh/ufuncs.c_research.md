# File Research: sources/base-system/bash/lib/sh/ufuncs.c

## Purpose
Implements fractional sleep/alarm utilities (`falarm`, `fsleep`) with multiple platform fallbacks.

## Important Symbols/Config
- Alarm: `falarm` using `setitimer` or coarse `alarm` fallback
- Sleep: `fsleep` dispatches to `nsleep` (`nanosleep`) / `ssleep` (`select`/`pselect`) / `ancientsleep`

## Dependencies
- Time/signal APIs: `setitimer`, `nanosleep`, `select/pselect`, `sleep`, `alarm`
- Shell macros/utilities: `QUIT`, trap/signal headers in select path

## Integration Role
Provides unified time-delay primitives used by shell builtins and timing infrastructure.

## Risks
- Fallback precision varies significantly by platform capabilities.
- EINTR semantics differ per backend and need caller awareness.

## Study Notes
Trace `fsleep` compile-time path on target platform before interpreting timing behavior.
