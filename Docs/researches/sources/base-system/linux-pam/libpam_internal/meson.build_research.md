# Research: sources/base-system/linux-pam/libpam_internal/meson.build

Source group: `group-003705-6b898b1d22a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpam_internal/meson.build`
- Purpose: Defines the `libpam_internal` static library build target and its exported dependency object for internal PAM helpers.
- Important symbols/configuration: `libpam_internal_src` includes `pam_debug.c`, `pam_econf.c`, `pam_line.c`; `libpam_internal_inc = include_directories('include')`; `libpam_internal = static_library(...)`; `libpam_internal_dep = declare_dependency(...)`.
- Dependencies: Uses `libpam_inc` include path (defined elsewhere) and links against `libeconf`.
- Integration role: Central wiring point so other Meson targets can depend on this internal utility library via `libpam_internal_dep`.
- Risks: `libeconf` is always declared as a dependency here; if the wider build toggles econf support conditionally, build configuration must stay aligned to avoid link/config mismatches.
- Study notes: Check where `libpam_internal_dep` is consumed and how `USE_ECONF`/`HAVE_ECONF_READCONFIG` are set to confirm compile-time feature gating consistency.

### `sources/base-system/linux-pam/libpam_internal/pam_debug.c`
- Purpose: Provides PAM debug-related macro/function material only when `PAM_DEBUG` is enabled.
- Important symbols/configuration: Controlled by `#ifdef PAM_DEBUG`; re-includes `security/_pam_macros.h` after redefining guard-related macros (`PAM_DEBUG_C` etc.) to expose debug implementations/macros.
- Dependencies: `config.h`, internal header `security/_pam_macros.h`.
- Integration role: Compile-time switch for internal debug plumbing; non-debug builds intentionally emit no functional code here.
- Risks: In non-`PAM_DEBUG` builds, file is effectively empty except dummy extern declaration; behavior depends heavily on header macro side effects, which can be brittle if header internals change.
- Study notes: Review `_pam_macros.h` for what `PAM_DEBUG_C` activates and whether duplicate-include/undef strategy is still required.

### `sources/base-system/linux-pam/libpam_internal/pam_econf.c`
- Purpose: Wraps libeconf configuration loading for PAM with optional callback support.
- Important symbols/configuration: `pam_econf_readconfig(...)`; gated by `#ifdef USE_ECONF`; alternate path on `#ifdef HAVE_ECONF_READCONFIG`.
- Dependencies: `config.h`, `stdio.h`, `security/_pam_macros.h` (for `D(...)` logging), `pam_inline.h` (`pam_asprintf`), `pam_econf.h`, and libeconf API/types (`econf_err`, `econf_file`, `econf_*`).
- Integration role: Compatibility shim across libeconf API variants:
  - Newer path: builds `PARSING_DIRS=...` and uses `econf_newKeyFile_with_options` + `econf_readConfigWithCallback`.
  - Older path: falls back to `econf_readDirsWithCallback`.
- Risks: Directory precedence semantics differ subtly between code paths; memory allocation failure handling is present but caller must still handle returned `ECONF_NOMEM`; compile-time gating means symbol may vanish entirely when `USE_ECONF` is off.
- Study notes: Verify expected search-order behavior (`usr_conf_dir` vs `etc_conf_dir`) and whether callback execution order is stable across both libeconf branches.

### `sources/base-system/linux-pam/libpam_internal/pam_line.c`
- Purpose: Implements robust PAM config line assembly/parsing, including whitespace/comment trimming and backslash-newline continuation.
- Important symbols/configuration: Core public routine `_pam_line_assemble(FILE *f, struct pam_line_buffer *buffer, char repl)`; helper lifecycle functions `_pam_line_buffer_init`, `_pam_line_buffer_clear`; static parsing helpers `_pam_str_trim`, `_pam_str_unescnl`, `_pam_str_prepare`.
- Dependencies: `config.h`, `security/_pam_macros.h` (`D`, `pam_overwrite_n`, `_pam_drop`), `pam_line.h`; libc functions (`getline`, `realloc`, `memcpy`, `strspn`, `strcspn`, `strchr`).
- Integration role: Low-level parser utility used by higher-level PAM config readers to receive one logical config line at a time, not raw physical file lines.
- Risks: Parsing is in-place and mutating (writes NUL terminators), so caller must not expect original line text intact; escaped-newline detection strips trailing spaces/tabs/newline before checking `\`, which may surprise if syntax rules change; return codes (`-1/0/1`) require strict caller handling.
- Study notes: Pay attention to buffer state transitions (`chunk` ↔ `assembled`) and security-conscious memory wiping (`pam_overwrite_n`) on clear/purge; test edge cases like comment-only lines, EOF mid-continuation, and `repl == '\0'`.

