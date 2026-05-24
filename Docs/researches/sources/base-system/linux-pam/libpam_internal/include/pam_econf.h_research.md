# Research: sources/base-system/linux-pam/libpam_internal/include/pam_econf.h

Source group: `group-003706-e74ca9d5c9cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/libpam_internal/include/pam_econf.h`

### Purpose
Declares an internal helper API for reading PAM-related configuration via `libeconf` (only when compiled with `USE_ECONF`).

### Important symbols / configuration
- `#ifdef USE_ECONF`: entire API is feature-gated at compile time.
- `pam_econf_readconfig(...) -> econf_err`:
  - Outputs parsed config into `econf_file **key_file`.
  - Accepts user/system config dirs (`usr_conf_dir`, `etc_conf_dir`), base name/suffix (`config_name`, `config_suffix`), parsing tokens (`delim`, `comment`).
  - Supports a filename callback filter:
    - `bool (*callback)(const char *filename, const void *data)`
    - Context via `callback_data`.

### Dependencies
- External: `<libeconf.h>` for `econf_err`, `econf_file`.
- Internal coupling: consumers must also be built with compatible `USE_ECONF` settings.

### Integration role
Acts as the abstraction point between PAM internal code and layered config-file loading/merging semantics from `libeconf`, with optional per-file acceptance logic via callback.

### Risks / caveats
- Build-time feature split: callers must handle absence of declaration when `USE_ECONF` is off.
- Ownership/lifetime of `econf_file` is not described here; misuse risk if callers assume wrong free semantics.
- Callback contract is implicit in header; behavior depends on implementation details not shown.

### Study notes
- Confirm in implementation:
  - Merge precedence between `usr_conf_dir` and `etc_conf_dir`.
  - Exact callback invocation timing and meaning of `true`/`false`.
  - Required cleanup function for `*key_file`.

---

## `sources/base-system/linux-pam/libpam_internal/include/pam_line.h`

### Purpose
Defines line-assembly utilities for parsing configuration input, including buffering for fragmented or continued lines.

### Important symbols / configuration
- `struct pam_line_buffer`:
  - `assembled`: final accumulated line.
  - `chunk` / `chunk_size`: read chunk storage.
  - `len`, `size`: current used length and allocation size.
- APIs:
  - `_pam_line_buffer_init(struct pam_line_buffer *buffer)`
  - `_pam_line_buffer_clear(struct pam_line_buffer *buffer)`
  - `_pam_line_assemble(FILE *f, struct pam_line_buffer *buffer, char repl)`

### Dependencies
- Internal include: `"pam_inline.h"`.
- C stdlib/stdio/string for memory and file handling primitives.

### Integration role
Provides reusable low-level line parsing/assembly support likely shared by PAM config parsers, centralizing buffer lifecycle and multiline handling behavior.

### Risks / caveats
- Manual memory lifecycle: caller must pair init/clear correctly.
- `_pam_line_assemble` uses in-place replacement char (`repl`), which can alter parsed content if used incorrectly.
- `FILE *`-based API inherits stream-state and I/O error handling complexity.

### Study notes
- Verify implementation behavior for:
  - Continuation-line rules and EOF edge cases.
  - Return-code semantics from `_pam_line_assemble`.
  - Whether `assembled` is always NUL-terminated and who owns/frees it.

