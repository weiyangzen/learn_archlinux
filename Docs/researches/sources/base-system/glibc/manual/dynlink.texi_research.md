# Research: sources/base-system/glibc/manual/dynlink.texi

Source group: `group-002414-d9dc173de8e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/manual/ctype.texi`

**Purpose**
- Documents glibc character classification and case-conversion APIs for both narrow (`char`/`int`) and wide (`wint_t`) characters.
- Explains locale-dependent behavior (`LC_CTYPE`) and portability caveats.

**Important Symbols / Configuration**
- Narrow classification/conversion (`<ctype.h>`): `isalpha`, `isdigit`, `isspace`, `isblank`, `isprint`, `tolower`, `toupper`, plus BSD/SVID extensions (`isascii`, `toascii`, `_tolower`, `_toupper`).
- Wide classification/mapping (`<wctype.h>`): `wctype_t`, `wctype`, `iswctype`, `iswalpha`…`iswxdigit`; `wctrans_t`, `wctrans`, `towctrans`, `towlower`, `towupper`.
- Critical argument contract: pass `EOF` or values representable as `unsigned char` for `is*`/`to*` narrow APIs.

**Dependencies**
- Locale system (`LC_CTYPE`) and locale data tables.
- Header split: `<ctype.h>`, `<wctype.h>`, and one note that `iswblank` is declared in `<wchar.h>`.
- Conversion dependency for safe narrow→wide bridging: `btowc`.

**Integration Role**
- Core reference for safe text handling in libc consumers.
- Connects API semantics to implementation constraints (thread-safety annotations, locale lookup behavior).
- Provides guidance for generic class-name driven classification via `wctype`/`iswctype`.

**Risks / Pitfalls**
- UB/bugs from passing signed `char` directly to narrow `is*` APIs.
- Locale-sensitive behavior can change classification/case results unexpectedly across environments.
- Wrong narrow→wide cast (`(wint_t)c`) can misclassify; must use `btowc`.
- `iswdigit` may match non-ASCII decimal-like digits; naive `L'0'` arithmetic may fail.

**Study Notes**
- Distinguish “portable contract” from glibc extensions (e.g., signed-char acceptance).
- Treat wide-class descriptor reuse (`wctype` result caching) as a performance pattern.
- Pay attention to safety tags and comments around locale mutability assumptions.

---

### FILE: `sources/base-system/glibc/manual/debug.texi`

**Purpose**
- Documents programmatic stack backtrace support for diagnostics when debugger use is impractical.

**Important Symbols / Configuration**
- `<execinfo.h>` APIs: `backtrace`, `backtrace_symbols`, `backtrace_symbols_fd`.
- Linker/runtime note: symbol names in output may require flags like `-rdynamic`.
- Safety annotations differentiate MT safety vs async-signal/cancellation safety concerns.

**Dependencies**
- Stack-unwinding backend behavior (often via `libgcc_s`/`_Unwind_*`, possibly `libunwind` path).
- Dynamic loader symbol resolution for formatting address-to-symbol info.
- Heap dependency for `backtrace_symbols` (`malloc`-allocated returned block).

**Integration Role**
- Enables crash/error logging pipelines to capture call stacks in-process.
- `backtrace_symbols_fd` is positioned for low-memory/failure-path usage (no malloc).

**Risks / Pitfalls**
- Optimizations (inlining, tail calls, frame-pointer omission) degrade trace fidelity.
- `backtrace_symbols` allocation must be `free`d; unsuitable in allocator-corruption paths.
- Async-signal safety is limited; not all routines safe in signal handlers.

**Study Notes**
- Prefer `backtrace_symbols_fd` for emergency diagnostics.
- Validate build flags and optimization settings if backtrace quality matters.

---

### FILE: `sources/base-system/glibc/manual/dir`

**Purpose**
- Top-level GNU Info directory node boilerplate (`(dir)Top`) for manual navigation.

**Important Symbols / Configuration**
- Not API-bearing; provides Info menu conventions (`q`, `?`, `d`, `m...`).

**Dependencies**
- Consumed by Info readers (GNU Info/Emacs Info mode).

**Integration Role**
- Entry point metadata for documentation browsing, not functional libc behavior.

**Risks / Pitfalls**
- Low technical risk; mainly formatting/packaging correctness for Info docs.

**Study Notes**
- Treat as infrastructure artifact, not source of runtime semantics.

---

### FILE: `sources/base-system/glibc/manual/dynlink.texi`

**Purpose**
- Comprehensive dynamic linker manual chapter: invocation, diagnostics, env controls, introspection APIs, and hardening guidance.

