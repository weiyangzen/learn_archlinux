# Research: sources/desktop/gnome-shell/po/ca@valencia.po

Source group: `group-010254-4696ec852333`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/ca.po`

- **Purpose**: Primary Catalan (`ca`) localization catalog for GNOME Shell and related subprojects (core shell UI, GDM/login, quick settings, screenshots, extensions app/tool, gvc).
- **Important symbols/configuration**:
  - Header is current-ish: `POT-Creation-Date: 2026-01-26`, `PO-Revision-Date: 2026-04-03`.
  - `Language: ca`, `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Heavy use of `msgctxt`, `msgid_plural/msgstr[0/1]`, and format flags (`javascript-format`, `c-format`, `no-c-format`).
  - Includes translator comments and some obsolete strings (`#~`) at end.
- **Dependencies**: GNU gettext pipeline (`xgettext/msgmerge/msgfmt`), GNOME Shell source msgids from XML schemas, JS UI modules, C sources, and subprojects (`extensions-app`, `extensions-tool`, `gvc`).
- **Integration role**: Acts as a near-complete locale pack for modern GNOME Shell UX; likely the main Catalan runtime translation loaded via gettext domain(s).
- **Risks**:
  - Very large surface area means high drift risk when upstream msgids change.
  - Search keyword translations (semicolon lists) can affect discoverability quality.
  - Placeholder/format correctness must remain strict for `%s/%d` and plural entries.
- **Study notes**:
  - Good baseline file for current GNOME terminology and feature coverage (includes newer screen-time/break flows, power profiles, quick settings, extensions tool strings).
  - Useful reference point when auditing other Catalan variants for staleness.

---

## `sources/desktop/gnome-shell/po/ca@valencia.po`

- **Purpose**: Valencian Catalan variant (`ca-valencia`) localization for GNOME Shell.
- **Important symbols/configuration**:
  - Clearly older snapshot: `POT-Creation-Date: 2017-09-10`, `PO-Revision-Date: 2017-08-23`.
  - Old bug-report URL (legacy Bugzilla path), `Language: ca-valencia`, same 2-form plural rule.
  - Contains many strings tied to older GNOME Shell structure (older module paths/features).
- **Dependencies**: Same gettext/GNOME extraction chain, but aligned to an older source tree schema/msgid set.
- **Integration role**: Regional language variant catalog; provides Valencian wording where available.
- **Risks**:
  - High compatibility drift with modern GNOME Shell templates.
  - Missing newer features/strings likely causes fallback to source language at runtime.
  - Merge/update effort may be large due API/UI evolution since 2017.
- **Study notes**:
  - Treat as legacy locale needing msgmerge refresh against current POT.
  - Compare term choices vs `ca.po` to preserve dialect differences while modernizing coverage.

---

## `sources/desktop/gnome-shell/po/ckb.po`

- **Purpose**: Kurdish Sorani (`ckb`) localization for GNOME Shell.
- **Important symbols/configuration**:
  - Snapshot era: `POT-Creation-Date: 2020-01-13`, `PO-Revision-Date: 2020-03-28`.
  - Metadata still has placeholder bug-contact (`FULL NAME <EMAIL@ADDRESS>`), suggesting incomplete maintenance.
  - Many `msgstr ""` untranslated entries mixed with translated core UI strings.
- **Dependencies**: Same gettext + GNOME Shell msgid sources; includes shell core, status/network/auth dialogs, extension tooling strings.
- **Integration role**: Partial locale coverage; provides Sorani UI where translated and falls back elsewhere.
- **Risks**:
  - Incomplete translation coverage leads inconsistent mixed-language UX.
  - Older POT alignment + many untranslated strings implies stale catalog.
  - Format-sensitive entries (`%s`, `%d`, plurals) need validation during update.
- **Study notes**:
  - Prioritize high-frequency/security-critical flows (auth, network, power/session dialogs) for completion first.
  - Run strict gettext QA (`msgfmt --check-format`, untranslated/plural audits) before shipping updates.

