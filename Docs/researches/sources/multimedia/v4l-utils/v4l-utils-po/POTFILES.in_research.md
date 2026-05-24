# Research: sources/multimedia/v4l-utils/v4l-utils-po/POTFILES.in

Source group: `group-026340-77fed318f44b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/v4l-utils-po/LINGUAS`
- **Purpose:** Declares enabled translation locales for this PO domain.
- **Important symbols/config:** `ca`, `de`, `fr`, `pt_BR`, `uk`, `ka`.
- **Dependencies:** Consumed by gettext/PO build tooling (via Meson gettext flow).
- **Integration role:** Controls which language catalogs are built/installed for `v4l-utils`.
- **Risks:** If a listed locale lacks a maintained `.po`, builds may still pass but runtime coverage will be partial (English fallback).

## `sources/multimedia/v4l-utils/v4l-utils-po/POTFILES.in`
- **Purpose:** Source-of-truth list of C files scanned for translatable strings.
- **Important symbols/config:** Paths under `utils/keytable`, `utils/ir-ctl`, `utils/dvb/*`.
- **Dependencies:** Used by gettext extraction (`xgettext` pipeline).
- **Integration role:** Defines the message universe for `.pot` and downstream `.po` updates.
- **Risks:** Drift risk: new/renamed source files with translatable strings won’t be extracted unless added here.

## `sources/multimedia/v4l-utils/v4l-utils-po/ca.po`
- **Purpose:** Catalan catalog for CLI text in keytable/IR/DVB tools.
- **Important symbols/config:** `Language: ca`; `Plural-Forms: nplurals=2; plural=(n != 1)`; `POT-Creation-Date: 2026-05-19`; `PO-Revision-Date: 2018-02-27`.
- **Dependencies:** Must track msgids from files listed in `POTFILES.in`; format placeholders (`%s`, `%d`, `%llx`) must stay consistent.
- **Integration role:** Runtime localization of help/errors/status output.
- **Risks:** Many empty `msgstr` and `#, fuzzy` entries indicate stale/incomplete coverage against current POT; likely mixed Catalan/English output.

## `sources/multimedia/v4l-utils/v4l-utils-po/de.po`
- **Purpose:** German translation catalog for the same command-line utilities.
- **Important symbols/config:** `Language: de`; `Plural-Forms: nplurals=2; plural=n != 1`; `POT-Creation-Date: 2026-05-19`; `PO-Revision-Date: 2019-11-23`.
- **Dependencies:** Same msgid/format-string coupling to upstream C sources.
- **Integration role:** Provides high-coverage localized diagnostics/help for German users.
- **Risks:** Better coverage than `ca`/`fr`, but still has `fuzzy`/missing entries; stale revision vs current POT can hide semantic drift in newer options/messages.

## `sources/multimedia/v4l-utils/v4l-utils-po/fr.po`
- **Purpose:** French translation catalog.
- **Important symbols/config:** `Language: fr`; `Plural-Forms: nplurals=2; plural=(n > 1)`; `POT-Creation-Date: 2026-05-19`; `PO-Revision-Date: 2015-11-25`.
- **Dependencies:** Same gettext msgid extraction set from `POTFILES.in`.
- **Integration role:** Enables French UI text where translations exist.
- **Risks:** Heavily outdated and sparse (many empty/fuzzy entries), so substantial fallback to English is expected; increased maintenance burden for translators.

## `sources/multimedia/v4l-utils/v4l-utils-po/ka.po`
- **Purpose:** Georgian translation catalog (newer than other non-German catalogs).
- **Important symbols/config:** `Language: ka`; `PO-Revision-Date: 2025-12-10`; `Plural-Forms: nplurals=2; plural=(n != 1)`; `X-Generator: Poedit 3.8`.
- **Dependencies:** Same msgid/format-placeholder consistency requirements.
- **Integration role:** Adds modern Georgian coverage across IR/DVB tooling messages.
- **Risks:** Still contains untranslated entries; header `Language-Team: Georgian <(nothing)` looks malformed metadata-wise; format-string fidelity should be validated.

## `sources/multimedia/v4l-utils/v4l-utils-po/meson.build`
- **Purpose:** Hooks PO subsystem into Meson build.
- **Important symbols/config:** `i18n.gettext('v4l-utils', args : i18n_gettext_arguments)`.
- **Dependencies:** Meson `i18n` module and externally defined `i18n_gettext_arguments`.
- **Integration role:** Registers gettext domain `v4l-utils` and drives catalog processing/install.
- **Risks:** Domain/args mismatch with upstream expectations can break localization generation or installation silently if not CI-checked.

## Study Notes
- Priority audit targets: `fr.po`, `ca.po` (staleness/incompleteness), then `ka.po` metadata cleanup.
- Safe validation pass: run gettext checks (`msgfmt --check`) and fuzzy/untranslated counts per locale before merging locale updates.


