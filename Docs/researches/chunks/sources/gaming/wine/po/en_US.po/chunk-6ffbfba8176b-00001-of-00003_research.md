## `sources/gaming/wine/po/en_US.po` (chunk 1/3) — Research Notes

### Purpose
- GNU gettext `.po` catalog for Wine’s `en_US` locale.
- Provides user-facing strings for many Wine components (DLL UIs, control panels, installers, error text), even when English text often matches `msgid`.
- Acts as a localization routing layer from source resources (`.rc`, `.mc`, etc.) to runtime UI text.

### Important symbols / configuration patterns
- Header metadata: `Project-Id-Version`, bug URL, `Language: en_US`, UTF-8 charset.
- Core PO fields:
- `msgid` = source string key.
- `msgstr` = localized output (here mostly identical English).
- `msgctxt` used for disambiguation (e.g., `"hotkey"`, `"Online Certificate Status Protocol"`).
- Source mapping comments (`#: dlls/...rc:line`) tie each entry to concrete resource files.
- Placeholder/format conventions:
- C-style (`%s`, `%d`) and Windows format inserts (`%1!d!`, `%2!lu!`).
- UI accelerator markers (`&File`, `&Open`) and escaped text/newlines.
- Mixed resource origins in this chunk: `.rc` dialogs/menus, `.mc` message-compiler error tables (notably large `kernelbase/winerror.mc` blocks).

### Dependencies
- Wine resource/message files (`dlls/*/*.rc`, `dlls/*/*.mc`, `programs/*/*.rc`, `include/common.ver`).
- Gettext PO tooling in Wine’s i18n pipeline.
- Runtime consumers across many subsystems: `comdlg32`, `cryptui/crypt32`, `msi`, `wininet`, `shell32`, `joy.cpl`, `setupapi`, `ole*`, `mshtml`, etc.

### Integration role
- Centralized text surface for broad OS-compat UI behavior in Wine.
- Ensures consistent wording for shared commands (`OK`, `Cancel`, `Help`) and long-form workflows (MSI actions, certificate import/export wizards, printer/network dialogs).
- Supports semantic compatibility with Windows UX, including legacy wording and message IDs expected by apps/users.

### Risks / maintenance concerns
- Placeholder drift risk: `msgstr` must preserve placeholder count/order/types exactly.
- Accelerator conflicts: `&` markers can collide within same dialog context.
- Context-sensitive strings can regress if `msgctxt` is dropped/changed.
- Error-text catalogs (`winerror.mc`, `mferror.mc`, `msxml.mc`) are high-volume and easy to desync from source updates.
- This is a partial chunk ending mid-entry (`"Performance Meters" -> "Pe"`), so completeness/consistency checks require chunks 2/3 and 3/3.

### Study notes
- Chunk coverage is broad and cross-cutting: shell/common dialogs, crypto/cert stores, installers, multimedia, joystick/input, accessibility roles/states, Win32 error corpus.
- `en_US` catalog in Wine is not trivial “no-op English”; it still encodes critical UI semantics (accelerators, contexts, format contracts).
- Follow-up review should focus on:
- format-string integrity checks,
- accelerator uniqueness per dialog,
- and any non-ASCII or escaped-sequence correctness (e.g., `µs`, `\n`, embedded URLs).
