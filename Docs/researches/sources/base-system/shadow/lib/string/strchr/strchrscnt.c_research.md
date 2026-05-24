# Research: sources/base-system/shadow/lib/string/strchr/strchrscnt.c

Source group: `group-004455-aaa4e2c3a33e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/string/strchr/strchrcnt.c`
- **Purpose:** Translation unit that pairs with `strchrcnt.h` and provides `extern inline` declaration for `strchrcnt`.
- **Important symbols/config:** `extern inline size_t strchrcnt(const char *s, char c);`
- **Dependencies:** `config.h`, `string/strchr/strchrcnt.h`, `<stddef.h>`.
- **Integration role:** Likely part of the project’s inline-function linkage pattern (header has body; `.c` helps ensure correct symbol emission/ABI behavior across compilers/modes).
- **Risks:** Inline linkage semantics are compiler/config sensitive; behavior depends on how `inline`/`extern inline` is configured in this codebase.
- **Study notes:** Verify project-wide convention for inline utilities and whether this TU is required for shared/static builds.

### `sources/base-system/shadow/lib/string/strchr/strchrcnt.h`
- **Purpose:** Defines `strchrcnt`, which counts occurrences of one character in a C string.
- **Important symbols/config:**  
  - `ATTR_STRING(1)` annotation on parameter 1.  
  - `inline size_t strchrcnt(const char *s, char c)` implementation.
- **Dependencies:** `config.h`, `<stddef.h>`, `attr.h`, `string/strcmp/streq.h`.
- **Integration role:** Base helper reused by higher-level counting utility (`strchrscnt`).
- **Risks:**  
  - No null-pointer guard (`s == NULL` is UB).  
  - Loop termination relies on `streq(s, "")`; correctness/perf assumptions depend on `streq` semantics.
- **Study notes:** `streq(s, "")` effectively means “until `*s == '\0'`”; consider direct `*s != '\0'` for clarity if style permits.

### `sources/base-system/shadow/lib/string/strchr/strchrscnt.c`
- **Purpose:** Companion TU for `strchrscnt.h`, using `extern inline` declaration for `strchrscnt`.
- **Important symbols/config:** `extern inline size_t strchrscnt(const char *s, const char *c);`
- **Dependencies:** `config.h`, `string/strchr/strchrscnt.h`, `<stddef.h>`.
- **Integration role:** Same inline-linkage support pattern as other string helpers.
- **Risks:** Same compiler/linkage sensitivity as other `extern inline` units.
- **Study notes:** Check whether all inline utility headers in this subtree follow identical `.c` pairing.

### `sources/base-system/shadow/lib/string/strchr/strchrscnt.h`
- **Purpose:** Defines `strchrscnt`, counting occurrences in `s` for every character listed in `c`.
- **Important symbols/config:**  
  - `ATTR_STRING(1)`, `ATTR_STRING(2)`.  
  - `inline size_t strchrscnt(const char *s, const char *c)`.
- **Dependencies:** `config.h`, `<stddef.h>`, `attr.h`, `string/strchr/strchrcnt.h`, `string/strcmp/streq.h`.
- **Integration role:** Composition utility layered on `strchrcnt`.
- **Risks:**  
  - Duplicate chars in `c` are counted repeatedly (intentional or not).  
  - Time complexity is roughly `O(|c| * |s|)`.  
  - No null-pointer checks for `s`/`c`.
- **Study notes:** Behavior differs from “count chars from a set” if `c` contains repeats; verify caller expectations.

### `sources/base-system/shadow/lib/string/strchr/strnul.c`
- **Purpose:** Minimal TU including `strnul.h`; no standalone symbols visible here.
- **Important symbols/config:** None defined in this file.
- **Dependencies:** `config.h`, `string/strchr/strnul.h`.
- **Integration role:** Likely build-system consistency (one source per utility header) even when header uses macro-only implementation.
- **Risks:** Potentially redundant TU unless required by build conventions.
- **Study notes:** Confirm whether this file exists for uniformity, install targets, or future expansion.

### `sources/base-system/shadow/lib/string/strchr/strnul.h`
- **Purpose:** Defines `strnul(s)` macro as pointer to string terminator.
- **Important symbols/config:** `#define strnul(s) strchr(s, '\0')`.
- **Dependencies:** `config.h`, `<string.h>` (for `strchr`).
- **Integration role:** Small convenience wrapper used where explicit “find NUL terminator” semantics are desired.
- **Risks:**  
  - Macro (not function): no type checking beyond `strchr` call context.  
  - Null input is UB (same as `strchr`).
- **Study notes:** Distinct from GNU `strchrnul` (different name/semantics); this macro always targets `'\0'` explicitly.

