# Research: sources/desktop/mutter/po/pa.po

Source group: `group-011608-59eaa823f8c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/po/pa.po`

- **Purpose**: Punjabi (`pa`) gettext catalog for Mutter UI/UX strings, covering keybinding labels, GSettings schema descriptions, runtime notifications, CLI help, and X11/Wayland error messages.
- **Important symbols/configuration**:
  - PO header metadata: `POT-Creation-Date: 2025-03-11`, `PO-Revision-Date: 2025-03-14`, `Language: pa`, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Source mapping via `#:` points to `data/*.xml`, `data/*.gschema.xml.in`, and `src/*` C files.
  - Uses `msgctxt` for disambiguation (monitor name formatting), and `#, c-format` for format-string safety.
  - Contains a very large `#~` obsolete block (legacy Metacity-era strings).
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, PO merge/update flow).
  - Mutter source templates (`.xml`, `.gschema.xml.in`, C string literals) that generate/update msgids.
  - Runtime locale loading in GNOME/Mutter.
- **Integration role**:
  - Localizes visible desktop behavior text: workspace/window actions, system controls, experimental feature descriptions, Xwayland security-related settings, monitor/device labels, and compositor/X11 diagnostics.
- **Risks**:
  - Translation drift vs upstream template changes (notably long experimental-feature text is easy to desync).
  - Placeholder/format risks in `c-format` entries if `%s/%d` ordering changes.
  - Obsolete `#~` volume increases maintenance noise and review difficulty.
  - Potential terminology inconsistency across old/new entries due to long maintenance history.
- **Study notes**:
  - Prioritize diffing active entries against current POT before touching obsolete content.
  - Validate `%` placeholders and `msgctxt` entries with `msgfmt --check`.
  - Review newly added feature keywords (e.g., Xwayland scaling-related options) for completeness in Punjabi catalog.

## FILE: `sources/desktop/mutter/po/pl.po`

- **Purpose**: Polish (`pl`) gettext catalog for Mutter, including core compositor strings plus Mutter Development Kit (MDK) UI strings.
- **Important symbols/configuration**:
  - Header metadata: `POT-Creation-Date: 2026-02-28`, `PO-Revision-Date: 2026-03-03`, `Language: pl`, 3-form Polish plural rule (`nplurals=3 ...`).
  - Broad coverage across:
    - Core Mutter keybindings/settings/errors (`data/*`, `src/*`).
    - MDK components (`mdk/*.c`, `mdk/*.ui`) such as launcher editor and monitor tooling.
  - Includes `msgctxt` and `c-format` entries similar to other locales.
  - Obsolete section `#~` is present but much smaller than in `pa.po`.
- **Dependencies**:
  - gettext localization pipeline.
  - Mutter and MDK source templates/strings.
  - GNOME runtime locale selection.
- **Integration role**:
  - Provides Polish text for both end-user compositor behavior and developer-facing MDK UI, indicating this locale tracks a newer/expanded string domain.
- **Risks**:
  - High churn area: schema/help text for Wayland/Xwayland options and experimental features can change frequently.
  - Inconsistency risk where upstream added new capabilities (e.g., extra scaling/config keys) and other locales may lag.
  - As with all `c-format` entries, incorrect placeholder handling can break runtime formatting.
- **Study notes**:
  - This file looks relatively up-to-date against a 2026 POT; use it as a reference baseline when auditing other locales.
  - Cross-check MDK string presence/absence across locales to identify untranslated feature surfaces.
  - Keep an eye on removed CLI/help strings now in `#~` to confirm intentional deprecation vs accidental drop.

