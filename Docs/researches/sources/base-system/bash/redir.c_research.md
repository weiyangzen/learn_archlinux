# Research: sources/base-system/bash/redir.c

## Purpose
Implements runtime redirection execution: open/dup/move/close descriptors, here-doc/here-string materialization, noclobber policy, and undo stacks for temporary redirections.

## Important symbols/config
- Global tunables/state: `expanding_redir`, `varassign_redir_autoclose`, `heredoc_errno`.
- Undo integration globals (extern): `redirection_undo_list`, `exec_redirection_undo_list`.
- Core APIs:
  - `do_redirections()`, `redirection_error()`, `redirection_expand()`, `stdin_redirects()`
- Critical internals:
  - `do_redirection_internal()` switch over `r_instruction`
  - here-doc path: `heredoc_expand`, `heredoc_write`, `here_document_to_fd`
  - fd rollback builders: `add_undo_redirect`, `add_undo_close_redirect`, `add_undo_fd_redirect`
  - special filename handlers: `/dev/fd/*`, `/dev/std*`, `/dev/tcp/*/*`, `/dev/udp/*/*`

## Dependencies
- Internal: `shell.h`, `execute_cmd.h`, `redir.h`, `trap.h`, `input.h`, `flags.h`, `builtins/pipesize.h`.
- OS APIs: `open`, `dup2`, `fcntl`, `pipe`, `stat`, `sig`-interruption behavior.

## Integration role
- Core execution engine dependency for simple/compound commands and builtins that apply redirections.
- Works with exec/builtin semantics by preserving and restoring descriptor state.

## Risks
- High complexity around descriptor ownership and close-on-exec propagation.
- Here-doc implementation mixes pipe vs tempfile strategies by compatibility/version and document size.
- Var-assignment redirections (`{var}>file`) introduce extra lifetime and autoclose edge cases.

## Study notes
- Translation phase rewrites `>&WORD` / `<&WORD` forms into canonical redirect instructions.
- `RX_UNDOABLE` and `RX_CLEXEC` flags materially alter behavior and are essential for caller correctness.
