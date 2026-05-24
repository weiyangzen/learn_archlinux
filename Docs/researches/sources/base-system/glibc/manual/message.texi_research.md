# Research: sources/base-system/glibc/manual/message.texi

Source group: `group-002419-ba12207ef5e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/memory.texi`

**Purpose**
- Core glibc manual chapter for virtual memory: process memory model, allocator APIs, protection/paging controls, and lock semantics.
- Mixes conceptual guidance with API contracts, safety annotations, portability notes, and operational tuning/debugging guidance.

**Important symbols / configuration**
- Allocation APIs: `malloc`, `free`, `free_sized`, `free_aligned_sized`, `realloc`, `reallocarray`, `calloc`.
- Alignment APIs: `aligned_alloc`, `posix_memalign`, legacy `memalign`, `valloc`, plus `memalignment` (C23).
- Tuning/introspection: `mallopt` (`M_MMAP_MAX`, `M_MMAP_THRESHOLD`, `M_PERTURB`, `M_TOP_PAD`, `M_TRIM_THRESHOLD`, `M_ARENA_TEST`, `M_ARENA_MAX`), `mallinfo2`.
- Debugging hooks/tools: `mcheck`, `mprobe`, `mtrace`, `muntrace`, `MALLOC_CHECK_`, preload `libc_malloc_debug`.
- Replacement allocator contract: minimum replacement set (`malloc/free/calloc/realloc`) and recommended extended set.
- Obstack subsystem (`obstack_*`) and `alloca`/VLA guidance.
- VM syscalls wrapped/documented: `brk`, `sbrk`, `mprotect`, Linux `mseal`, `pkey_*`, `mlock*`/`munlock*`.
- Runtime env knobs: `MALLOC_*` variables for allocator behavior.

**Dependencies**
- Headers: `stdlib.h`, `malloc.h`, `mcheck.h`, `obstack.h`, `unistd.h`, `sys/mman.h`, `threads.h`, etc.
- Kernel features: `mmap`, `mremap`, `madvise`, pkeys, page locking, resource limits.
- Architecture/kernel-specific behavior (alignment, exec/read implications, pkey support matrix).

**Integration role**
- Canonical behavioral spec for libc memory APIs used by application code and by other libc/manual chapters.
- Bridges user-facing API guarantees with implementation concepts (ptmalloc arenas, mmap thresholding, chunk behavior).
- Documents safety tags (`MT-Safe`, `AS-Unsafe`, `AC-Unsafe`) that influence signal/thread/cancellation-safe usage patterns.

**Risks / pitfalls highlighted**
- Undefined behavior and portability traps: zero-size allocations/reallocations, alignment assumptions, freeing wrong allocator families, use-after-free.
- Deprecated/legacy interfaces (`memalign`, `valloc`, `brk/sbrk` for app-level use).
- Replacement allocator incompleteness can cause heap corruption or static link/runtime failures.
- Debug facilities require preload/library setup; some are thread/signal-unsafe by design.
- Locking memory can hurt system-wide performance and can still see copy-on-write fault effects.

**Study notes**
- High-value sections for implementation mapping: GNU allocator overview, tunables, heap consistency/debugging, replacement allocator rules.
- Track standards evolution in this file (e.g., POSIX.1-2024 `reallocarray`, C23 `memalignment`, `free_sized` family) when auditing portability.
- Safety annotation blocks are dense but essential for concurrent/runtime-critical code audits.

---

## `sources/base-system/glibc/manual/message.texi`

**Purpose**
- glibc manual chapter for i18n message translation, covering both X/Open `catgets` and POSIX `gettext` ecosystems.
- Explains catalog formats, lookup rules, build tooling flow, plural handling, and runtime/user configuration controls.

**Important symbols / configuration**
- `catgets` path: `catopen`, `catgets`, `catclose`; catalog source syntax (`$set`, `$delset`, `$quote`); compiler tool `gencat`.
- `gettext` path: `gettext`, `dgettext`, `dcgettext`; domain setup via `textdomain`, `bindtextdomain`; plural APIs `ngettext`, `dngettext`, `dcngettext`.
- Charset control: `bind_textdomain_codeset`.
- Key environment variables: `NLSPATH` (`catgets`), `LANGUAGE`, `LC_ALL`, `LC_MESSAGES`, `LANG` (`gettext` resolution order).
- File layout convention: `dir/locale/LC_category/domain.mo`; locale aliasing via `locale.alias`.

**Dependencies**
- Headers/libraries: `nl_types.h` (`catgets`), `libintl.h` (`gettext`), locale infrastructure (`setlocale`, `nl_langinfo`).
- External tools/workflow: `gencat` for `.cat`; GNU gettext tools (`xgettext`, `msgfmt`, etc.) for `.mo`.
- Filesystem/locales deployment conventions under `${prefix}/share/locale`.

**Integration role**
- Defines how programs externalize UI strings and connect runtime locale state to catalog lookup.
- Serves as policy/guidance layer for package-level domain setup and translation deployment.
- Aligns libc-provided runtime functions with GNU gettext toolchain workflows.

**Risks / pitfalls highlighted**
- `catgets` numeric key management is error-prone (coordination collisions, silent wrong-string risks).
- Locale/env configuration complexity can cause fallback surprises if domains/paths/locales are misbound.
- `gettext` return type is mutable-looking `char *` but must be treated read-only.
- GUI short-string ambiguity requires disambiguation strategy (context-encoded msgids/wrappers).
- Plural handling must not be hardcoded in app logic; incorrect rules cause linguistic/runtime defects.

**Study notes**
- For modern codebases, this chapter itself indicates `gettext` is generally preferable; `catgets` remains for compatibility.
- Focus on domain binding + locale resolution chain + plural-form metadata as the core mental model.
- Keep distinction clear between programmer controls (`textdomain`/`bindtextdomain`) and user controls (`LANGUAGE`/locale env).

