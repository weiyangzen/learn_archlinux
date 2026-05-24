# Research: sources/input/libxkbcommon/test/data/keycodes/aliases-xkbcommon

Source group: `group-022774-70705dcac277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/test/data/keycodes/aliases`
- **Purpose:** Defines phonetic letter aliases (`<LatX>`) onto physical row/column key names for three layouts: `qwerty`, `azerty`, `qwertz`.
- **Important symbols/config:** `xkb_keycodes` blocks by name; `alias <Lat*> = <AD*/AC*/AB*>` mappings capture letter-position differences (notably A/Q/Z/W/Y swaps).
- **Dependencies:** Assumes canonical physical key identifiers (`AD01`, `AC01`, etc.) exist in the including keycode set.
- **Integration role:** Test fixture for alias resolution across layout variants while preserving shared symbolic “Latin letter” references.
- **Risks:** Missing aliases for some letters per layout (e.g., AZERTY lacks `LatM` on bottom row and instead maps `LatM` to `AC10`) can reveal assumptions in consumers expecting full 26-key symmetry.
- **Study notes:** Good file to compare logical letter abstraction vs physical position abstraction in XKB keycodes.

### `sources/input/libxkbcommon/test/data/keycodes/aliases-xkbcommon`
- **Purpose:** Same logical test as `aliases`, but maps to Linux input-style names (`<Q>`, `<SEMICOLON>`, etc.) instead of XKB position names.
- **Important symbols/config:** Layout blocks `qwerty/azerty/qwertz`; AZERTY-specific `alias <LatM> = <SEMICOLON>`.
- **Dependencies:** Depends on a keycode set exposing kernel-style names (`Q`, `A`, `SEMICOLON`, etc.), likely paired with `evdev-xkbcommon`.
- **Integration role:** Verifies alias behavior in libxkbcommon-native naming conventions.
- **Risks:** Mixed naming ecosystems (XKB physical names vs evdev names) can cause unresolved symbols if included with wrong base map.
- **Study notes:** Useful to understand portability layer between “classic XKB” and “xkbcommon test” naming.

### `sources/input/libxkbcommon/test/data/keycodes/empty`
- **Purpose:** Minimal valid keycodes block with only range metadata.
- **Important symbols/config:** `minimum=8`, `maximum=255`; no key definitions, aliases, or indicators.
- **Dependencies:** None beyond parser support for empty keycode maps.
- **Integration role:** Baseline/negative-space fixture for parser and merge behavior when map has only bounds.
- **Risks:** Consumers assuming at least one key symbol may fail.
- **Study notes:** Handy for testing defaults, fallback handling, and diagnostic quality.

### `sources/input/libxkbcommon/test/data/keycodes/evdev`
- **Purpose:** Large compatibility mapping from evdev-related semantics to XFree86-like keycode namespace.
- **Important symbols/config:**  
  - Range: `minimum=8`, `maximum=255`.  
  - Core aliases (`AC12->BKSL`, `MENU->COMP`, `ALGR->RALT`, `KPPT->I129`).  
  - Large extended `I###` keys for multimedia/system keys.  
  - Fake virtual keys: `LVL3`, `MDSW`, `ALT`, `META`, `SUPR`, `HYPR`.  
  - Indicators 1–11 with lock/status names.
- **Dependencies:** Implicitly aligned with Linux input key definitions and XKB consumers expecting traditional aliases.
- **Integration role:** Primary stress fixture for broad key namespace coverage and alias compatibility.
- **Risks:** Numeric collisions and historical compatibility aliases (`MENU/COMP`, Japanese/Korean remaps) can create ambiguity; comments indicate known conflicts (`PROG4` vs `AB11`).
- **Study notes:** Central file for understanding “real-world messy” keycode interoperability.

