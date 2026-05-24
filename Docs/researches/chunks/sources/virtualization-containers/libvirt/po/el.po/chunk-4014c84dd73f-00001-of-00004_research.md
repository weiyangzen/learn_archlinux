## `sources/virtualization-containers/libvirt/po/el.po` (chunk `00001/00004`)

### Purpose
- Greek localization catalog (`.po`) for libvirt user-facing text.
- Maps English `msgid` strings to Greek `msgstr` for CLI help, status output, and error messages across libvirt tools/daemons.

### Important symbols/configuration
- Header metadata defines translation behavior and provenance:
  - `Language: el`
  - `Plural-Forms: nplurals=2; plural=n != 1;`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2026-02-01`
  - `X-Generator: Weblate 5.15.2`
- Frequent flags:
  - `#, c-format` indicates positional printf tokens like `%1$s`, `%2$d` must be preserved exactly.
  - `#, fuzzy` marks potentially outdated/approximate translations needing review.
- Many entries currently have empty `msgstr ""` (untranslated), while some are translated to Greek.

### Dependencies
- GNU gettext toolchain (`xgettext`/`msgfmt`) and libvirt i18n build flow.
- Upstream POT synchronization and translation platform workflow (Weblate/Fedora translation team).
- Runtime locale environment (`LANG`/`LC_MESSAGES`) to activate this catalog.

### Integration role
- Compiled into locale `.mo` artifacts and loaded by libvirt components (e.g., `virsh`, libvirt daemons/utilities) for Greek output.
- Covers broad subsystem text visible in this chunk: command usage/help, networking, storage, migration, CPU/NUMA, auth/TLS, device operations, and failure diagnostics.

### Risks
- Placeholder mismatch risk in `c-format` entries (`%1$s` order/type errors can break formatting or produce wrong diagnostics).
- `fuzzy` and empty `msgstr` reduce localization quality and can leave mixed Greek/English UX.
- Whitespace/newline-sensitive help text blocks can be malformed if translators alter layout.
- Chunk is truncated mid-entry (`"Miss...`), so completeness/consistency cannot be fully validated from this segment alone.

### Study notes
- Prioritize QA on:
  - all `#, c-format` entries,
  - all `#, fuzzy` entries,
  - long multi-line help blocks and option tables.
- Cross-check pluralized messages against Greek plural rules from header.
- In later chunks, verify file-level consistency (duplicate msgids, untranslated critical errors, and final syntax validity for `msgfmt`).
