# Research: sources/input/librime/include/X11/keysymdef.h

Source group: `group-022696-1eec4c4cc942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/librime/include/X11/keysym.h`

- **Purpose**
  - Thin convenience wrapper that selects a default set of X11 keysym categories, then includes [`keysymdef.h`](sources/input/librime/include/X11/keysymdef.h)-style definitions.
  - Acts as the “default bundle” entrypoint for consumers that want broad keyboard symbol coverage without manually toggling categories.

- **Important symbols/configuration**
  - Defines feature gates before inclusion, including: `XK_MISCELLANY`, `XK_XKB_KEYS`, `XK_LATIN1/2/3/4/8/9`, `XK_CAUCASUS`, `XK_GREEK`, `XK_KATAKANA`, `XK_ARABIC`, `XK_CYRILLIC`, `XK_HEBREW`, `XK_THAI`, `XK_KOREAN`, `XK_ARMENIAN`, `XK_GEORGIAN`, `XK_VIETNAMESE`, `XK_CURRENCY`, `XK_MATHEMATICAL`, `XK_BRAILLE`.
  - Then `#include <X11/keysymdef.h>`.

- **Dependencies**
  - Hard dependency on `X11/keysymdef.h`.
  - Pure preprocessor header; no runtime linkage.

- **Integration role**
  - Central inclusion point for code paths that map key events to symbolic constants (IME/input handling, keymap translation, keybinding logic).

- **Risks**
  - Macro namespace pollution (`XK_*` is global and large).
  - Build behavior changes if another include path provides a different `keysymdef.h`.
  - Including this wrapper when only a subset is needed can increase compile surface and potential macro conflicts.

- **Study notes**
  - If you need minimal symbol sets, include `keysymdef.h` directly with targeted `XK_*` gates instead of this default-all wrapper.


## FILE: `sources/input/librime/include/X11/keysymdef.h`

- **Purpose**
  - Canonical X11 keysym macro catalog (`XK_* -> integer code`) spanning control keys, modifiers, layout switching, and many script/locale blocks.
  - Documents Unicode correspondence policy and legacy/deprecated aliases.

- **Important symbols/configuration**
  - Base symbol: `XK_VoidSymbol`.
  - Content is segmented behind `#ifdef` gates (`XK_MISCELLANY`, `XK_XKB_KEYS`, `XK_LATIN*`, `XK_ARABIC`, `XK_CYRILLIC`, etc.).
  - Contains many intentional aliases/deprecated names (same numeric code, multiple macros), e.g. compatibility spellings/legacy names.
  - Unicode-extension rule documented: keysym values can be `0x01000000 + Unicode code point` (range `0x01000100..0x0110ffff` reserved for Unicode chars).

- **Dependencies**
  - Standalone preprocessor data header; no C functions.
  - Upstream comments reference external tooling (`makekeys.c`, `XStringToKeysym`, `XKeysymToString`) that parse/consume this definition style.

- **Integration role**
  - Provides stable symbolic constants used throughout key event interpretation and keyboard layout logic.
  - Supports multilingual and IME-related flows by exposing script-specific and composition/dead-key symbols.
  - Serves as compatibility bridge between legacy keysym ranges and Unicode-based mappings.

- **Risks**
  - Alias-heavy design can create ambiguity in reverse mapping (one value, many names).
  - Deprecated names may persist in old code; cleanup can break compatibility if done naively.
  - Massive macro surface can collide with other headers and complicate debugging.
  - Mixed legacy + Unicode extension ranges require careful normalization in consumers.

- **Study notes**
  - Read top comment first: it defines parsing patterns, Unicode policy, and maintenance expectations.
  - For audits, review by gate/section rather than scanning linearly.
  - When implementing lookup or serialization, prefer canonical names and keep deprecated aliases as input compatibility only.

