# Research: sources/desktop/systemsettings/po/ku/systemsettings.po

Source group: `group-017601-5769694ca13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/systemsettings/po/ku/systemsettings.po`

**Purpose**
- Kurdish (`ku`) gettext catalog for KDE `systemsettings`/`Info Center` UI strings.
- Maps source `msgid` text (from C++/QML/UI files) to localized `msgstr` values used at runtime.

**Important Symbols / Configuration**
- Header metadata:
  - `Project-Id-Version: systemsettings`
  - `POT-Creation-Date: 2026-04-25`
  - `PO-Revision-Date: 2008-12-23` (very old compared to POT date)
  - `Language: ku`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Translator identity contexts:
  - `msgctxt "NAME OF TRANSLATORS"` / `"EMAIL OF TRANSLATORS"`.
- Many entries are currently untranslated (`msgstr ""`), and several are marked `#, fuzzy`.
- Contains obsolete historical strings prefixed with `#~` (kept for reference, not active in normal use).

**Dependencies**
- Standard gettext PO tooling and merge workflow (`msgid`/`msgstr`, fuzzy markers, plural handling).
- KDE i18n pipeline (`kde-format`, source references like `app/main.cpp`, `app/qml/*.qml`, `runner/*.cpp`).
- Runtime depends on KDE localization loading this catalog for `ku`.

**Integration Role**
- Provides localized text for:
  - App identity (“System Settings”, “Info Center”),
  - Module/page actions (“Apply Settings”, “Back”, “Show menu”),
  - Runner/search descriptions and module metadata.
- Source references tie translation units directly to UI and command-line/module-loading surfaces.

**Risks**
- High untranslated volume causes mixed-language UX (fallback to English).
- `fuzzy` translations may be semantically outdated after source-string changes.
- Very old `PO-Revision-Date` suggests maintenance gap and terminology drift risk.
- Potential inconsistency between related terms (“System Settings” vs “System Information” vs “Info Center”).

**Study Notes**
- Prioritize non-empty translations for high-visibility strings in `app/main.cpp`, `ModuleView.cpp`, and QML navigation labels.
- Review and confirm all `fuzzy` entries, especially changed prompt/action strings.
- Decide whether to prune or archive obsolete `#~` blocks during translation maintenance workflow.

