### `sources/desktop/gtk/po/he.po` (CHUNK `00001/00002`)

**Purpose**
- Hebrew (`he`) gettext catalog for GTK/GDK/GSK/tooling UI and runtime messages.
- Localizes end-user strings, diagnostics, accessibility labels, print dialogs, inspector UI, and CLI tool messages.

**Important symbols / configuration**
- Standard PO header fields are present: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Last-Translator`, `Language`, etc.
- Locale pluralization is explicitly configured:  
  `Plural-Forms: nplurals=4; plural=(n==1 ? 0 : n==2 ? 1 : n>10 && n%10==0 ? 2 : 3)`.
- Heavy use of gettext features:
  - `msgctxt` for disambiguation (`keyboard label`, `accessibility`, `printing option`, etc.).
  - `c-format` and positional placeholders (`%s`, `%d`, `%1$s`, `%2$d`).
  - `msgid_plural`/`msgstr[0..3]`.
  - `#, fuzzy` markers (needs translator review).
  - Obsolete historical entries with `#~`.
- Locale behavior toggles embedded as translatable keys:
  - `calendar:week_start:0`
  - `calendar:MY` / `calendar:YM`
  - `%d` vs `%Id` digit rendering guidance.
- Runtime/env-related strings exposed to users include references like `GDK_DISABLE`, GL/EGL/GLX/Vulkan capability checks.

**Dependencies**
- Depends on GNU gettext PO tooling and GTK build i18n pipeline.
- Coupled to source extraction points across many modules (`gdk/*`, `gtk/*`, `gsk/*`, `tools/*`), shown in `#:` references.
- Must stay synchronized with upstream POT template and code paths.

**Integration role**
- Loaded by GTK localization at runtime for Hebrew locale.
- Impacts:
  - Core app dialogs (file chooser, print, color/font choosers, mount/auth dialogs).
  - Accessibility role/action narration.
  - Developer-facing inspector/tool output.
  - Platform/backend-specific error reporting (X11/Wayland/Win32/macOS/EGL/Vulkan/OpenGL).

**Risks / quality concerns seen in this chunk**
- Multiple `fuzzy` entries indicate unresolved translations.
- Some strings remain untranslated (English `msgstr` equals source) in active entries.
- Potential semantic mistranslations in technical terms (e.g., some `DnD` strings appear contextually off).
- Placeholder safety risk in `c-format` lines if `%` specifiers/order diverge from `msgid`.
- Mixed terminology consistency issues (same concept translated differently across contexts).
- Typos/wording quality issues are visible in some entries; requires linguistic QA.
- Presence of many obsolete entries can confuse maintenance if not periodically cleaned.

**Study notes**
- Run PO validation checks (`msgfmt --check`) focused on:
  - format placeholders,
  - plural completeness,
  - fuzzy/untranslated counts.
- Do targeted review on high-risk domains:
  - accessibility terms,
  - printing options,
  - backend/graphics error messages,
  - CLI help text consistency.
- Compare with chunk `00002/00002` to complete coverage and verify no header/plural drift or duplicated inconsistent translations across later sections.
