# Research: sources/desktop/gtk/po/be@latin.po

Source group: `group-010632-ae6441800098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/po/be@latin.po`

**Purpose**
- Belarusian (Latin script, `be@latin`) gettext catalog for GTK/GDK UI and runtime messages.
- Provides localized strings for core widgets, dialogs, file chooser, printing, input methods, icon/theme tooling, and backend-specific status/errors.

**Important symbols / configuration**
- Header metadata defines locale behavior:
  - `Language: be@latin`
  - `Plural-Forms: nplurals=3; ...` (critical for `msgid_plural` selection).
  - `Content-Type: text/plain; charset=utf-8`.
- Many entries are `c-format` and must preserve placeholders (`%s`, `%d`, positional `%1$s`).
- Context-sensitive keys via `msgctxt` (e.g., `"keyboard label"`, `"Stock label"`, `"paper size"`), so same English word can map differently by UI context.
- Special control tokens that must remain exact-format:
  - `calendar:MY`, `calendar:week_start:1`
  - `default:mm`, `default:LTR`
  - Format tokens like `%Y`, `%d %%`.

**Dependencies**
- Runtime i18n pipeline: GTK/GDK source msgids + gettext/libintl loader + locale environment selection.
- Uses source references across many modules (`gdk/*`, `gtk/*`, `modules/printbackends/*`, `tests/*`), indicating one catalog feeds multiple GTK subsystems.
- Plural logic depends on gettext `ngettext` behavior and header formula correctness.

**Integration role**
- Acts as a shared localization layer for desktop UX consistency in Belarusian Latin across toolkit-level dialogs and messages.
- Affects both end-user UI strings and operational diagnostics (print/auth/theme/cache/tool errors).

**Risks**
- Catalog appears old (`POT-Creation-Date: 2010`, older PO revision) and partially incomplete:
  - Several `#, fuzzy` entries.
  - Multiple empty `msgstr ""` translations.
- Placeholder/control-token corruption risk in format strings and special directive strings can cause broken UI text or runtime formatting issues.
- Terminology drift/inconsistency across large surface area (printing, auth, accessibility, keyboard labels).
- Contains many obsolete `#~` historical strings, which can add maintenance noise.

**Study notes**
- Prioritize validation with `msgfmt --check --check-format`.
- Triage by severity:
  1. Empty/fuzzy `c-format` messages.
  2. Control-token entries (`calendar:*`, `default:*`, `%` formats).
  3. Security/operations messages (authentication, process termination, printing errors).
- Consider a refresh/merge pass against current GTK POT to reduce stale/obsolete content and improve coverage.