**Important Symbols / Configuration**
- Invocation/diagnostics: `ld.so --list-diagnostics`; ABNF-like diagnostics format.
- Env vars: `LD_DEBUG` (keywords: `libs`, `reloc`, `symbols`, `tls`, `security`, etc.), `LD_DEBUG_OUTPUT`.
- Introspection types/APIs: `struct link_map`, `dlinfo` requests (`RTLD_DI_LINKMAP`, `RTLD_DI_PHDR`, `RTLD_DI_TLS_*`, etc.), `_dl_find_object`, `struct dl_find_object`, `DLFO_*` macros.
- Hardening/build flags: `-Wl,-z,now`, `-Wl,-z,relro`, `-ftls-model=initial-exec`, `-Wl,-z,defs`, avoid `-rpath`, avoid `dlopen`/`dlclose` in restricted profiles.

**Dependencies**
- ELF runtime/linker internals, namespaces (`dlmopen`), TLS models, loader search paths.
- Platform-specific probing outputs (x86 CPUID, AArch64 registers).
- Toolchain expectations (GNU binutils/BFD ld, readelf for validation workflows).

**Integration Role**
- Bridges runtime loader behavior with developer controls and operational diagnostics.
- Provides a policy-like checklist for deterministic, hardened dynamic linking.
- Serves as reference for low-level observability of loaded objects.

**Risks / Pitfalls**
- Non-portable assumptions (e.g., treating `dlopen` handle as `link_map*`) explicitly warned against.
- Thread-safety caveats around mutable loader state and `dlclose` races.
- Buffer-overflow-prone legacy requests (`RTLD_DI_ORIGIN`, `RTLD_DI_SERINFO` two-step sizing race).
- Complex C++/ODR/symbol interposition interactions can cause subtle runtime inconsistencies.

**Study Notes**
- Separate “introspection API contracts” from “hardening recommendations”; they target different maturity levels.
- The hardening section is effectively an audit checklist; map it to CI/static artifact checks (`readelf -dW`, `-sDW`).
- Diagnostics format is machine-readable but version-evolving; parsers should be tolerant.

---

### FILE: `sources/base-system/glibc/manual/errno.texi`

**Purpose**
- Defines glibc error-reporting model (`errno`, error codes, message/reporting helpers).

**Important Symbols / Configuration**
- Core variable: `errno` (`<errno.h>`), semantics and misuse warnings.
- Error code macros (`E*`) with standards provenance and portability notes (`EAGAIN==EWOULDBLOCK` on glibc; `ENOTSUP` vs `EOPNOTSUPP` may alias).
- Message/reporting APIs:
  - `<string.h>`: `strerror`, `strerror_l`, GNU/POSIX `strerror_r`, `strerrorname_np`, `strerrordesc_np`
  - `<stdio.h>`: `perror`
  - GNU `<error.h>`: `error`, `error_at_line`, globals (`error_print_progname`, `error_message_count`, `error_one_per_line`)
  - BSD compatibility `<err.h>`: `warn*`, `err*`.

**Dependencies**
- Locale/i18n for translated messages (`strerror`, `strerror_l`).
- Threading and global/shared state for `error*` globals.
- Signal behavior interactions (`EINTR`, `SIGPIPE` with `EPIPE`).

**Integration Role**
- Canonical contract for checking failures and rendering user-facing diagnostics.
- Important for library/application boundaries where `errno` lifetime and clobbering matter.

**Risks / Pitfalls**
- Checking `errno` without checking function-specific failure indicator is incorrect.
- Confusion between GNU and POSIX `strerror_r` signatures/semantics.
- `strerror` returned pointer invalidation across subsequent calls/thread exit.
- Some helpers are MT-unsafe or globally stateful (`error_one_per_line`, stderr races).

**Study Notes**
- For robust code, prefer explicit error capture (`saved_errno`) and deterministic formatters.
- Treat large undocumented Linux-specific errno block as completeness data, not stable cross-platform API guidance.

---

### FILE: `sources/base-system/glibc/manual/fdl-1.3.texi`

**Purpose**
- Embeds GNU Free Documentation License v1.3 text for redistribution/modification terms of documentation.

**Important Symbols / Configuration**
- Legal definitions: Invariant Sections, Cover Texts, Transparent vs Opaque copies.
- Operational clauses: verbatim copying, modifications, combining/collections, translation, termination, relicensing.
- Addendum provides template notice text for adopting the license.

**Dependencies**
- Legal/documentation distribution workflow rather than runtime code.
- Referenced FSF and GNU licenses URLs.

**Integration Role**
- Governs how this manual content can be copied, modified, and redistributed.
- Required compliance component when republishing or deriving manual texts.

**Risks / Pitfalls**
- Non-compliance risk in modified/large-scale redistribution (cover texts, invariant sections, transparent copy requirements).
- Mixing documents under different constraints requires careful section/title preservation.

**Study Notes**
- Track this as licensing metadata in research outputs.
- If deriving docs, preserve required notices verbatim and verify invariant-section obligations.

