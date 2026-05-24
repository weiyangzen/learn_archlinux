# Research: sources/base-system/shadow/lib/shadow/gshadow/sgetsgent.c

Source group: `group-004446-4405ce421d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/shadow/gshadow/endsgent.c`
- **Purpose:** Implements `endsgent()` to end gshadow stream usage.
- **Important symbols/configuration:** Built only when `SHADOWGRP` is defined and system `<gshadow.h>` is unavailable.
- **Dependencies:** Global `FILE *gshadow` from `gshadow.h`; `fclose()`.
- **Integration role:** Part of fallback libc-style gshadow API lifecycle (`setsgent/getsgent/endsgent`).
- **Risks:** No error propagation from `fclose()`; global state is process-wide and non-thread-safe.
- **Study notes:** Behavior is idempotent (safe to call repeatedly).

### `sources/base-system/shadow/lib/shadow/gshadow/endsgent.h`
- **Purpose:** Public declaration wrapper for `endsgent`.
- **Important symbols/configuration:** `__has_include(<gshadow.h>)` switch: import system API or expose local prototype.
- **Dependencies:** `config.h`, optionally system `<gshadow.h>`.
- **Integration role:** Keeps callers source-compatible across platforms/toolchains.
- **Risks:** ABI/semantic drift possible if local fallback diverges from system header behavior.
- **Study notes:** This include pattern is repeated across the gshadow submodule.

### `sources/base-system/shadow/lib/shadow/gshadow/fgetsgent.c`
- **Purpose:** Reads one line from a stream and parses it into `struct sgrp`.
- **Important symbols/configuration:** `fgetsgent(FILE *fp)`; active under `SHADOWGRP && !__has_include(<gshadow.h>)`.
- **Dependencies:** `getline()`, `stpsep()` newline trimming, `sgetsgent()` parser.
- **Integration role:** Core stream-to-struct adapter used by `getsgent()`.
- **Risks:** Rejects line if newline separator not found (`stpsep(...,"\n")==NULL`), so a final unterminated line may be dropped; returned struct lifetime depends on `sgetsgent()` static storage model.
- **Study notes:** Frees temporary line buffer on both success and failure paths.

### `sources/base-system/shadow/lib/shadow/gshadow/fgetsgent.h`
- **Purpose:** Declares `fgetsgent`.
- **Important symbols/configuration:** Switches between system `<gshadow.h>` and local prototype.
- **Dependencies:** `stdio.h`, local `sgrp.h`.
- **Integration role:** Interface boundary for parsing entries from arbitrary `FILE*`.
- **Risks:** Same portability/sync concerns as other wrapper headers.
- **Study notes:** Parameter name differs (`stream`) vs implementation (`fp`), but signature is equivalent.

### `sources/base-system/shadow/lib/shadow/gshadow/getsgent.c`
- **Purpose:** Returns next gshadow entry from global stream.
- **Important symbols/configuration:** `getsgent()` lazy-initializes global stream via `setsgent()` if needed.
- **Dependencies:** `gshadow` global, `setsgent()`, `fgetsgent()`.
- **Integration role:** libc-like iterator over `/etc/gshadow`.
- **Risks:** Uses global mutable state (not thread-safe/reentrant); no explicit open-error reporting.
- **Study notes:** If open fails, `fgetsgent(NULL)` returns `NULL`, collapsing errors into EOF-like behavior.

### `sources/base-system/shadow/lib/shadow/gshadow/getsgent.h`
- **Purpose:** Declares `getsgent`.
- **Important symbols/configuration:** Conditional include/prototype pattern with `__has_include`.
- **Dependencies:** local `sgrp.h` or system header.
- **Integration role:** Public iterator API in fallback implementation.
- **Risks:** Behavior compatibility depends on local implementation details.
- **Study notes:** Minimal header; no extra contracts documented.

### `sources/base-system/shadow/lib/shadow/gshadow/getsgnam.c`
- **Purpose:** Lookup by group name via linear scan.
- **Important symbols/configuration:** `getsgnam(const char *name)` resets stream with `setsgent()` then loops `getsgent()`.
- **Dependencies:** `strcmp()`, `setsgent()`, `getsgent()`.
- **Integration role:** Name-based query helper over sequential API.
- **Risks:** O(n) scan; global iterator position is reset as side effect; no null-check on `name`.
- **Study notes:** Returns pointer to static parser-backed data from deeper stack (`sgetsgent()`), not caller-owned memory.

### `sources/base-system/shadow/lib/shadow/gshadow/getsgnam.h`
- **Purpose:** Declares `getsgnam`.
- **Important symbols/configuration:** Same system-header fallback switch.
- **Dependencies:** local `sgrp.h` or `<gshadow.h>`.
- **Integration role:** Exposes name lookup in portability layer.
- **Risks:** Caller expectations may differ if platform native API semantics vary.
- **Study notes:** Prototype uses unnamed `const char *` parameter.

### `sources/base-system/shadow/lib/shadow/gshadow/gshadow.c`
- **Purpose:** Defines global stream handle `FILE *gshadow`.
- **Important symbols/configuration:** Initialized to `NULL`.
- **Dependencies:** `stdio.h`.
- **Integration role:** Shared module state used by `setsgent/getsgent/endsgent`.
- **Risks:** Global state couples all users and is not thread-safe.
- **Study notes:** Single-definition TU prevents multiple-definition linker issues.

