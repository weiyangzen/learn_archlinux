# Research: sources/base-system/bash/tests/misc/redir-t2.sh

## Purpose
Tests file descriptor save/restore around stdin reassignment to `/dev/tty`.

## Important symbols and config
- `exec 4<&0`: saves original stdin on fd 4.
- `exec 0</dev/tty`: switches stdin to terminal.
- Sequential `read line1`, `read line2`, `read line3` verifies source transitions.
- `exec 0<&4`: restores original stdin.

## Dependencies
- Controlling terminal availability at `/dev/tty`.
- Upstream caller that provides initial stdin data.

## Integration role
Utility test payload for redirection scenarios; commonly invoked by a wrapper that redirects stdin from a file.

## Risks
- Fails/hangs in contexts without a tty.
- Relies on human input for `line2`, so automation requires pty control.

## Study notes
Demonstrates canonical fd choreography for temporary stdin override in shell scripts.
