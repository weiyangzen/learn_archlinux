# Research: sources/virtualization-containers/qemu/pc-bios/keymaps/fr-ca

Source group: `group-036548-cca60fd4f523`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/et`
- **Purpose:** Generated QEMU keymap for Amharic (`layout=et`, `model=pc105`) mapping host evdev key events to scancodes/keysyms QEMU expects.
- **Important symbols/config:** Heavy use of Ethiopic Unicode keysyms (`U12xx`, `U13xx`, `UFE6x`), many `VoidSymbol` shift levels, AltGr support on key `0x56`, and explicit modifier table.
- **Dependencies:** Depends on QEMU keymap loader/parser format, evdev key numbering, and XKB-derived symbols used by `qemu-keymap`.
- **Integration role:** Enables correct guest text/input behavior for Amharic users in console/VNC/SPICE paths where QEMU keymaps are applied.
- **Risks:** High chance of missing shifted characters due to many `VoidSymbol` entries; large “no mapping” ranges can drop nonstandard keys; generated file is not safe for manual maintenance.
- **Study notes:** `alt_r` is mapped as `Alt_R`/`Meta_R` here (not only `ISO_Level3_Shift`), and quirks explicitly alias `0xb8` to `ISO_Level3_Shift`/`Mode_switch`.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fi`
- **Purpose:** Finnish keymap (`layout=fi`) for QEMU keyboard translation.
- **Important symbols/config:** Rich AltGr layers (`EuroSign`, `oe/OE`, `ae/AE`, dead keys), `ISO_Level3_Shift` on `alt_r` (`0xb8`), and keypad dual behavior with `numlock`.
- **Dependencies:** Same generated pipeline (`qemu-keymap` + XKB symbols), QEMU keycode mapping, evdev scan positions.
- **Integration role:** Provides locale-correct symbol entry in guests, especially third/fourth-level Nordic and typographic symbols.
- **Risks:** Dead-key-heavy mappings can behave differently across guest OS keyboard settings; wrong guest layout causes severe symbol mismatch.
- **Study notes:** Standardized multimedia/function-key tail and quirks section are nearly identical to other locale files.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fo`
- **Purpose:** Faroese keymap (`layout=fo`) for guest input fidelity.
- **Important symbols/config:** Nordic letters (`æ/ø/å`, `eth`, `thorn`) plus broad AltGr symbol set (fractions, arrows, quote marks, currency variants).
- **Dependencies:** QEMU keymap runtime + XKB-derived keysyms; relies on `ISO_Level3_Shift` semantics for `alt_r`.
- **Integration role:** Supports Faroese typing conventions and extended symbols in VM consoles.
- **Risks:** Dense AltGr/dead-key combinations increase mismatch risk when guest layout differs; many unmapped high evdev codes remain inert.
- **Study notes:** Shares common PC105 baseline and generic evdev multimedia mappings with other files; only locale layers differ materially.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fr`
- **Purpose:** French keymap with `variant=nodeadkeys` (`layout=fr`) for AZERTY behavior in QEMU.
- **Important symbols/config:** AZERTY remaps (`q` key emits `a`, etc.), French accented base symbols, extensive AltGr symbols; includes some `dead_*` entries despite nodeadkeys variant metadata.
- **Dependencies:** QEMU keymap parser and XKB variant resolution during generation.
- **Integration role:** Ensures French users get expected AZERTY output in guest text/terminal environments.
- **Risks:** Potential confusion between “nodeadkeys” naming and presence of dead-key symbols in non-primary levels; wrong guest locale causes large letter-position errors.
- **Study notes:** Verify behavior empirically for dead-key expectations in this variant; quirks keep `0xb8` aliases (`Alt_R`, `ISO_Level3_Shift`, `Mode_switch`).

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fr-be`
- **Purpose:** Belgian layout keymap (`layout=be`) used as `fr-be` in QEMU keymap set.
- **Important symbols/config:** Belgian AZERTY-style mapping, accent/diacritic dead keys, AltGr punctuation/currency layers.
- **Dependencies:** Same generated keymap toolchain and QEMU keycode/keysym handling.
- **Integration role:** Locale-specific guest typing for Belgian users; avoids French/US layout mismatches.
- **Risks:** Similar-looking but different French-family layouts (`fr`, `fr-be`, `fr-ch`, `fr-ca`) are easy to misconfigure; dead-key handling may vary by guest.
- **Study notes:** Good comparison target against `fr` and `fr-ch` to isolate regional symbol/position differences.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fr-ca`
- **Purpose:** Canadian French keymap (`layout=ca`, `variant=fr`) for QEMU.
- **Important symbols/config:** Mostly QWERTY letter positions with French accents/symbols on punctuation and AltGr layers (`eacute`, dead accents, guillemets on `< >` key).
- **Dependencies:** XKB Canadian-French variant data at generation time; QEMU keymap runtime at use time.
- **Integration role:** Supports fr-CA typing norms, especially in mixed English/French environments.
- **Risks:** Can be mistaken for European French layouts; punctuation/dead-key positions differ significantly and can break command-line workflows.
- **Study notes:** Distinct from AZERTY family; this file is a useful reference for regional keyboard UX differences inside VMs.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/fr-ch`
- **Purpose:** Swiss French keymap (`layout=ch`, `variant=fr`) for VM keyboard translation.
- **Important symbols/config:** Swiss-specific symbol distribution, `z/y` swap behavior relative to QWERTY, accented vowels and dead-key access via punctuation cluster.
- **Dependencies:** QEMU keymap parser and XKB Swiss-French definitions.
- **Integration role:** Corrects host-to-guest key semantics for francophone Swiss setups.
- **Risks:** High confusion risk with `fr`/`fr-be`; small positional differences can produce frequent typing errors in shells/editors.
- **Study notes:** Confirm `alt_r`-driven Level3 behavior during tests since many symbols live there.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/hr`
- **Purpose:** Croatian keymap (`layout=hr`) for QEMU guests.
- **Important symbols/config:** QWERTZ-style letter swap (`y`/`z`), Croatian/Slavic diacritics (`č`, `ć`, `ž`, `š`, `đ` via mapped symbols), extensive dead-key layers.
- **Dependencies:** Generated from XKB Croatian layout; consumed by QEMU input stack.
- **Integration role:** Enables proper Balkan Latin text entry in guest OSes and installers.
- **Risks:** Many advanced symbols are AltGr/dead-key dependent; wrong guest layout gives severe punctuation and diacritic corruption.
- **Study notes:** Includes rich quote/guillemet mappings useful for typography-heavy locales.

### `sources/virtualization-containers/qemu/pc-bios/keymaps/hu`
- **Purpose:** Hungarian keymap (`layout=hu`) for QEMU.
- **Important symbols/config:** Hungarian accented letters (`á é í ó ö ő ú ü ű`) across number row and letter area, QWERTZ swap, deep AltGr dead-key support.
- **Dependencies:** XKB Hungarian layout data and QEMU keymap ingestion.
- **Integration role:** Provides accurate Hungarian text input in VMs, including double-acute workflow.
- **Risks:** Dense locale-specific remapping (especially number row) can break expected shortcuts/CLI input if guest layout is mismatched.
- **Study notes:** Compare with `hr` for shared Central European patterns (QWERTZ + diacritics) but different accent placement and symbol layers.

