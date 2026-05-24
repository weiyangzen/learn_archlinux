# Research: sources/virtualization-containers/qemu/pc-bios/keymaps/en-us

Source group: `group-036547-2349841beed3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/ar`
- **Purpose**: Generated QEMU keymap for Arabic (`layout=ar`, `model=pc105`) translating host evdev/QKeyCode events to Arabic/XKB keysyms.
- **Important symbols/config**: Strong Arabic coverage (`Arabic_*` letters/diacritics), plus RTL/bidi control code points (`U200E/U200F`, `U061C`, `U2066..U2069`, `U202A..U202C`) and presentation forms (`UFEF*`).
- **Dependencies**: `qemu-keymap` generation pipeline, Linux evdev scancodes, QEMU `QKeyCode` mapping layer, XKB keysym names.
- **Integration role**: Used by QEMU pc-bios keyboard translation so guest input matches Arabic physical/logical layout, including AltGr layers.
- **Risks**: High complexity of bidi/control characters can cause unexpected text behavior; many evdev slots are intentionally unmapped (`NoSymbol`), which may surprise on uncommon media/OEM keys.
- **Study notes**: `Alt_R` is mapped to `ISO_Level3_Shift` (`0xb8`), and quirks explicitly alias `Alt_R/ISO_Level3_Shift/Mode_switch` to same scancode.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/bepo`
- **Purpose**: Generated mapping for French Dvorak/BÉPO (`layout=fr`, `variant=dvorak`).
- **Important symbols/config**: Letter rearrangement vs AZERTY/QWERTY; rich AltGr layer (`ae/oe`, `EuroSign`, guillemets, `nobreakspace`), plus dead keys and `ISO_Level3_Latch` on key `0x09`.
- **Dependencies**: Same QEMU evdev/QKeyCode/XKB pipeline as other keymaps.
- **Integration role**: Enables accurate BÉPO typing in guests from host key events.
- **Risks**: Nonstandard positions and latch behavior can break assumptions in guest installers/TTY shortcuts; Japanese/media sections remain mostly generic/unmapped.
- **Study notes**: `alt_r` is explicitly `Alt_R` (with `Meta_R` on Shift), unlike layouts that map it directly to `ISO_Level3_Shift`.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/cz`
- **Purpose**: Generated Czech keymap (`layout=cz`) for QEMU.
- **Important symbols/config**: Czech diacritics on number row (`ě š č ř ž ý á í é`), heavy dead-key matrix, and QWERTZ-style `y/z` swap (`y` key outputs `z`, `z` key outputs `y`).
- **Dependencies**: evdev scancodes + XKB keysyms + QEMU keyboard translation.
- **Integration role**: Preserves Czech-specific text entry in guest OSes, including AltGr symbolic/diacritic layers.
- **Risks**: Dead-key dense layout can confuse non-Czech contexts; several symbols duplicated across keys and handled via quirks.
- **Study notes**: `alt_r` is `ISO_Level3_Shift`; keypad and multimedia blocks follow common generated template.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/da`
- **Purpose**: Generated Danish keymap (`layout=dk`) for QEMU.
- **Important symbols/config**: Danish letters (`æ`, `ø`, `å`) and extensive AltGr/dead-key access to Nordic/Latin symbols.
- **Dependencies**: Standard qemu-keymap + evdev/QKeyCode/XKB stack.
- **Integration role**: Ensures Danish keyboard semantics in guest firmware/OS.
- **Risks**: Dead-key behavior can differ across guest apps/terminal stacks; symbol-rich AltGr layer increases mismatch risk if guest expects US layout.
- **Study notes**: Numeric keypad decimal path uses `KP_Separator` when NumLock is active (not always `KP_Decimal`), relevant for locale-sensitive numeric input testing.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/de`
- **Purpose**: Generated German keymap with `variant=nodeadkeys`.
- **Important symbols/config**: QWERTZ swap, umlaut keys (`ä ö ü`), `ß` on minus key, and broad AltGr typography/symbol set.
- **Dependencies**: Same evdev-to-XKB-to-QEMU mapping chain.
- **Integration role**: Provides German input without compose-dead behavior for primary accent keys.
- **Risks**: Despite `nodeadkeys`, some accent-style symbols still appear as direct keysyms; users may still perceive composition differences across guest stacks.
- **Study notes**: Includes modern Unicode alternatives like `U1E9E` (capital sharp S) and `U017F` in AltGr layer.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/de-ch`
- **Purpose**: Generated Swiss German keymap (`layout=ch`).
- **Important symbols/config**: Swiss-specific punctuation/accents and `y/z` swap; no dedicated `ß`, with mixed German/French-influenced symbol placement.
- **Dependencies**: QEMU keymap generator output over evdev/QKeyCode/XKB.
- **Integration role**: Matches Swiss German physical keyboards for guest input fidelity.
- **Risks**: Regional punctuation and dead-key placement diverge from `de`; easy to misconfigure in multilingual environments.
- **Study notes**: AltGr layer heavily used for brackets/braces/special symbols, so `Alt_R` (`ISO_Level3_Shift`) correctness is critical.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/en-gb`
- **Purpose**: Generated UK English keymap (`layout=gb`).
- **Important symbols/config**: UK-specific placements (`£` on `3`, `@` on apostrophe key shift, `#/~` on backslash key), plus sizable AltGr symbol layer.
- **Dependencies**: Same generated-keymap infrastructure and QEMU input translation.
- **Integration role**: Keeps UK physical key behavior consistent in guests.
- **Risks**: UK-vs-US punctuation differences commonly cause credential/shell typo issues in headless guest setup.
- **Study notes**: `alt_r` includes `ISO_Level3_Shift` and `Multi_key` on Shift, a notable compose-related addition versus simpler layouts.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/en-us`
- **Purpose**: Baseline US English keymap (`layout=us`) for QEMU.
- **Important symbols/config**: Mostly 2-level ASCII mappings (base + Shift), minimal AltGr usage on main typing cluster.
- **Dependencies**: evdev scancodes, QEMU `QKeyCode`, XKB keysyms, generated by `qemu-keymap`.
- **Integration role**: Default/lowest-friction mapping for many guest environments and fallback expectations.
- **Risks**: Non-US host keyboards mapped as US will misplace punctuation and national characters; high-number evdev/media keys are mostly unmapped.
- **Study notes**: `alt_r` maps to `Alt_R`/`Meta_R` (not forced `ISO_Level3_Shift`), making this file simpler than most locale variants.

### FILE: `sources/virtualization-containers/qemu/pc-bios/keymaps/es`
- **Purpose**: Generated Spanish keymap (`layout=es`).
- **Important symbols/config**: Spanish essentials (`ñ`, `ç`, ordinal signs, inverted punctuation), dead accent keys, and AltGr access to braces/backslash/tilde.
- **Dependencies**: Standard qemu-keymap-generated evdev→QKeyCode→keysym workflow.
- **Integration role**: Required for accurate Spanish input in guest consoles/installers/desktops.
- **Risks**: Dead-key and punctuation inversion can break command-line entry if guest layout mismatches; symbol-heavy AltGr dependence.
- **Study notes**: Similar extended multimedia/unmapped tail as other files; functional differences are concentrated in alphanumeric and punctuation scancodes plus AltGr layers.