### `sources/base-system/shadow/lib/shadow/gshadow/gshadow.h`
- **Purpose:** Declares shared gshadow stream and path macro.
- **Important symbols/configuration:** Fallback `_PATH_GSHADOW` to `"/etc/gshadow"` if system path macro absent; `extern FILE *gshadow`.
- **Dependencies:** `<paths.h>`, `<stdio.h>`.
- **Integration role:** Central config/state header for gshadow file access.
- **Risks:** Hardcoded default path may not match nonstandard layouts/chroots unless overridden.
- **Study notes:** `_PATH_GSHADOW` override point is useful for portability testing.

### `sources/base-system/shadow/lib/shadow/gshadow/putsgent.c`
- **Purpose:** Serializes `struct sgrp` to gshadow text line and writes to stream.
- **Important symbols/configuration:** `putsgent(const struct sgrp*, FILE*)`; manual size calculation + `stpcpy`.
- **Dependencies:** `malloc_T`, `strlen`, `stpcpy`, `fputs`.
- **Integration role:** Reverse of parsing path (`fgetsgent/sgetsgent`) for writing entries.
- **Risks:** Write loops dereference `sgrp->sg_adm[i]` / `sgrp->sg_mem[i]` without outer null checks (potential crash if list pointers are `NULL`); field contents are unescaped (embedded `:`/`,`/`\n` would corrupt format).
- **Study notes:** Size computation includes small constant slack (`+10`); logic assumes conventional null-terminated string-vector layout.

### `sources/base-system/shadow/lib/shadow/gshadow/putsgent.h`
- **Purpose:** Declares `putsgent`.
- **Important symbols/configuration:** Conditional import of system `<gshadow.h>` or local prototype.
- **Dependencies:** `stdio.h`, local `sgrp.h`.
- **Integration role:** Public write-side API in fallback layer.
- **Risks:** Same parity risk with system semantics.
- **Study notes:** Signature matches libc-style pattern.

### `sources/base-system/shadow/lib/shadow/gshadow/setsgent.c`
- **Purpose:** Initializes or rewinds global gshadow stream.
- **Important symbols/configuration:** `setsgent()` rewinds existing `gshadow` else opens `_PATH_GSHADOW` with mode `"re"`.
- **Dependencies:** `gshadow` global, `_PATH_GSHADOW`, `rewind()`, `fopen()`.
- **Integration role:** Entry-point for iteration reset and first open.
- **Risks:** No error return path; `"e"` fopen mode is non-portable extension on some libc/toolchains.
- **Study notes:** Keeps file descriptor open across calls until `endsgent()`.

### `sources/base-system/shadow/lib/shadow/gshadow/setsgent.h`
- **Purpose:** Declares `setsgent`.
- **Important symbols/configuration:** System-header substitution via `__has_include`.
- **Dependencies:** `config.h` and optional `<gshadow.h>`.
- **Integration role:** Public reset/open API for gshadow iteration.
- **Risks:** Hidden side effects on global stream position/state.
- **Study notes:** No arguments, no status return.

### `sources/base-system/shadow/lib/shadow/gshadow/sgetsgent.c`
- **Purpose:** Parses one gshadow-format string into `struct sgrp`.
- **Important symbols/configuration:** Static `struct sgrp sgroup` and static `char *dup`; `build_list()` helper builds `char**` lists.
- **Dependencies:** `strdup/free`, `strsep2arr_a` (split into 4 fields), `xastrsep2ls`, `streq`, `stpsep`.
- **Integration role:** Core text parser used by `fgetsgent`; establishes in-memory representation.
- **Risks:** Not thread-safe/reentrant due to static storage; returned pointers are invalidated by next call; assumes splitter/list helpers return shapes compatible with `l[n-1]` access.
- **Study notes:** Frees previous `sg_adm/sg_mem` and reuses one static struct to avoid per-entry struct allocation.

### `sources/base-system/shadow/lib/shadow/gshadow/sgetsgent.h`
- **Purpose:** Declares `sgetsgent`.
- **Important symbols/configuration:** Uses system `<gshadow.h>` when available, else local parser prototype.
- **Dependencies:** local `sgrp.h`.
- **Integration role:** Parser API boundary for string-based ingestion.
- **Risks:** Caller must understand non-owning/static-lifetime return semantics from implementation.
- **Study notes:** Narrow, parse-only interface.

### `sources/base-system/shadow/lib/shadow/gshadow/sgrp.c`
- **Purpose:** Translation unit for `sgrp` type include; no runtime logic.
- **Important symbols/configuration:** Includes only `sgrp.h`.
- **Dependencies:** Header-driven only.
- **Integration role:** May exist for build system/library completeness and symbol organization.
- **Risks:** None in code; meaningful behavior is entirely header-defined.
- **Study notes:** Useful marker that `struct sgrp` is primarily an interface type, not an owning object with methods.

### `sources/base-system/shadow/lib/shadow/gshadow/sgrp.h`
- **Purpose:** Defines fallback `struct sgrp` when system `<gshadow.h>` is absent.
- **Important symbols/configuration:** Fields: `sg_namp`, `sg_passwd`, `sg_adm`, `sg_mem`; conditional replacement with system header.
- **Dependencies:** `config.h`, optional `<gshadow.h>`.
- **Integration role:** Canonical data model used across parser/serializer/lookup functions.
- **Risks:** Memory ownership/lifetime is not encoded in type (easy misuse); structure must remain ABI-compatible with expected consumers in fallback mode.
- **Study notes:** List fields are null-terminated `char**` vectors by convention in this module.

