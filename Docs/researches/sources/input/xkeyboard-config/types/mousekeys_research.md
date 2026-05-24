# Research: sources/input/xkeyboard-config/types/mousekeys

Source group: `group-022874-9e51571e0d85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/xkeyboard-config/types/README`
- **Purpose:** Defines what the `types` component means in XKB: key type definitions, optional real modifier bindings, and symbolic virtual modifier names.
- **Important symbols/config:** Conceptual only; no concrete type blocks here.
- **Dependencies:** Assumes XKB parser and other keyboard map components consume these type definitions.
- **Integration role:** Serves as orientation for all files under `types/`; explains why later files define `type`, `modifiers`, `map`, `preserve`, and `virtual_modifiers`.
- **Risks:** Minimal, but ambiguity here can lead to misreading behavior in downstream files.
- **Study notes:** Treat this as the semantic contract for the rest of the directory.

### `sources/input/xkeyboard-config/types/basic`
- **Purpose:** Baseline required key types (`ONE_LEVEL`, `TWO_LEVEL`, `ALPHABETIC`) and declares `NumLock` virtual modifier.
- **Important symbols/config:**  
  - `ONE_LEVEL`: always `Level1`.  
  - `TWO_LEVEL`: `Shift` selects `Level2`.  
  - `ALPHABETIC`: `Shift`/`Lock` both map to `Level2` (caps-like behavior).
- **Dependencies:** Mentions `KEYPAD` is defined in `types/numpad`; used as foundational include by aggregate profiles.
- **Integration role:** Core starter type set for most layouts; other files override/extend these semantics.
- **Risks:** Lock/Shift interaction assumptions may not fit all locale/policy expectations.
- **Study notes:** This is the reference baseline before examining overrides like `cancel`/`caps`.

### `sources/input/xkeyboard-config/types/cancel`
- **Purpose:** Overrides `TWO_LEVEL` so `Shift` cancels CapsLock effect while preserving lock state.
- **Important symbols/config:** `override type "TWO_LEVEL"` with `modifiers = Shift + Lock`, `preserve[Lock] = Lock`.
- **Dependencies:** Requires `TWO_LEVEL` from previously included type sets (typically `basic`).
- **Integration role:** Policy module for caps behavior tuning, not a full type set.
- **Risks:** Override order matters; if included unexpectedly, it changes common Shift/Lock behavior globally for matching keys.
- **Study notes:** `preserve` is key: it keeps modifier state while changing selected level.

### `sources/input/xkeyboard-config/types/caps`
- **Purpose:** Provides multiple CapsLock semantics families: `internal`, `internal_nocancel`, `shift`, `shift_nocancel`.
- **Important symbols/config:** Re-defines `ALPHABETIC`, `FOUR_LEVEL_ALPHABETIC`, `FOUR_LEVEL_SEMIALPHABETIC` with different `Shift+Lock` mappings and `preserve` usage.
- **Dependencies:** Uses virtual modifier `LevelThree`; expected to layer on top of existing multi-level types.
- **Integration role:** Central policy switchboard for lock/capitalization behavior variants.
- **Risks:** High behavioral complexity; subtle map differences (`Shift+Lock+LevelThree`) can cause surprising output.
- **Study notes:** Compare variants by answering: does Shift cancel lock? does Lock behave like capitalization or like Shift-lock?

### `sources/input/xkeyboard-config/types/complete`
- **Purpose:** Full aggregate type profile.
- **Important symbols/config:** Includes `basic`, `pc`, `iso9995`, `extra`, `level5`, `numpad`, `mousekeys`.
- **Dependencies:** Directly depends on all listed component files.
- **Integration role:** One-stop include for broad keyboard capability coverage.
- **Risks:** Inclusion order controls override precedence; changing order can alter effective maps.
- **Study notes:** Functionally same include list as `types/default` in provided content.

### `sources/input/xkeyboard-config/types/custom`
- **Purpose:** Sentinel file warning it should never be installed.
- **Important symbols/config:** Comment-only.
- **Dependencies:** None.
- **Integration role:** Packaging/distribution guardrail.
- **Risks:** If installed, indicates distro packaging bug as explicitly noted.
- **Study notes:** Treat as operational QA signal, not runtime config.

### `sources/input/xkeyboard-config/types/default`
- **Purpose:** Default aggregate type profile.
- **Important symbols/config:** Same include chain as `complete`.
- **Dependencies:** `basic`, `pc`, `iso9995`, `extra`, `level5`, `numpad`, `mousekeys`.
- **Integration role:** Default entry point for common deployments.
- **Risks:** Same as `complete`: include precedence sensitivity.
- **Study notes:** In this snapshot, `default` and `complete` are equivalent.

