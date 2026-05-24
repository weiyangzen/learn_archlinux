# Research: sources/base-system/e2fsprogs/po/ka.gmo

Source group: `group-001564-430253c31c99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/po/it.po`

- **Purpose**
  - Italian gettext catalog for `e2fsprogs` user-facing messages (mainly `e2fsck`, plus `misc/*`, `resize/*`, `lib/*`).
  - Maps `msgid` (English source strings) to Italian `msgstr`.

- **Important symbols/configuration**
  - Header metadata shows old translation baseline:
    - `Project-Id-Version: e2fsprogs-1.42.10`
    - `POT-Creation-Date: 2018-08-18`
    - `PO-Revision-Date: 2014-05-31`
  - `Plural-Forms: nplurals=2; plural=(n!=1);`
  - Heavy use of e2fsck placeholder systems:
    - `@`-expansion tokens (`@i`, `@b`, `@S`, etc.) from `message.c`
    - `%` runtime expansions (`%i`, `%b`, `%Iu`, `%Dn`, etc.) from `problem.c`
  - Many `#, fuzzy` entries and some empty translations (`msgstr ""`), indicating incomplete/uncertain localization.

- **Dependencies**
  - GNU gettext toolchain (`msgfmt`, `msgmerge`) and e2fsprogs i18n flow.
  - Tight coupling to source strings referenced by `#:` comments (e.g., `e2fsck/problem.c`).

- **Integration role**
  - Provides localized diagnostics/prompts for filesystem check/repair tools; correctness directly affects operator decisions during recovery and maintenance.

- **Risks**
  - **Staleness drift**: old `PO-Revision-Date` vs newer POT/source.
  - **Placeholder fragility**: incorrect `@`/`%` tokens can break runtime formatting or produce misleading messages.
  - **Quality issues visible in sample**: fuzzy mismatches, untranslated items, and occasional wording errors/typos can degrade clarity in high-stakes fsck workflows.

- **Study notes**
  - Prioritize audit of:
    1. All `fuzzy` and empty `msgstr`.
    2. Messages from `e2fsck/problem.c` using mixed `@`/`%` expansion.
    3. Pluralized operational summaries in `unix.c`.
  - Run `msgfmt --check-format` and placeholder consistency checks before release.

---

## FILE: `sources/base-system/e2fsprogs/po/ka.gmo`

- **Purpose**
  - Compiled GNU MO catalog (binary translation artifact) for Georgian locale (`ka`) used at runtime by gettext/libintl.

- **Important symbols/configuration**
  - Binary contains standard MO structure (magic/offset tables) plus embedded metadata:
    - `Project-Id-Version: e2fsprogs 1.47.2-rc1`
    - `PO-Revision-Date: 2025-03-10`
    - `Language: ka`
    - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Embedded key strings confirm wide coverage of e2fsprogs CLI/status/error text.

- **Dependencies**
  - Generated from a `.po` source by `msgfmt`.
  - Consumed by runtime gettext lookup in e2fsprogs binaries.

- **Integration role**
  - Runtime localization payload; unlike `.po`, this is what shipped binaries actually load for Georgian messages.

- **Risks**
  - Binary artifacts are hard to review in code diffs (low human auditability).
  - Potential source/artifact drift if `.gmo` not regenerated from latest `.po`.
  - Placeholder-format correctness is harder to validate directly in MO form.

- **Study notes**
  - Treat as generated output; review should anchor on corresponding `ka.po` (not shown here) plus reproducible build of `.gmo`.
  - Verify reproducibility and freshness: regenerate with current `msgfmt` and compare checksums/size/headers.


