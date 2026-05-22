# Research: sources/base-system/bash/redir.h

## Purpose
Declares redirection runtime entry points and shared redirection flags used by execution code.

## Important symbols/config
- `do_redirections` control flags:
  - `RX_ACTIVE` (execute vs side-effect walk)
  - `RX_UNDOABLE` (record rollback list)
  - `RX_CLEXEC` (mark opened high fds close-on-exec)
- `REDIRECT.rflags` high-bit flags:
  - `RX_INTERNAL`, `RX_USER`, `RX_SAVCLEXEC`, `RX_SAVEFD`, `RX_EXPANDED`
- API declarations: `redirection_error`, `do_redirections`, `redirection_expand`, `stdin_redirects`, `open_redir_file`.

## Dependencies
- Includes `stdc.h`; depends on `REDIRECT`/`WORD_DESC` types from broader shell headers.

## Integration role
- Shared contract between parser/command execution and redirection implementation.

## Risks
- Flag collisions are possible if low-bit reservations in `command.h` and this header diverge.

## Study notes
- Header intentionally small but semantically dense; these bits drive critical fd lifecycle behavior.