### `sources/input/xkeyboard-config/types/extra`
- **Purpose:** Adds advanced 4-level and special-purpose types beyond ISO 3-level baseline.
- **Important symbols/config:** Defines `FOUR_LEVEL*`, keypad variants, `FOUR_LEVEL_X`, Serbian-specific `SEPARATE_CAPS_AND_SHIFT_ALPHABETIC`, and `FOUR_LEVEL_PLUS_LOCK`.
- **Dependencies:** Uses virtual modifiers `Alt`, `LevelThree`, `LevelFive`, `NumLock`; relies on consumers assigning these types to key symbols.
- **Integration role:** Extends expressiveness for AltGr-heavy, keypad-custom, and locale-specific behaviors.
- **Risks:** Complex modifier combinations (`Shift/Lock/NumLock/LevelThree/LevelFive`) are error-prone and hard to reason about.
- **Study notes:** Distinguish `ALPHABETIC` vs `SEMIALPHABETIC` by how Lock affects LevelThree branches and `preserve` behavior.

### `sources/input/xkeyboard-config/types/iso9995`
- **Purpose:** Implements classic ISO9995 3-level shift model.
- **Important symbols/config:** `THREE_LEVEL` with `Shift + LevelThree`; both `LevelThree` and `Shift+LevelThree` map to `Level3`.
- **Dependencies:** Virtual modifier `LevelThree`.
- **Integration role:** Canonical AltGr/third-level building block used by many layouts.
- **Risks:** Shift does not produce distinct level when combined with LevelThree (intentional but may surprise).
- **Study notes:** Good minimal model before moving to `extra`/`level5`.

### `sources/input/xkeyboard-config/types/level5`
- **Purpose:** Defines 8-level typing systems and lockable level-5 variants.
- **Important symbols/config:** `EIGHT_LEVEL*`, `...WITH_LEVEL5_LOCK`, `EIGHT_LEVEL_BY_CTRL`; heavy mapping matrices across `Shift`, `Lock`, `LevelThree`, `LevelFive`, `NumLock`, optionally `Control`.
- **Dependencies:** Virtual modifiers `LevelThree`, `LevelFive`, `NumLock`; relies on layouts that need >4 levels.
- **Integration role:** Advanced extension for layouts requiring many symbol layers.
- **Risks:** Highest complexity in set; easy to introduce unreachable/conflicting states and user confusion.
- **Study notes:** `NumLock` is repurposed as Level5 lock in specific types; this is powerful but potentially invasive.

### `sources/input/xkeyboard-config/types/mousekeys`
- **Purpose:** Defines a simple `SHIFT+ALT` type, likely for mousekeys/control-style bindings.
- **Important symbols/config:** `type "SHIFT+ALT"` where only `Shift+Alt` selects `Level2`.
- **Dependencies:** Virtual modifier `Alt`.
- **Integration role:** Specialized two-level modifier gate for non-text key behaviors.
- **Risks:** Narrow mapping means many modifier states intentionally collapse to base.
- **Study notes:** Useful as a constrained activation type, not general text typing.

### `sources/input/xkeyboard-config/types/numpad`
- **Purpose:** Numeric keypad type definitions and platform/behavior variants.
- **Important symbols/config:**  
  - `pc`: `KEYPAD` toggles by `NumLock` with Shift inversion behavior.  
  - `mac`: swaps levels 1/2 for keypad semantics.  
  - `microsoft`: preserves Shift explicitly.  
  - `shift3`: overrides `FOUR_LEVEL_MIXED_KEYPAD` for Swiss-German style (`Shift`, `NumLock`, `Ctrl+Alt` independent roles).
- **Dependencies:** `NumLock`, optionally `Alt`; `shift3` depends on existence/usage of `FOUR_LEVEL_MIXED_KEYPAD` from `extra`.
- **Integration role:** Encapsulates keypad-specific policy differences across ecosystems/locales.
- **Risks:** Keypad behavior is highly user-visible; mismatched variant causes navigation/number entry regressions.
- **Study notes:** `shift3` is a targeted override strategy, not a generic keypad default.

### `sources/input/xkeyboard-config/types/pc`
- **Purpose:** PC-oriented extra types for Alt/Super/Control and mixed modifier command layers.
- **Important symbols/config:** `PC_ALT_LEVEL2`, `PC_SUPER_LEVEL2`, `PC_SHIFT_SUPER_LEVEL2`, `PC_CONTROL_LEVEL2`, `PC_CONTROL_SUPER_LEVEL2`, and complex `CTRL+ALT` 5-level type with many `preserve` rules.
- **Dependencies:** Virtual modifiers `Alt`, `LevelThree`, `Super`; interacts with standard modifier states.
- **Integration role:** Provides desktop/OS shortcut-friendly modifier semantics needed for PC-compatible behavior.
- **Risks:** `CTRL+ALT` matrix is intricate; preserve rules are easy to break and can affect shortcut handling.
- **Study notes:** `preserve[...]` entries are critical to keep modifier intent while selecting symbol levels.

