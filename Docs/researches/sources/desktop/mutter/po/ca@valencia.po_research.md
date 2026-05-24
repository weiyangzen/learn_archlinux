# Research: sources/desktop/mutter/po/ca@valencia.po

Source group: `group-011584-d9ef438b46ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/po/bn_IN.po`
- **Purpose:** Bengali (India) localization catalog for Mutter UI strings, keybinding labels, schema descriptions, runtime errors, and CLI/help text.
- **Important symbols/configuration:** Standard PO header with `Language: bn_IN`, `Plural-Forms: nplurals=2; plural=(n != 1)`, and `X-DamnedLies-Scope: partial`; includes `c-format` and `msgctxt` entries (must preserve placeholders/context).
- **Dependencies:** Generated from Mutter source/msgids across `data/*.xml`, `*.gschema.xml.in`, and `src/*`; consumed by gettext (`msgfmt`) at runtime.
- **Integration role:** Provides localized strings for GNOME/Mutter UX across workspace/window actions, Wayland/X11 status/errors, and settings schema documentation.
- **Risks:** Visible quality issues/possible mistranslations (e.g., VT 8/9 lines translated as VT 1, typo-like phrasing in some Wayland strings); large `#~` obsolete block from Metacity era can hide stale assumptions.
- **Study notes:** Compare against current POT for fuzzy/semantic drift; run `msgfmt --check` and targeted terminology review for keybindings, VT numbering, and schema descriptions.

### `sources/desktop/mutter/po/br.po`
- **Purpose:** Breton localization file for an older Mutter snapshot (mostly 2009-era strings and source paths).
- **Important symbols/configuration:** Header points to old Bugzilla URL and old POT timestamp; many entries are empty `msgstr ""` or `#, fuzzy`, indicating incomplete translation coverage.
- **Dependencies:** References legacy code layout (`../src/...`), legacy config stack terms (notably GConf-era messages), and older UI/theme parser message space.
- **Integration role:** If still shipped, it supplies Breton translations; untranslated entries fall back to English.
- **Risks:** High staleness risk versus modern Mutter; incomplete/fuzzy translations can degrade UX consistency and make diagnostics partially untranslated.
- **Study notes:** Prioritize sync with latest POT, clear fuzzy flags after review, and assess whether this catalog is actively maintained or effectively archival.

### `sources/desktop/mutter/po/bs.po`
- **Purpose:** Bosnian localization for Mutter keybindings, schema docs, monitor/compositor messages, and runtime prompts.
- **Important symbols/configuration:** Header `Project-Id-Version: gsettings-desktop-schemas` (mismatch with Mutter content), 2015 metadata, and old `.xml.in.h` extraction style.
- **Dependencies:** Depends on gettext catalogs derived from older Mutter build tooling and source paths (`../data/...`, `../src/...`).
- **Integration role:** Localizes common desktop interactions (workspace/window switching, Wayland VT switching, dialogs, errors).
- **Risks:** Stale/outdated strings; some untranslated English msgstrs remain (`Move to workspace above/below`, `No tab popup`), plus phrasing quality issues in several translated lines.
- **Study notes:** Rebase on current POT, fix untranslated leftovers, and validate terminology consistency for workspace/window/compositor vocabulary.

### `sources/desktop/mutter/po/ca.po`
- **Purpose:** Current Catalan localization for modern Mutter, including core compositor, Wayland/Xwayland controls, and Mutter Development Kit (MDK) UI strings.
- **Important symbols/configuration:** 2026 header dates; modern schema coverage (experimental features, pointer locate modifier, privacy screen, Xwayland grab rules, byte-swapped clients, scaling factor); correct plural rule for Catalan.
- **Dependencies:** Tied to current source tree (`data/...`, `src/...`, `mdk/...`) and gettext pipeline; includes placeholders/tokens like `@XWAYLAND_GRAB_DEFAULT_ACCESS_RULES@`.
- **Integration role:** High-coverage locale likely used for both user-facing shell/window-manager behavior and MDK tooling interfaces.
- **Risks:** Long technical/security strings are translation-sensitive; placeholder tokens and quoted keywords must remain exact to avoid confusion or broken docs.
- **Study notes:** This file is a strong “current baseline” for comparing older locales (e.g., `ca@valencia`, `br`, `bs`) for drift and missing feature coverage.

### `sources/desktop/mutter/po/ca@valencia.po`
- **Purpose:** Valencian Catalan variant localization for Mutter, based on an older (2017) snapshot.
- **Important symbols/configuration:** Uses `Language: ca-valencia`; older schema set and source coverage; includes many obsolete `#~` entries from prior code generations.
- **Dependencies:** Legacy Mutter extraction set (pre-2026 feature surface), gettext tooling, and older source references.
- **Integration role:** Provides regional variant strings where available, but with narrower feature coverage than modern `ca.po`.
- **Risks:** Drift from main Catalan locale; some modern features absent; at least one long experimental-features entry is untranslated (`msgstr ""`), which can force English fallback.
- **Study notes:** Candidate for re-sync from current `ca.po` plus locale-specific lexical adjustments (`este/esta`, etc.) to reduce divergence and untranslated technical text.

### `sources/desktop/mutter/po/cs.po`
- **Purpose:** Current Czech localization for Mutter core, schemas, Wayland/Xwayland controls, and MDK UI.
- **Important symbols/configuration:** 2026 metadata; `Plural-Forms: nplurals=3` (Czech-specific); broad modern feature coverage matching current schema and source layout.
- **Dependencies:** Built from up-to-date Mutter msgids across `data/`, `src/`, and `mdk/`; consumed via gettext at runtime.
- **Integration role:** Full-stack locale integration for both end-user desktop behavior and developer-kit dialogs/menus.
- **Risks:** As with other large catalogs, long technical strings and security-related schema docs are high-risk for subtle mistranslation; minor wording/grammar inconsistencies may remain.
- **Study notes:** Treat as actively maintained; use automated checks plus targeted human review on long schema entries and `c-format` strings to prevent regression.

