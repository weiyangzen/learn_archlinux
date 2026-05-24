# Research: sources/base-system/sudo/plugins/sudoers/po/eu.mo

Source group: `group-008337-63ad2f75a1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/sudo/plugins/sudoers/po/eo.po](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/eo.po)
- **Purpose:** Editable Esperanto localization catalog for `sudoers` and related components (`sudoers`, `logsrvd`, `sendlog`, `cvtsudoers`, `sudoreplay`, auth backends, etc.).
- **Important symbols/config:** Standard PO header fields (`Project-Id-Version: sudoers 1.9.17rc1`, `POT-Creation-Date: 2025-06-08`, `PO-Revision-Date: 2025-06-11`, `Plural-Forms: nplurals=2; plural=(n != 1);`), extensive `msgid`/`msgstr` map, many `c-format` entries with placeholders like `%s`, `%d`, `%u`, `%p`, `%h`, `%m`.
- **Dependencies:** GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and runtime `libintl` loading.
- **Integration role:** Source-of-truth Esperanto text used to build locale binaries; directly affects user-facing auth prompts, policy denials, logging, TLS/relay/server error reporting.
- **Risks:** Placeholder or format mismatches can break runtime messages; translation quality drift in security-sensitive prompts can confuse users; a few visible wording inconsistencies/typos suggest review is still needed.
- **Study notes:** Run `msgfmt --check-format --statistics eo.po`; diff against current POT; prioritize validation of auth/policy/logging strings and `%` placeholder fidelity.

## [sources/base-system/sudo/plugins/sudoers/po/es.mo](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/es.mo)
- **Purpose:** Compiled Spanish gettext catalog consumed at runtime.
- **Important symbols/config:** Binary MO structure (string tables + metadata) embeds headers indicating `sudoers 1.8.15rc3` and `PO-Revision-Date: 2016-05-08`; contains translated prompt/error strings.
- **Dependencies:** Generated from PO via `msgfmt`; loaded by gettext at execution time.
- **Integration role:** Runtime locale payload for Spanish users; no editing should be done directly in this binary.
- **Risks:** Version is much older than modern sudoers strings, so missing keys likely fall back to English; stale phrasing and historical msgids can diverge from current behavior.
- **Study notes:** Treat as derived artifact; regenerate from updated `es.po` after translation refresh and run catalog completeness checks.

## [sources/base-system/sudo/plugins/sudoers/po/es.po](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/es.po)
- **Purpose:** Editable Spanish translation source for sudoers plugin messages.
- **Important symbols/config:** Header shows older baseline (`1.8.15rc3`, POT date 2015-10-24); includes plural handling (`nplurals=2; plural=(n != 1);`) and many `c-format` strings.
- **Dependencies:** gettext PO workflow and upstream sudoers POT extraction.
- **Integration role:** Upstream translation source that should produce `es.mo`; controls localization for auth, parsing, defaults, visudo, sudoreplay, LDAP, etc.
- **Risks:** Many `msgstr ""` entries indicate incomplete translation; old source references and legacy messages imply substantial drift from current sudo versions.
- **Study notes:** Run `msgmerge` with current POT, then fill untranslated entries; validate `%` placeholders and plural entries before rebuilding `es.mo`.

## [sources/base-system/sudo/plugins/sudoers/po/eu.mo](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/eu.mo)
- **Purpose:** Compiled Basque runtime translation catalog.
- **Important symbols/config:** Embedded metadata points to very old baseline (`sudoers-1.8.2-rc2`, 2011); binary includes a limited historical string set.
- **Dependencies:** gettext runtime loading; produced from `eu.po` with `msgfmt`.
- **Integration role:** Runtime localization asset for Basque locale.
- **Risks:** High staleness relative to current sudoers; large translation gaps expected; binary inspection is inherently limited for QA beyond metadata/string extraction.
- **Study notes:** Prefer auditing `eu.po` and regenerating; compare coverage against current POT to quantify missing modern features/messages.

## [sources/base-system/sudo/plugins/sudoers/po/eu.po](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/eu.po)
- **Purpose:** Editable Basque PO catalog for sudoers localization.
- **Important symbols/config:** Very old headers (`2011`, `1.8.2-rc2`), many untranslated `msgstr ""`, plural rule `nplurals=2; plural=(n != 1);`; includes many security/auth/policy strings.
- **Dependencies:** gettext translation pipeline; alignment with evolving sudoers POT.
- **Integration role:** Source for generating `eu.mo`; governs Basque UX for prompts, errors, policy outcomes, and admin tooling output.
- **Risks:** Significant incompleteness and age; possible terminology inconsistency; empty `Language:` header field suggests metadata hygiene issues.
- **Study notes:** Update headers, merge with latest POT, then prioritize translating high-impact domains (auth prompts, denial messages, visudo safety warnings) and run format checks.

## [sources/base-system/sudo/plugins/sudoers/po/fa.mo](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/plugins/sudoers/po/fa.mo)
- **Purpose:** Compiled Persian runtime catalog.
- **Important symbols/config:** Metadata is recent (`sudoers 1.9.17rc1`, `PO-Revision-Date: 2025-07-05`), but the catalog appears intentionally small/minimal (core prompts/errors only).
- **Dependencies:** gettext runtime and `msgfmt` build step from corresponding PO source.
- **Integration role:** Provides Persian translations for a narrow subset of critical sudoers strings at runtime.
- **Risks:** Partial coverage means frequent English fallback; despite freshness, limited key count can create mixed-language UX.
- **Study notes:** Locate the corresponding `fa.po` and evaluate translation scope; expand coverage for policy/logging/visudo/logsrvd strings while preserving placeholder correctness (`%s`, `%u`, `%p`).

