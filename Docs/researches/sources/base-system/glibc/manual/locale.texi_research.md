# Research: sources/base-system/glibc/manual/locale.texi

Source group: `group-002418-90a018d25223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/locale.texi`

**Purpose**
- Defines glibc manual chapter for locale/internationalization behavior: how environment and `setlocale` drive libc behavior across collation, character handling, numeric/money/date formatting, messages, and yes/no parsing.
- Documents user-facing and programmer-facing APIs for locale selection and locale data access.

**Important symbols / configuration**
- Environment precedence model: `LC_ALL` > `LC_*` category variables > `LANG`; GNU extension `LANGUAGE` for message fallback chain.
- Locale categories/macros: `LC_COLLATE`, `LC_CTYPE`, `LC_MONETARY`, `LC_NUMERIC`, `LC_TIME`, `LC_MESSAGES`, `LC_ALL`.
- Core APIs: `setlocale`, `localeconv`, `nl_langinfo`, `strfmon`, `rpmatch`.
- Locale path behavior: `LOCPATH`, privileged-process ignore rule, slash-prefixed locale name handling, invalid-name constraints (`/` forbidden except leading path form, no `..` component).

**Dependencies**
- Headers: `locale.h`, `langinfo.h`, `nl_types.h`, `stdlib.h` (for `rpmatch`).
- Ties into many other manual nodes: character handling, collation, time formatting, message translation, yes/no handling.
- Uses safety annotation macros (e.g., `@safety{...}`) defined in manual macro infrastructure.

**Integration role**
- Serves as the canonical “locale model” chapter that other function chapters rely on rather than repeating locale semantics.
- Bridges standards and GNU specifics (POSIX/XOPEN vs GNU extensions such as `LANGUAGE`, `_NL_*` notes, `rpmatch` availability).

**Risks / gotchas**
- `setlocale` is global-process state and documented MT/AS/AC caveats are significant; concurrent use can be unsafe.
- Returned pointers from `setlocale` / `localeconv` are transient and may be overwritten.
- Locale-name parsing and fallback are system-specific; portability outside `"C"`/`"POSIX"` is limited.
- `localeconv` is explicitly described as limited/non-extensible; overuse can lock code into weak interfaces.

**Study notes**
- Track precedence rules and category semantics first, then API behavior (`setlocale("", LC_ALL)` pattern).
- Distinguish “automatic locale effects” (e.g., `strcoll`, `strftime`) vs “manual localization required” (messages/input logic).
- Pay attention to safety blocks for production code guidance, not just function signatures.

---

## `sources/base-system/glibc/manual/macros.texi`

**Purpose**
- Central Texinfo macro definitions used across the glibc manual for consistent naming, safety annotation rendering, standards tags, and shared text fragments.

**Important symbols / configuration**
- Naming macros: `@Theglibc`, `@theglibc`, `@glibcadj`, plus system-scope terms (`@gnusystems`, `@gnulinuxsystems`, etc.).
- Safety formatting macros: `@prelim`, `@mtsafe`, `@mtunsafe`, `@assafe`, `@asunsafe`, `@acsafe`, `@acunsafe`, and detailed cause tags (`@mtslocale`, `@mtsenv`, `@asulock`, `@acsmem`, etc.).
- Documentation plumbing: `@safety`, `@sampsafety`, `@standards`, `@standardsx`.
- Output-context conditionals: `@ifhtml`/`@ifnothtml` for man-page URL formatting; TeX/non-TeX math helpers.

**Dependencies**
- Used by most manual chapters (`locale.texi`, `math.texi`, etc.) via macro expansion.
- Depends on Texinfo conditional processing (`@ifclear`, `@ifhtml`, `@iftex`) and on build-time/manual-generation tooling.

**Integration role**
- Acts as manual-wide schema for safety taxonomy and wording consistency.
- Decouples chapter content from formatting policy, making broad documentation updates possible via one file.

**Risks / gotchas**
- Changing macro semantics can silently alter large portions of generated manual text.
- Safety-tag macro misuse can produce misleading thread/signal/cancellation guarantees.
- Placeholder macros (`@standards`, `@standardsx`) indicate transitional/annotation tooling coupling.

**Study notes**
- Learn this file before interpreting `@safety{...}` blocks elsewhere; it defines the vocabulary.
- Treat it as documentation infrastructure, not API behavior documentation.

---

