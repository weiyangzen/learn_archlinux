# Research: sources/base-system/gawk/po/es.gmo

Source group: `group-002147-3f781f5634ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/po/es.gmo`

- **Purpose**: Compiled GNU gettext catalog (machine object) for Spanish (`es`) gawk messages; runtime artifact consumed by `libintl/gettext`.
- **Important symbols/config**: Encodes translated strings plus catalog header values (e.g., `Project-Id-Version: gawk 5.3.66`, `Language: es`, `Plural-Forms: nplurals=2; plural=(n != 1);`, UTF-8).
- **Dependencies**: Generated from `es.po` via `msgfmt`; used by gawk when locale is Spanish and NLS is enabled.
- **Integration role**: Build/install output for localization. Not source-edited; deployed as binary catalog (typically renamed/installed as `.mo` in locale paths).
- **Risks**: Binary is hard to review in diffs, can drift from `es.po`, and format-placeholder mismatches (`%s`, `%d`, `%.*s`, etc.) can break runtime messages.
- **Study notes**: Treat as derived artifact. Validate with `msgfmt -c es.po` and inspect with `msgunfmt es.gmo` when auditing.

### `sources/base-system/gawk/po/es.po`

- **Purpose**: Primary Spanish translation source for gawk UI/errors/help/debugger strings (`msgid`/`msgstr` pairs).
- **Important symbols/config**:  
  - Header metadata: `Project-Id-Version: gawk 5.3.66`, `POT-Creation-Date: 2026-02-22`, `PO-Revision-Date: 2026-02-18`, `Language: es`, UTF-8.  
  - Plural rule: `nplurals=2; plural=(n != 1);`.  
  - Many `#, c-format` entries with strict placeholder compatibility requirements.  
  - Source references (`#: file:line`) map strings to gawk C/Yacc sources.
- **Dependencies**: gettext toolchain (`xgettext/msgmerge/msgfmt`), upstream gawk msgids, translator workflow.
- **Integration role**: Canonical editable localization file; compiled into `es.gmo` for runtime.
- **Risks**:  
  - Placeholder/order mistakes can cause runtime formatting errors.  
  - Translation quality/typo regressions in user-facing help (examples visible in snippet: `--incluide`, `returnX`, spelling inconsistencies).  
  - PO revision date predates POT creation date, suggesting potential merge lag or metadata inconsistency.
- **Study notes**: Focus review on `c-format` entries, option/help text fidelity, and obsolete `#~` entries cleanup policy; run `msgfmt -cv` in CI to catch formatting/plural issues early.

