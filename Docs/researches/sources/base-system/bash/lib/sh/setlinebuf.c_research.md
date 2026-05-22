# Research: sources/base-system/bash/lib/sh/setlinebuf.c

## Purpose
Portable line-buffering setup for stdio streams.

## Important symbols/config
- `sh_setlinebuf(FILE *stream)`:
  - uses `setvbuf(..., _IOLBF, LBUF_BUFSIZE)` where available.
  - fallback `setlinebuf(stream)`.
- With `USING_BASH_MALLOC`, keeps dedicated static buffers for stdout/stderr (`2016` bytes).

## Dependencies
- stdio buffering APIs, optional shell allocator.

## Integration role
Ensures predictable line-buffer behavior for interactive/output-sensitive shell streams.

## Risks
- Static per-stream buffers are process-global; not thread-aware.

## Study notes
Returns status from `setvbuf`, otherwise `0`.
