# Research: sources/base-system/bash/lib/sh/random.c

## Purpose
Random number support for Bash `$RANDOM`-style behavior and stronger seed sources.

## Important symbols/config
- PRNG core: `intrand32` (Park-Miller minimal standard).
- Public-ish helpers:
  - `brand()` -> 0..32767 (`BASH_RAND_MAX`) legacy-compatible behavior.
  - `sbrand(seed)`, `seedrand()`.
  - `seedrand32()`, `get_urandom32()`, `urandom_close()`.
- Entropy strategy in `get_urandom32`:
  1. `getrandom`/`getentropy` or `/dev/urandom` emulation
  2. `arc4random` if available
  3. PRNG fallback with anti-repeat loop.

## Dependencies
- `gettimeofday`, process/user ids, optional kernel randomness APIs.

## Integration role
Supplies shell-level random values with compatibility constraints and multi-platform entropy fallback chain.

## Risks
- PRNG fallback is not cryptographically secure.
- Static state, no locking; not thread-safe.
- `/dev/urandom` failure state cached (`urand_unavail`).

## Study notes
Compatibility behavior depends on `shell_compatibility_level` (post-5.0 mixing path).
