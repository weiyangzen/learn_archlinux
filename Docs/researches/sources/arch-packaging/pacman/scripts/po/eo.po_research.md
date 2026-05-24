# Research: sources/arch-packaging/pacman/scripts/po/eo.po

Source group: `group-000543-bfa848be3b4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/arch-packaging/pacman/scripts/po/eo.po`

- **Purpose**: Esperanto localization catalog for pacman shell scripts (`makepkg.sh.in`, `pacman-key.sh.in`, `repo-add.sh.in`, `pacman-db-upgrade.sh.in`, and `libmakepkg/*`).
- **Important symbols/config**:
  - Standard PO headers plus `Language: eo`.
  - `Plural-Forms: nplurals=2; plural=(n != 1);` (must match all pluralized entries).
  - Extensive `#, sh-printf-format` markers: `%s/%i` placeholders must stay structurally identical.
- **Dependencies**:
  - Gettext PO/MO workflow (`msgid` source from script templates).
  - Upstream script message keys and line references.
  - Transifex-based translation maintenance metadata in header.
- **Integration role**:
  - Provides runtime/user-facing text for script diagnostics, help text, dependency checks, signing, VCS/source retrieval, linting, and packaging stages.
- **Risks**:
  - Multiple untranslated entries (`msgstr ""`) indicate partial coverage.
  - Some wording/typo drift (example: `pkgvr` vs `pkgver`) can reduce clarity.
  - Any placeholder mismatch would break formatted output at runtime.
- **Study notes**:
  - Compare against current POT and run `msgfmt -c` to validate format/plurals.
  - Prioritize untranslated security/verification messages and option help strings first.

## `sources/arch-packaging/pacman/scripts/po/es.po`

- **Purpose**: Main Spanish localization for pacman scripts (same script families as above).
- **Important symbols/config**:
  - `Language: es`.
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`.
  - Rich plural coverage (`msgid_plural` + 3 forms) and many `sh-printf-format` entries.
- **Dependencies**:
  - Gettext parsing/format checks.
  - Script-side stable msgids and placeholder contracts.
  - Ongoing translator updates (header shows recent maintainer activity through 2025).
- **Integration role**:
  - High-coverage locale likely used as a mature reference for script UX wording and option/help consistency.
- **Risks**:
  - A few empty/untranslated entries still present, but coverage is generally high.
  - Formatting consistency risks remain around spacing/alignment in CLI help text.
- **Study notes**:
  - Treat this as baseline quality when reviewing other Spanish variants.
  - Validate with `msgfmt -c` and diff against `es_419.po` for divergence triage.

## `sources/arch-packaging/pacman/scripts/po/es_419.po`

- **Purpose**: Latin American Spanish variant (`es_419`) for pacman scripts.
- **Important symbols/config**:
  - `Language: es_419`.
  - Same 3-form plural rule as `es.po`.
  - Uses many Unicode ellipses (`…`) and variant terminology (`llavero`, etc.).
- **Dependencies**:
  - Same gettext/tooling and upstream msgid contracts.
  - Likely branched historically from `es.po` then independently edited.
- **Integration role**:
  - Regionalized Spanish output for packaging/key/repo workflows.
- **Risks**:
  - Noticeably more untranslated strings (`msgstr ""`) than `es.po`.
  - Apparently incorrect semantic translations in some entries (example: armored-signature error text mapped to unrelated package-removal meaning).
  - Inconsistent option/help formatting and occasional spacing anomalies can hurt CLI readability.
- **Study notes**:
  - High-priority cleanup file: fill empty entries, fix mistranslations, then normalize with `es.po` where regional wording is not needed.
  - Run strict format checks (`msgfmt -c`) after edits to catch placeholder/plural regressions.

