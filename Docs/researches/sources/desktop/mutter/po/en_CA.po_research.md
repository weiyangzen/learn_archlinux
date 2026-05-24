# Research: sources/desktop/mutter/po/en_CA.po

Source group: `group-011588-76b91904d10b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/po/el.po`

**Purpose**
- Greek (`el`) gettext catalog for Mutter UI, CLI, keybinding labels, schema descriptions, Wayland/Xwayland settings, and MDK (Mutter Development Kit) strings.
- Acts as localization data only; no executable logic.

**Important symbols / configuration**
- Header metadata is current-era Mutter-oriented:
  - `POT-Creation-Date: 2026-02-28`
  - `PO-Revision-Date: 2026-03-09`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Project-Style: gnome`
- Contains `msgctxt` usage (e.g., monitor-vendor formatting context), plus many `c-format` entries requiring placeholder integrity (`%s`, `%d`, `%i`, `%g`, etc.).
- Includes active entries and a large `#~` obsolete-history block from older Metacity-era strings.

**Dependencies**
- GNU gettext toolchain and Mutter’s i18n extraction/merge flow.
- Tight coupling to source msgids from:
  - keybinding XML (`data/50-mutter-*.xml`)
  - GSettings schema templates (`org.gnome.mutter*.gschema.xml.in`)
  - runtime C/UI files under `src/`, `mdk/`.

**Integration role**
- Loaded at runtime when locale is Greek to render translated menus, preferences, diagnostics, and help text.
- Mirrors both compositor/runtime features (Wayland/Xwayland/security knobs) and user-facing shell/window-management actions.

**Risks**
- Placeholder or accelerator mistakes can break UX or formatting (`%` specifiers, `_` mnemonics).
- Terminology drift across old/new subsystems (Metacity legacy vs modern Mutter/Wayland terms).
- Obsolete entries may create maintenance noise if not pruned or clearly separated during review.

**Study notes**
- Prioritize checks for `c-format` parity and mnemonic collisions in high-frequency actions (switch/move workspace/window).
- Review security-sensitive descriptions (Xwayland grabs, byteswapped clients, extension disabling) for precise wording.
- Track how schema-description translations evolve with new experimental feature keywords.

---

## `sources/desktop/mutter/po/en_CA.po`

**Purpose**
- Canadian English (`en_CA`) translation catalog for older **Metacity** strings, retained in Mutter source tree as legacy localization content.
- Mostly “localized English variant” (e.g., colour/dialogue) rather than cross-language translation.

**Important symbols / configuration**
- Header is dated and legacy:
  - `Project-Id-Version: metacity`
  - `POT-Creation-Date: 2007-08-15`
  - `PO-Revision-Date: 2005-07-18`
- Massive coverage of historical Metacity modules (`theme-parser`, `prefs`, `session`, `theme-viewer`, `GConf` schema help).
- Many `c-format` and keybinding-description strings; frequent escaped markup (`&lt;Ctrl&gt;`), and mnemonics (`_Close`, etc.).

**Dependencies**
- gettext runtime/build tooling.
- References old Metacity-era source and config systems (notably GConf paths and theme parser diagnostics).

**Integration role**
- Provides locale-specific wording for legacy/compatibility message domains and historical components.
- Useful for archival consistency and downstream environments still exposing these strings.

**Risks**
- High staleness risk: dates and references indicate mismatch with modern Mutter internals (GSettings/Wayland era).
- Potential confusion if mixed with current Mutter catalogs during QA (same concepts, different generation of msgids).
- Large repetitive keybinding docs increase review burden and chance of unnoticed placeholder/mnemonic issues.

**Study notes**
- Treat as legacy baseline; verify whether build still installs/uses this domain in current targets.
- If modernization is planned, map high-value strings first (errors, keybindings, schema help) and validate format specifiers.
- Consider separating “actively maintained” vs “historical” locale assets to reduce translator churn.