### `sources/input/libxkbcommon/test/data/keycodes/evdev-xkbcommon`
- **Purpose:** Evdev-like map in raw Linux keycode naming, plus compatibility aliases back to traditional XKB names.
- **Important symbols/config:**  
  - Direct definitions `<NAME> = number` starting at `<ESC>=1`.  
  - Indicators defined as hex indexes (`0x01`..`0x0b`).  
  - Extensive alias bridge (`AE01->1`, `AD01->Q`, `FK01->F1`, `I120->MACRO`, etc.).  
  - Fake virtual keycodes (`LVL3`, `MDSW`, `ALT`, `META`, `SUPR`, `HYPR`).
- **Dependencies:** Matches Linux input-event naming; designed to be consumed by tests expecting both naming schemes.
- **Integration role:** Translation hub proving that legacy XKB symbolic names can be layered atop kernel-style base definitions.
- **Risks:** Alias chains can hide source-of-truth conflicts; off-by-one confusion possible because this file uses low-numbered raw keycodes while other maps often use +8-offset style.
- **Study notes:** Best comparison target against `evdev` to study naming-model differences.

### `sources/input/libxkbcommon/test/data/keycodes/high`
- **Purpose:** Boundary/overflow-oriented fixture with very large keycode values.
- **Important symbols/config:** `<A> = 0xffff`, `<B> = 0xfffffffe`.
- **Dependencies:** Parser and internal integer handling for keycode storage.
- **Integration role:** Validates behavior near extreme unsigned ranges.
- **Risks:** Potential overflow/sign issues in code paths assuming 8/16-bit or signed integer ranges.
- **Study notes:** Likely paired with error/warning expectation tests.

### `sources/input/libxkbcommon/test/data/keycodes/merge_modes`
- **Purpose:** Auto-generated matrix for merge semantics (`default`, `augment`, `override`, `replace`) across keys, aliases, and indicators.
- **Important symbols/config:**  
  - Base variants: `base-default/base-augment/base-override/base-replace`.  
  - Update variants: `update-*` with unchanged/changed/new cases annotated in comments.  
  - Covers key definitions, alias changes, indicator index/name changes.
- **Dependencies:** Generated by `scripts/update-merge-modes-tests.py`; depends on parser merge-mode semantics.
- **Integration role:** Canonical regression fixture for conflict resolution rules during includes/merges.
- **Risks:** Manual edits will drift from generator; comments encode expected semantic outcomes and should remain in sync with tests.
- **Study notes:** High-value file for understanding precedence and “free vs occupied indicator slot” behavior.

### `sources/input/libxkbcommon/test/data/keycodes/recursive`
- **Purpose:** Recursive include test cases (self-include and mutual recursion).
- **Important symbols/config:**  
  - `foo` includes `"recursive"` (self-reference through default section).  
  - `bar` includes `recursive(baz)` and `baz` includes `recursive(bar)` (cycle).
- **Dependencies:** Include resolver and recursion detection logic.
- **Integration role:** Ensures compiler detects/handles include cycles safely.
- **Risks:** Without robust recursion guards, compilation could loop indefinitely or blow stack.
- **Study notes:** Compact but critical for include-graph validation.

### `sources/input/libxkbcommon/test/data/keycodes/xfree86`
- **Purpose:** Traditional XFree86 keycode definitions with multiple compatibility sections (`xfree86`, `basic`, `102`, `thinkpadz60`).
- **Important symbols/config:**  
  - `default xkb_keycodes "xfree86"` includes `xfree86(basic)` then overrides `<BKSL>`, `<LSGT>`.  
  - `basic` contains dense legacy key mappings, internet key ranges (`Ixx`), Solaris aliases, fake modifier keys, indicators, ABNT2 alias.  
  - Variant sections (`102`, `thinkpadz60`) include base and override device-specific codes.
- **Dependencies:** Legacy X server/XFree86 conventions; include mechanism; downstream geometry/symbol maps expecting these names.
- **Integration role:** Legacy compatibility fixture and baseline for alternative device profiles.
- **Risks:** Intentional duplicate redefinitions (noted warnings) and many aliases make conflict handling subtle; historical non-standard `Ixx/Kxx` ranges are fragile.
- **Study notes:** Core reference for old-school XKB keycode ecosystems and vendor-specific deviations.

