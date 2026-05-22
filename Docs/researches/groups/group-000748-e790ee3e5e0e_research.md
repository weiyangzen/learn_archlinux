# Group Research: group-000748-e790ee3e5e0e

- Scope: Bash Traditional Chinese localization catalog under `sources/base-system/bash/po`.
- Files processed: 1
- Group summary:
  - The group contains one PO localization asset (`zh_TW`) that localizes Bash diagnostics, builtin help text, and signal/builtin vocabulary.
  - The catalog is structurally healthy (`msgfmt -cv` passes) but has translation drift versus latest POT (`69 fuzzy`, `10 untranslated`).
  - Integration impact is user-visible across parser/runtime/builtins paths whenever `zh_TW` locale is active.
- Per-file research docs written:
  - Docs/researches/sources/base-system/bash/po/zh_TW.po_research.md
