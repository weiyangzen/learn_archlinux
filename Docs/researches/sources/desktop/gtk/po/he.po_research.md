# Research: sources/desktop/gtk/po/he.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/po/he.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/po/he.po/chunk-dbabc0fdcfa5-00001-of-00002_research.md` |
| 2 | 262144-320782 | `Docs/researches/chunks/sources/desktop/gtk/po/he.po/chunk-dbabc0fdcfa5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dbabc0fdcfa5-00001-of-00002`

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

### Chunk 2: `chunk-dbabc0fdcfa5-00002-of-00002`

### CHUNK Notes: [sources/desktop/gtk/po/he.po](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/po/he.po)

- **Purpose**
  - This chunk is a Hebrew gettext catalog segment for GTK/GTK-related components, dominated by **obsolete entries** (`#~`) plus old translator comments and a few `fuzzy` marks.
  - Content covers historical UI text and diagnostics: file chooser, inspector/CSS tools, printing, input methods, keyboard labels, paper sizes, and many `gdk-pixbuf` image loader errors.

- **Important symbols / configuration patterns**
  - `msgid` / `msgstr`: source string to translation mapping.
  - `msgctxt`: disambiguation context (examples: `input method menu`, `paper size`, `switch`, `keyboard label`).
  - `msgid_plural` + indexed `msgstr[n]`: plural handling.
  - `#~`: obsolete/deactivated messages (typically not used in runtime catalogs).
  - `#, fuzzy`: translation quality flag (but here often attached to obsolete entries).
  - Placeholder-heavy strings (`%s`, `%d`, `%u`, `%ld`, `%p`, `%%`) require strict format preservation.

- **Dependencies**
  - GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) semantics.
  - Upstream GTK/GDK/gdk-pixbuf message IDs and contexts.
  - Runtime locale loading depends on compiled `.mo` outputs from non-obsolete entries.

- **Integration role**
  - Acts as locale data, not executable logic.
  - This specific chunk looks mainly archival/back-compat history; many strings are retained as old translations for removed/renamed upstream messages.
  - Provides terminology consistency if old msgids reappear during merges or backports.

- **Risks**
  - **Format-specifier mismatch risk** if obsolete entries are reactivated without validation.
  - Mixed-language/stale translations exist (some `msgstr` still English), indicating potential quality drift.
  - Obsolete/fuzzy density can hide genuinely missing active translations during review.
  - Domain-specific UI terms (e.g., GTK inspector/CSS/debug labels) may be outdated relative to modern GTK wording.

- **Study notes**
  - For correctness audits, separate active vs obsolete entries first (`msgattrib --no-obsolete` / `--only-obsolete` workflow).
  - Re-validate placeholders and plural rules with `msgfmt --check-format --check-header`.
  - If modernization is needed, prioritize active entries and treat this chunk as translation memory/history rather than current UX surface.
