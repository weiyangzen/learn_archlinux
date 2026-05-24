# Research: sources/base-system/e2fsprogs/po/ms.gmo

Source group: `group-001565-f90baf8121ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/ka.po`

### Purpose
Georgian (`ka`) gettext catalog for e2fsprogs user-facing messages (mostly `e2fsck`, plus `misc/*`, `resize/*`, and library error text).

### Important symbols / configuration
- PO header metadata:
  - `Project-Id-Version: e2fsprogs 1.47.2-rc1`
  - `POT-Creation-Date: 2024-11-29`
  - `PO-Revision-Date: 2025-03-10`
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Critical translator guidance at top:
  - `@` token expansion system (`@i`, `@b`, etc.) used by `e2fsck/message.c`.
  - custom `%` expansions for `problem.c` (not plain `printf` semantics).
  - explicit warning not to use positional `%1`-style formatting for these messages.

### Dependencies
- Bound to many source locations (`e2fsck/*.c`, `misc/*.c`, `resize/*.c`, `lib/*`).
- Runtime behavior depends on gettext loading and `e2fsck`’s internal token-expansion logic.

### Integration role
Provides Georgian localization for filesystem check/create/repair flows, including high-impact warnings, prompts, and error diagnostics. This is part of the operator UX/safety layer.

### Risks
- Many entries remain untranslated (`msgstr ""`), so users will see mixed Georgian/English output.
- High risk of format-token breakage if `%...` or `@...` placeholders are mistranslated, removed, or reordered.
- Messages include action verbs (`Fix`, `Clear`, `Abort`, etc.); inconsistent translation here can affect operator decisions.

### Study notes
- Treat `problem.c` strings as special-case i18n due to dual expansion.
- Validate with `msgfmt --check-format` and targeted runtime tests for `e2fsck` interactive prompts.
- Prioritize untranslated safety-critical entries first (journal recovery, corruption, abort/continue prompts).

---

## FILE: `sources/base-system/e2fsprogs/po/ms.gmo`

### Purpose
Compiled GNU MO catalog for Malay (`ms`) translations, generated from PO source for runtime gettext lookup.

### Important symbols / configuration
- Binary catalog (non-human-editable); dump shows embedded header fields:
  - `Project-Id-Version: e2fsprogs 1.47.2-rc1`
  - `PO-Revision-Date: 2025-05-18`
  - `Language: ms`
  - `Plural-Forms: nplurals=1; plural=0;`
- Contains NUL-separated msgid/msgstr pairs, including `@` tokens and `%` format patterns.

### Dependencies
- Loaded by gettext/libintl when locale is Malay.
- Functionally depends on matching source msgids from e2fsprogs code and on upstream PO correctness.

### Integration role
Runtime artifact shipped to users; directly controls Malay CLI text for e2fsprogs tools without requiring PO parsing at runtime.

### Risks
- Binary format is hard to review in diffs; subtle translation/placeholder errors are not obvious from raw bytes.
- Potential drift if source PO changes but GMO is not regenerated.
- Placeholder integrity (`%`, `@`) issues can still cause malformed output at runtime.

### Study notes
- Review/edit the corresponding `ms.po`, not `ms.gmo`.
- Regenerate with `msgfmt` and verify with format checks before release.
- Keep GMO regeneration deterministic in build/release pipeline to avoid stale localization artifacts.