## `sources/base-system/glibc/manual/maint.texi`

**Purpose**
- Maintenance appendix for contributors: source layout rules, adding functions/headers/tests, platform-specific header policy, fortification internals, symbol handling (notably 64-bit time), and porting model (`sysdeps` hierarchy).

**Important symbols / configuration**
- Build variables in subdir `Makefile`s: `subdir`, `headers`, `routines`, `aux`, `tests`, `others`, install/distribution/generated object lists.
- Platform header policy: `sys/platform/<name>.h`, symbol prefixing (`__<arch>_...`), GCC builtin coordination guidance.
- Fortify controls: `_FORTIFY_SOURCE` levels 1/2/3, `__builtin_object_size`, `__builtin_dynamic_object_size`, `_chk`/`_2` replacement naming patterns.
- Time ABI model: `__TIMESIZE`, `__time64_t`, `__USE_TIME_BITS64`, dual-time vs single-time configuration behavior.
- Porting machinery: `sysdeps` ordered search, `Implies`, `generic`, `Subdirs`, per-sysdep `Makefile`/`configure`/`configure.ac`.

**Dependencies**
- Tight coupling with glibc build system (`Rules`, `Makerules`, top-level `configure`) and Autoconf flow.
- Relies on sysdeps directory conventions and kernel/ABI assumptions (especially for time and Unix syscall glue).

**Integration role**
- Connects contributor workflow to actual build/ABI mechanics, preventing ad-hoc placement of code and symbols.
- Documents how architecture/OS specializations are selected and layered without forking common logic.

**Risks / gotchas**
- Incorrect sysdeps placement or missing generic counterpart can break fallback selection and portability.
- Fortify level changes can impact runtime abort behavior and performance.
- Time symbol handling is ABI-sensitive; mistakes can introduce Y2038 regressions or symbol mismatches.
- Stub function conventions (`ENOSYS`, `stub_warning`) are mandatory for link-time/user diagnostics.

**Study notes**
- Internalize the sysdeps search/implication algorithm first; it explains most “where should code live?” questions.
- For new APIs, verify interplay among source placement, symbol policy, tests, and install lists together.

---

## `sources/base-system/glibc/manual/math.texi`

**Purpose**
- Main math chapter for glibc manual: constants, real/complex math APIs, TS 18661 `_FloatN/_FloatNx` variants, error-model expectations, random-number APIs, and math inlining/optimization notes.

**Important symbols / configuration**
- Feature-test gating for constants: `M_*` availability via `_XOPEN_SOURCE`, GNU extra suffixes via `_GNU_SOURCE`, plus `_FloatN` macro families.
- Extensive API families across real/complex/trig/log/exp/hyperbolic/special functions; includes TS 18661-4 additions (`sinpi`, `powr`, `rootn`, etc.).
- Error/accuracy policy section: ULP targets, non-goal of universal correct rounding (except specific operations), architecture caveat for IBM `long double`.
- RNG sections contrast ISO/BSD/SVID/GNU reentrant/OpenBSD-style high-quality APIs (`arc4random*`), with safety annotations and thread-state models.
- Optimization behavior tied to GCC optimizer and `-ffast-math` tradeoffs.

**Dependencies**
- Headers: `math.h`, `complex.h`, `stdlib.h` for RNG.
- Cross-references to math error reporting, feature test macros, locale/safety macro infrastructure from `macros.texi`.
- Depends on architecture support matrix for `_Float128/_Float64x` and related symbols.

**Integration role**
- Central reference for libc numerical behavior and API surface, including standards provenance (`ISO`, `POSIX`, `TS 18661`, GNU/BSD/SVID).
- Provides contract-level expectations (domain/overflow behavior, safety properties) that inform both users and implementers/tests.

**Risks / gotchas**
- Portability traps: many functions are GNU or TS extensions; availability varies by platform/type support.
- Some legacy RNG APIs are MT-unsafe or statistically weak (`rand_r`, global `drand48` family) despite being documented.
- Accuracy guarantees are nuanced; consumers must not assume correct rounding across all functions/architectures.
- `-ffast-math` inlining can change errno/precision/range behavior relative to library calls.

**Study notes**
- Read in layers: standards/feature-test availability first, then function families, then accuracy/error model.
- For secure randomness, prefer `arc4random*` section over older ISO/BSD/SVID generators.
- Use safety annotations as part of API selection, not as afterthought documentation.

