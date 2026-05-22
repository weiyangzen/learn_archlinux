# Research: sources/base-system/bash/tests/vredir5.sub

## Purpose
Tests descriptor transfer with close-on-dup (`<&$fd0-`, `>&$fd1-`) when source fds were themselves dynamically allocated.

## Important symbols/config
- `swizzle` allocates `fd0` from stdin and `fd1` from stdout.
- Moves to `stdin`/`stdout` using `-` suffix to close original allocated fds.
- Reads heredoc through `stdin`, echoes through `stdout`, prints function type.

## Dependencies
- Bash varredir plus fd move/close syntax.

## Integration role
Ensures moved descriptors remain usable while originals close cleanly.

## Risks
- Descriptor-leak risk if close-on-move semantics regress.

## Study notes
- Expected output includes fd numbers and echoed `a` twice.
