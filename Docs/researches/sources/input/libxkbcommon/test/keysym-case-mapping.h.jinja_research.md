# Research: sources/input/libxkbcommon/test/keysym-case-mapping.h.jinja

Source group: `group-022749-ea539283c785`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/test/features.c`
- **Purpose:** Validates `xkb_feature_supported()` against all exported enum-feature domains, including flag and non-flag behavior.
- **Important symbols/config:** `XKB_FEATURE_ENUM_*` entries mapped to `*_values` arrays from `src/features/enums.h`; `ENUM_FLAG` vs `ENUM_NONE`; strict ordering/static count checks with `xkb_feature_values`.
- **Dependencies:** Public API (`xkbcommon-features.h`, `xkbcommon.h`) plus internal enum tables (`src/features/enums.h`), test helpers/macros (`test.h`, `utils.h`).
- **Integration role:** Acts as ABI/API guard so newly added enum values/features must be reflected in feature tables and remain queryable.
- **Risks / study notes:** Hard-coded highest flag value (`XKB_STATE_MATCH_NON_EXCLUSIVE`) can become stale when new flag enums grow; static assertions catch some drift but not all semantic expectations.

### `sources/input/libxkbcommon/test/filecomp.c`
- **Purpose:** Smoke-tests keymap file compilation success/failure cases and invalid API parameter handling for file-based loading.
- **Important symbols/config:** `test_compile_file()`, `xkb_keymap_new_from_file()`, `XKB_KEYMAP_FORMAT_TEXT_V1`; explicit positive/negative fixture list.
- **Dependencies:** Test harness context setup (`test_get_context`), filesystem test fixtures under `keymaps/`, core keymap API.
- **Integration role:** Protects parser/loader regressions and validates error-path stability for bad format/flag combinations.
- **Risks / study notes:** Uses `fclose(stdin)` then passes `stdin` to API for invalid-input tests; intentional but brittle if test harness behavior changes around stdio handling.

### `sources/input/libxkbcommon/test/headers-compatibility.cpp`
- **Purpose:** C++ compile-time compatibility check for public headers.
- **Important symbols/config:** Conditional includes on `HAS_XKB_X11` and `HAS_XKB_REGISTRY`; minimal `main`.
- **Dependencies:** Generated `config.h` feature macros and public headers.
- **Integration role:** Ensures headers are C++-clean and can be included together without declaration conflicts.
- **Risks / study notes:** Only verifies compilation, not linkage or runtime behavior; still valuable as an include-surface regression tripwire.

### `sources/input/libxkbcommon/test/introspection.c`
- **Purpose:** Tests internal file/section introspection helpers: file resolution, section parsing, include extraction, and iterator behavior.
- **Important symbols/config:** `xkb_resolve_file`, `xkb_file_section_parse`, `xkb_file_iterator_*`, `XKB_FILE_ITERATOR_FAIL_ON_INCLUDE_ERROR`, `XKB_KEYMAP_FORMAT_TEXT_V2`, `TEST_KEYMAP_COMPILE_FLAGS`.
- **Dependencies:** Internal headers (`src/xkbcomp/keymap-file-iterator.h`, `src/xkbcomp/ast.h`), path helpers, darray utilities, test fixture files.
- **Integration role:** Verifies parser/introspection layer used by tooling/debug flows and validates include-group semantics and map flags.
- **Risks / study notes:** Tightly coupled to internal structs and expected include ordering; commented TODO about multiple keymaps/file shows known unsupported behavior under test.

### `sources/input/libxkbcommon/test/keymap.c`
- **Purpose:** Broad functional test suite for keymap format support, rule compilation semantics, key lookup/modifier logic, iterators, and past regression (`issue_934`).
- **Important symbols/config:** `xkb_keymap_parse_format`, `xkb_keymap_supported_formats`, `xkb_keymap_key_get_mods_for_level`, `xkb_keymap_key_iterator_*`, many `test_compile_*` helpers; uses both public and some internal keymap fields.
- **Dependencies:** Core keymap/state APIs, evdev scancode constants, rule fixtures (`multiple-groups`, `awesome`, `numeric_keysyms`, etc.), test harness.
- **Integration role:** High-value contract test for keymap compilation/execution behavior across many edge cases and historical bugs.
- **Risks / study notes:** Heavy reliance on exact ordering/counts and internal fields (`keymap->...`) can make tests sensitive to non-functional refactors; excellent map of expected behavior for layouts/groups/modifiers.

### `sources/input/libxkbcommon/test/keyseq.c`
- **Purpose:** Exhaustive behavioral testing of runtime key sequence processing (set/latch/lock for groups and modifiers) across format V1/V2.
- **Important symbols/config:** `test_key_seq` macros, action options like `grp:*`, `lv3:*`, `caps:*`, `shift:*`; `get_keysym()` helper switches expected output by keymap format.
- **Dependencies:** Keymap compilation via rules and inline keymap buffers, evdev scancodes, keysym constants, test harness.
- **Integration role:** Core state-machine regression net for complex interaction semantics (simultaneous keys, latch-to-lock, unlock-on-press/release extensions).
- **Risks / study notes:** Very macro-dense and long sequences are hard to maintain/debug; format-dependent expectations indicate semantic divergence points that are critical for compatibility.

### `sources/input/libxkbcommon/test/keysym-case-mapping.h`
- **Purpose:** Generated helper for ICU-backed case-mapping expectations used by tests.
- **Important symbols/config:** `to_simple_lower()`, `to_simple_upper()`, explicit exception mapping (`ß` -> `ẞ`).
- **Dependencies:** ICU `uchar.h` (`u_tolower`, `u_toupper`), generated from update script.
- **Integration role:** Encodes deterministic expectations so `keysym.c` can compare libxkbcommon case transforms against Unicode simple mappings with project-specific exceptions.
- **Risks / study notes:** Generated artifact; manual edits should be avoided. Behavior depends on ICU availability/version at test runtime.

### `sources/input/libxkbcommon/test/keysym-case-mapping.h.jinja`
- **Purpose:** Template source for generating `keysym-case-mapping.h`.
- **Important symbols/config:** `upper_exceptions` loop, `code_point_name_constant`/`code_point` filters, emitted switch cases.
- **Dependencies:** Jinja rendering pipeline and script metadata (`script` variable).
- **Integration role:** Single source of truth for test-side case-mapping exceptions; keeps generated header reproducible.
- **Risks / study notes:** Template/schema mismatch with generator inputs would silently skew downstream keysym case tests; regeneration workflow is part of correctness.

### `sources/input/libxkbcommon/test/keysym-unicode.c`
- **Purpose:** Validates Unicode keysym/name/UTF-8/UTF-32 roundtrip consistency over the full Unicode range, parallelized across child processes.
- **Important symbols/config:** Skips on `_WIN32`; uses `XKB_KEYSYM_UNICODE_OFFSET`, `xkb_utf32_to_keysym`, `xkb_keysym_get_name`, `xkb_keysym_from_name`, `xkb_keysym_to_utf8`; process count arg capped to 32 (default 4).
- **Dependencies:** POSIX `fork()/waitpid()`, core keysym APIs, internal `is_surrogate()` helper from `src/keysym.h`.
- **Integration role:** Deep correctness and robustness test for Unicode encoding/decoding and naming logic under large input space.
- **Risks / study notes:** Process-heavy test can be resource-sensitive; relies on POSIX APIs (hence Windows skip). Good reference for canonical vs Unicode-encoded keysym distinctions.

### `sources/input/libxkbcommon/test/keysym.c`
- **Purpose:** Comprehensive keysym API validation: parsing, naming, deprecation metadata, UTF conversions, predicates, iterators, and case mapping.
- **Important symbols/config:** `xkb_keysym_from_name/get_name/to_utf8/to_upper/to_lower`, `xkb_keysym_iterator_*`, explicit modifier keysym table; ICU-gated validation via `HAVE_ICU` and generated helpers.
- **Dependencies:** Public keysym API plus internal helpers (`src/keysym.h`), generated ambiguous-name table (`test/keysym.h`), optional ICU.
- **Integration role:** Primary conformance suite for keysym semantics and backward-compat naming/deprecation behavior.
- **Risks / study notes:** Very broad and assertion-heavy; failures may stem from Unicode-version drift (guarded with warning logic) or alias canonicalization changes. Good anchor for understanding intended canonical/legacy behavior.

### `sources/input/libxkbcommon/test/keysym.h`
- **Purpose:** Generated dataset of ambiguous case-insensitive keysym names used by tests.
- **Important symbols/config:** `struct ambiguous_icase_ks_names_entry`; large static `ambiguous_icase_ks_names[]` mapping names to canonical lower-case keysyms.
- **Dependencies:** Generated by `scripts/update-keysyms-derived-headers.py`; consumed by `keysym.c`.
- **Integration role:** Supplies deterministic fixtures for case-insensitive lookup ambiguity handling.
- **Risks / study notes:** Size and generated nature make manual review difficult; must stay synchronized with keysym database and generation script.

### `sources/input/libxkbcommon/test/keysym.h.jinja`
- **Purpose:** Template for generating `keysym.h` ambiguous-name table.
- **Important symbols/config:** `MAX_AMBIGUOUS_NAMES`, iteration over `ambiguous_case_insensitive_names`, emits stable struct initializer list.
- **Dependencies:** Jinja generator context and derived-name computation script.
- **Integration role:** Maintains reproducible generation path for ambiguity fixtures used in keysym tests.
- **Risks / study notes:** Any change in generation ordering or max-name width affects test expectations; template/script pair should be treated as coupled.

