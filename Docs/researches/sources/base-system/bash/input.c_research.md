# Research: sources/base-system/bash/input.c

## Purpose
Implements robust input ingestion primitives: EINTR-safe character reads and a custom buffered-stream layer keyed by file descriptor, synchronized with parser input state and redirection operations.

## Important symbols/config
- Restarting stdio bridge: `getc_with_restart`, `ungetc_with_restart` with internal `localbuf`.
- Buffered stream registry: static `buffers[]`, `nbuffers`, `BUFFERED_STREAM` lifecycle (`fd_to_buffered_stream`, `open_buffered_stream`, `free/close_*`).
- Input-fd coordination: `set_bash_input_fd`, `fd_is_bash_input`, `save_bash_input`, `check_bash_input`, `duplicate_buffered_stream`.
- Read path: `b_fill_buffer`, `bufstream_getc`, `buffered_getchar`, `buffered_ungetchar`, `sync_buffered_stream`.
- Parser integration entry: `with_input_from_buffered_stream` calling `init_yy_io`.
- Flags handling: `B_UNBUFF`, `B_TEXT`, `B_SHAREDBUF`, `B_EOF`, `B_ERROR`.

## Dependencies
- OS/file APIs (`read`, `lseek`, `fcntl`, `fstat`, `open`, `close`) and shell helpers (`zread`, traps, signal checks, `sh_unset_nodelay_mode`).
- Shared parser/runtime state via `bash_input` and `default_buffered_input`.

## Integration role
Critical glue between parser tokenization and fd-redirection semantics, ensuring script input remains coherent when descriptors are duplicated or redirected.

## Risks
- Shared-buffer (`B_SHAREDBUF`) lifetimes are subtle; misuse can double-free or leak.
- Global/static buffers and maps are non-thread-safe.
- Sync relies on `lseek`; non-seekable streams degrade to single-byte buffering.

## Study notes
`check_bash_input` is the guard to preserve script-read state before dup/redirect operations close or overwrite active input fds.
