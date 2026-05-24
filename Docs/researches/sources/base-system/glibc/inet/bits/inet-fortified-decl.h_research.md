# Research: sources/base-system/glibc/inet/bits/inet-fortified-decl.h

Source group: `group-002345-782a0aed88ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/inet/bits/inet-fortified-decl.h`

- **Purpose:** Declares fortify-related internal entry points and redirect aliases/warn variants for `inet_ntop` and `inet_pton`, so fortified wrappers can choose checked vs unchecked implementations.
- **Important symbols/configuration:** `__inet_ntop_chk`, `__inet_pton_chk` are checked backends; `__inet_ntop_alias`, `__inet_pton_alias` map to original libc symbols via `__REDIRECT_FORTIFY_NTH`; `__inet_ntop_chk_warn`, `__inet_pton_chk_warn` add compile-time warning attributes; include gate enforces inclusion via `<arpa/inet.h>` only.
- **Dependencies:** Requires `_ARPA_INET_H`; relies on glibc fortify macro layer (`__REDIRECT_*`, `__warnattr`) and network types like `socklen_t`.
- **Integration role:** Provides declarations consumed by `bits/inet-fortified.h` wrappers and by libc fortify plumbing during header-level interposition.
- **Risks:** Warning quality depends on compiler support for attributes/redirection; incorrect direct inclusion is hard-failed; message wording for `inet_pton` warning here (“too small”) differs slightly from wrapper-side warning text (“less than 4”).
- **Study notes:** This file is declaration-only and part of the libc header ABI machinery; good place to trace how fortify adds diagnostics without changing public function names.

## `sources/base-system/glibc/inet/bits/inet-fortified.h`

- **Purpose:** Implements fortified inline/overloadable wrappers for `inet_ntop` and `inet_pton`, enforcing object-size-aware checks and routing to safe paths.
- **Important symbols/configuration:** `__fortify_function`, `__attribute_overloadable__`, `__NTH`; Clang-specific args/warnings (`__fortify_clang_overload_arg`, `__fortify_clang_warning_only_if_bos_lt`, `__fortify_clang_warning_only_if_bos0_lt`); runtime/compile-time dispatch through `__glibc_fortify(...)` with `__glibc_objsize(__dst)`.
- **Dependencies:** Includes `bits/inet-fortified-decl.h`; depends on address family constants (`AF_INET`, `AF_INET6`) and `struct in_addr`/`struct in6_addr`; behavior differs under `__fortify_use_clang`.
- **Integration role:** This is the active fortify layer users hit through `<arpa/inet.h>`; it connects public API calls to libc’s checked aliases while preserving signature compatibility.
- **Risks:** Size inference for `inet_pton` is AF-dependent in non-Clang path; unknown AF falls back to alias (no AF-based size expectation); diagnostics can vary by compiler and object-size discoverability.
- **Study notes:** `inet_ntop` uses caller-provided `__dst_size` as expected size input; `inet_pton` computes expected destination size from AF (non-Clang) before passing through `__glibc_fortify`, showing two fortify patterns in one header.

