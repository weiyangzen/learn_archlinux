# Research: sources/base-system/linux-pam/libpam/include/pam_cc_compat.h

Source group: `group-003703-7f468cb7848d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpam/include/meson.build`
- **Purpose**: Build-script entry for the `include` subtree in `libpam`.
- **Important symbols/config**:
  - `configure_file(output: 'config.h', configuration: cdata)`: generates `config.h` from Meson configuration data.
  - `subdir('security')`: continues build processing into `include/security`.
- **Dependencies**: Meson `cdata` object must already be defined by parent scope.
- **Integration role**: Produces compile-time feature/config macros consumed by headers in this directory (directly or via `<config.h>`).
- **Risks**:
  - If `cdata` misses expected keys, downstream headers may compile with wrong feature assumptions.
- **Study notes**:
  - Inspect the parent Meson file where `cdata` is populated to map feature macros to platform checks.

---

### `sources/base-system/linux-pam/libpam/include/pam_cc_compat.h`
- **Purpose**: Compiler-compatibility layer for attributes, diagnostic pragmas, and type introspection.
- **Important symbols/config**:
  - `PAM_CLANG_PREREQ`, `PAM_GNUC_PREREQ` gating.
  - Attribute wrappers: `PAM_ATTRIBUTE_ALIGNED`, `PAM_ATTRIBUTE_MALLOC`.
  - Warning-control wrappers: `DIAG_PUSH/POP_*` for `cast-qual`, `cast-align`, `format-nonliteral`.
  - `PAM_IS_SAME_TYPE` via `__builtin_types_compatible_p` when supported.
- **Dependencies**:
  - Includes generated `config.h`.
  - Includes `<security/_pam_types.h>` (provides baseline PAM/compiler macros such as `PAM_GNUC_PREREQ`).
- **Integration role**: Centralizes portability behavior so other headers can use attributes/diagnostics without scattering compiler conditionals.
- **Risks**:
  - Silent fallback to empty macros on older/unknown compilers can reduce diagnostics or annotation strength.
- **Study notes**:
  - Cross-check where `PAM_IS_SAME_TYPE` and `DIAG_*` are used to understand compile-time safety patterns.

---

### `sources/base-system/linux-pam/libpam/include/pam_i18n.h`
- **Purpose**: Thin i18n abstraction for translated strings.
- **Important symbols/config**:
  - `ENABLE_NLS` controls behavior.
  - With NLS: `_(msgid) -> dgettext(PACKAGE, msgid)`, `N_(msgid) -> msgid`.
  - Without NLS: both macros return original string.
- **Dependencies**:
  - `<libintl.h>` only when `ENABLE_NLS` is enabled.
  - `PACKAGE` macro must be available (typically from build-generated config headers).
- **Integration role**: Gives uniform translation call sites across libpam and modules, with no-op behavior when localization is disabled.
- **Risks**:
  - Missing/incorrect `PACKAGE` domain leads to failed translation lookup.
- **Study notes**:
  - Track compile definitions for `ENABLE_NLS` and `PACKAGE` in build config.

---

### `sources/base-system/linux-pam/libpam/include/pam_inline.h`
- **Purpose**: Shared inline helpers/macros for safety, string handling, formatting, memory wiping, and password I/O.
- **Important symbols/config**:
  - Compile-time checks:
    - `PAM_FAIL_BUILD_ON_ZERO`, `PAM_IS_NOT_ARRAY`, `PAM_MUST_BE_ARRAY`, `PAM_MUST_NOT_BE_ARRAY`, `PAM_ARRAY_SIZE`.
  - Integer-extension helpers:
    - `zero_extend_signed_to_ull`, `sign_extend_unsigned_to_ll`.
  - Prefix helpers:
    - `pam_str_skip_prefix_len`, `pam_str_skip_prefix`.
    - `pam_str_skip_icase_prefix_len`, `pam_str_skip_icase_prefix`.
  - Secure wiping:
    - `pam_overwrite_n` (selects `memset_explicit`, `explicit_bzero`, or asm barrier fallback).
    - `pam_overwrite_string`, `pam_overwrite_array`, `pam_overwrite_object`.
  - Sensitive cleanup:
    - `pam_drop_response(struct pam_response *reply, int replies)`.
  - Formatting wrappers:
    - `pam_asprintf`, `pam_snprintf`, `pam_sprintf`.
  - Input parsing/security:
    - `pam_read_passwords` reads NUL-separated passwords from FD into fixed-size buffers.
    - `pam_consttime_streq` constant-time style comparison loop.
- **Dependencies**:
  - Internal: `pam_cc_compat.h` and PAM attribute macros (`PAM_FORMAT`, `PAM_NONNULL`, `PAM_MAX_RESP_SIZE`, `struct pam_response` from PAM headers).
  - libc/POSIX: `vasprintf`, `vsnprintf`, `read`, `memchr`, `strncasecmp`, `errno`, etc.
  - Feature macros: `HAVE_MEMSET_EXPLICIT`, `HAVE_EXPLICIT_BZERO`.
- **Integration role**: Core utility layer reused by libpam and modules to enforce safer patterns (especially around buffers and secret handling).
- **Risks**:
  - `pam_read_passwords` assumes caller preallocates `npass` buffers of `PAM_MAX_RESP_SIZE + 1`; misuse risks corruption.
  - `pam_consttime_streq` still depends on `userinput` traversal length and requires valid NUL-terminated strings.
  - Macro-heavy compile-time checks can be non-obvious when debugging compile errors.
- **Study notes**:
  - Audit call sites of `pam_read_passwords` and wipe macros first; these are highest security-impact helpers.
  - Verify which wipe backend is selected on target platforms via generated `config.h`.

---

### `sources/base-system/linux-pam/libpam/include/test_assert.h`
- **Purpose**: Lightweight assertion macros for tests with immediate abort on failure.
- **Important symbols/config**:
  - Core `ASSERT_` captures expected/seen values once (`__typeof__`) and prints file/line plus hex values.
  - Convenience macros: `ASSERT_EQ`, `ASSERT_NE`, `ASSERT_LT`, `ASSERT_LE`, `ASSERT_GT`, `ASSERT_GE`.
  - Fallback `PATH_MAX` definition to `4096` if absent.
- **Dependencies**:
  - Includes `<config.h>`, standard headers (`limits.h`, `stdio.h`, `stdlib.h`).
- **Integration role**: Standardizes test failure reporting and avoids repeated assertion boilerplate in test sources.
- **Risks**:
  - Values are printed as `unsigned long`; type-width/sign interpretation may be lossy for some types.
  - Uses GNU `__typeof__`, reducing strict non-GNU compiler portability.
- **Study notes**:
  - Check test files for assumptions about assertion formatting and whether non-integer types are asserted via these macros.

