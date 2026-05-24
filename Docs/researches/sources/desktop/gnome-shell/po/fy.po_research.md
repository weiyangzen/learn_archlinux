# Research: sources/desktop/gnome-shell/po/fy.po

Source group: `group-010265-10512f34de6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/fy.po` (Frisian)
- **Purpose:** Frisian gettext catalog for GNOME Shell UI, settings schema descriptions, auth/network dialogs, extension tooling, and system actions.
- **Important symbols/config:** Header metadata (`Language: fy`, `Plural-Forms: nplurals=2; plural=(n != 1)`), many `msgctxt` entries (e.g., `search-result`, `button`, `calendar heading`), plural blocks (`msgid_plural` with `msgstr[0/1]`), and source refs across `data/*.xml`, `js/ui/*`, `src/*`, and subprojects.
- **Dependencies:** GNOME Shell i18n pipeline (gettext/msgfmt/msgmerge), runtime string lookups from JS/C code, and schema/desktop metadata generation (`.gschema.xml.in`, `.desktop.in`).
- **Integration role:** Provides localized strings used at runtime in shell UI and helper apps (extensions app/tool, portal helper, status menus, dialogs).
- **Risks:** Many untranslated `msgstr ""` entries, potential terminology inconsistencies, and possible placeholder/format mismatch risk in `%s/%d` or date/time format strings if edits are careless.
- **Study notes:** This file looks newer than `ga.po` and more feature-complete (includes newer screenshots/extensions flows). Validate with `msgfmt --check --statistics` and prioritize untranslated/fuzzy-like gaps before release.

## `sources/desktop/gnome-shell/po/ga.po` (Irish)
- **Purpose:** Irish localization catalog for an older GNOME Shell message template snapshot.
- **Important symbols/config:** `Plural-Forms: nplurals=5` (Irish plural system), legacy extracted reference style (`../...in.h`), frequent `#, fuzzy` markers, and mixed translated/untranslated blocks.
- **Dependencies:** Same gettext toolchain, but tied to an older source/template structure (older JS module names and desktop/schema extraction layout).
- **Integration role:** Supplies Irish UI text for shell components, auth/network/session dialogs, and core actions in that historical code generation format.
- **Risks:** Staleness risk is high (`POT-Creation-Date: 2015-09-30`), fuzzy entries may ship low-confidence translations, and template drift vs modern GNOME Shell can cause missing coverage.
- **Study notes:** Treat as legacy baseline; likely needs `msgmerge` against current POT and focused review of fuzzy/empty strings plus plural/placeholder checks.

## `sources/desktop/gnome-shell/po/gd.po` (Scottish Gaelic)
- **Purpose:** Scottish Gaelic localization for GNOME Shell with partial modern coverage (including screenshots/screencast and extensions UI/tool strings).
- **Important symbols/config:** `Plural-Forms: nplurals=4; ...`, `X-DamnedLies-Scope: partial`, many `#, fuzzy` entries, modern `data/...` refs, and a large `#~` obsolete-message tail.
- **Dependencies:** Gettext pipeline plus GNOME Shell runtime modules (JS UI, C core, extensions app/tool, GSettings schema descriptions).
- **Integration role:** Active translation layer for current-ish shell features, but with partial/legacy residue indicating ongoing migration between versions.
- **Risks:** Partial scope + fuzzy strings can degrade UX quality; untranslated new features (notably screenshot/extension flows) may fall back to English; obsolete blocks increase maintenance noise.
- **Study notes:** Run cleanup pass: verify fuzzy entries, prune/ignore obsolete `#~` safely, and check formatting placeholders/date formats to avoid runtime formatting issues.

