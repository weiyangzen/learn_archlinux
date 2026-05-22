# Research: sources/base-system/bash/input.h

## Purpose
Declares parser-input stream abstractions, buffered stream structures/flags, and APIs for low-level input state management.

## Important symbols/config
- Stream typing: `enum stream_type` (`st_stdin`, `st_stream`, `st_string`, `st_bstream`).
- Buffered stream flags: `B_EOF`, `B_ERROR`, `B_UNBUFF`, `B_WASBASHINPUT`, `B_TEXT`, `B_SHAREDBUF`.
- Core structs: `BUFFERED_STREAM`, `INPUT_STREAM` union, `BASH_INPUT` runtime descriptor.
- Key globals: `default_buffered_input`, `bash_input_fd_changed`, `bash_input`.
- APIs split across parser and input layer (`init_yy_io`, `with_input_*`, `save/check_bash_input`, `buffered_getchar`, etc.).

## Dependencies
- Uses `stdc.h` and C stdio types; consumed by parser (`parse.y`) and execution/redirection code.

## Integration role
Serves as the interface contract for all shell input-source switching and buffered fd management.

## Risks
- Mixed ownership between parser and input subsystems requires strict call ordering.
- Flag-heavy state machine can become inconsistent if callers bypass helper functions.

## Study notes
The header cleanly separates conceptual stream source (`BASH_INPUT.type`) from physical fd buffering (`BUFFERED_STREAM`), which is important when tracing redirection bugs.
