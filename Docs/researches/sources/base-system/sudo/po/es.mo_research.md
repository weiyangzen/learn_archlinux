# Research: sources/base-system/sudo/po/es.mo

Source group: `group-008384-b222f036c351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/po/de.mo`
- **Purpose:** Compiled German gettext catalog for `sudo` runtime messages.
- **Important symbols/configuration:** Embedded gettext header shows `Project-Id-Version: sudo 1.9.18b1`, `Language: de`, plural rule `nplurals=2; plural=(n != 1);`.
- **Dependencies:** Generated from `de.po` via gettext tooling (`msgfmt`); consumed by libc/gettext at runtime based on locale.
- **Integration role:** Provides localized CLI/help/error text for many sudo subsystems (policy, plugins, SELinux/AppArmor, sudoedit, intercept, exec paths).
- **Risks:** Binary artifact is not reviewer-friendly; drift can happen if `de.po` changes without regenerating `.mo`.
- **Study notes:** String set appears aligned with modern sudo branches (includes intercept/policy/approval/audit paths and no-new-privileges messaging).

### `sources/base-system/sudo/po/de.po`
- **Purpose:** Source German translation catalog for sudo.
- **Important symbols/configuration:** Header metadata is current (`POT-Creation-Date: 2025-10-05`, `PO-Revision-Date: 2025-10-08`), with broad source references across `src/*` and `lib/util/*`.
- **Dependencies:** Upstream POT templates; gettext toolchain for compile to `de.mo`.
- **Integration role:** Canonical editable localization source for German; drives final runtime catalog.
- **Risks:** Large surface area means placeholder/format-specifier integrity (`%s`, `%d`, `%zu`) must be preserved; any mismatch can break runtime formatting.
- **Study notes:** Coverage is extensive and modern (intercept, seccomp, plugin lifecycle, SELinux/AppArmor, sudoedit guardrails).

### `sources/base-system/sudo/po/eo.mo`
- **Purpose:** Compiled Esperanto gettext catalog for sudo.
- **Important symbols/configuration:** Header indicates `Project-Id-Version: sudo 1.9.17rc1`, `Language: eo`, plural rule `nplurals=2; plural=(n != 1);`.
- **Dependencies:** Built from `eo.po`; loaded by gettext at runtime.
- **Integration role:** Runtime localization for Esperanto users.
- **Risks:** As compiled binary, hard to diff/audit; version lag vs newer locale files may leave untranslated/newer msgids to fallback English.
- **Study notes:** Message inventory includes modern sudo paths (intercept, policy plugins, seccomp), suggesting relatively recent synchronization.

### `sources/base-system/sudo/po/eo.po`
- **Purpose:** Editable Esperanto translation source for sudo.
- **Important symbols/configuration:** `POT-Creation-Date: 2025-06-08`, revision `2025-06-11`; rich source references across current modules.
- **Dependencies:** gettext POT + `msgfmt` pipeline.
- **Integration role:** Authoritative source for `eo.mo`.
- **Risks:** Some wording/consistency issues are visible (terminology variance, occasional awkward grammar); format placeholders must remain exact.
- **Study notes:** Good breadth of coverage; likely maintainable, but QA pass for linguistic consistency would help.

### `sources/base-system/sudo/po/es.mo`
- **Purpose:** Compiled Spanish gettext catalog for sudo.
- **Important symbols/configuration:** Header shows old baseline: `Project-Id-Version: sudo 1.8.26b1`, revision `2019-02-25`, plural rule `nplurals=1; plural=0;`.
- **Dependencies:** Built from legacy `es.po`.
- **Integration role:** Runtime Spanish localization.
- **Risks:** Strongly stale against modern sudo (missing many newer msgids and concepts), so significant fallback-to-English risk.
- **Study notes:** Embedded strings reflect older plugin/loading model and older CLI text style.

### `sources/base-system/sudo/po/es.po`
- **Purpose:** Spanish translation source file.
- **Important symbols/configuration:** Very old template (`POT-Creation-Date: 2018-10-29`), includes obsolete entries and some untranslated `msgstr ""` items.
- **Dependencies:** gettext POT/tooling.
- **Integration role:** Source for `es.mo`; currently legacy coverage only.
- **Risks:** High regression risk for user-facing localization completeness on newer sudo versions; possible terminology drift and outdated messages.
- **Study notes:** Needs rebase to current POT and translation refresh before relying on full modern message coverage.

### `sources/base-system/sudo/po/eu.mo`
- **Purpose:** Compiled Basque gettext catalog for sudo.
- **Important symbols/configuration:** Header indicates very old branch: `Project-Id-Version: sudo 1.8.2rc2`, revision `2011-06-06`.
- **Dependencies:** Generated from `eu.po`.
- **Integration role:** Runtime Basque localization.
- **Risks:** Extremely outdated; likely many missing msgids and heavy English fallback on current sudo.
- **Study notes:** Contains legacy-era message set and lacks modern subsystems’ full vocabulary.

### `sources/base-system/sudo/po/eu.po`
- **Purpose:** Basque translation source.
- **Important symbols/configuration:** Old POT (`2011-06-04`), many untranslated `msgstr ""` entries in newer-ish sections even within that snapshot.
- **Dependencies:** gettext source catalog for `eu.mo`.
- **Integration role:** Editable baseline for Basque locale, but historically frozen.
- **Risks:** Very high maintainability and completeness risk; mixed translated/untranslated content and old source paths (`common/*`, older APIs).
- **Study notes:** Requires full modernization pass against current POT before production-quality locale support.

### `sources/base-system/sudo/po/fa.mo`
- **Purpose:** Compiled Persian gettext catalog for sudo.
- **Important symbols/configuration:** Header claims `Project-Id-Version: sudo 1.9.17rc1`, `PO-Revision-Date: 2025-07-05`, `Language: fa`, Persian plural rule `nplurals=2; plural=(n==0 || n==1);`.
- **Dependencies:** Likely generated from a `fa.po` (not included in this work item).
- **Integration role:** Runtime Persian localization.
- **Risks:** The provided blob shows unusual mixed/duplicated trailing segments (English+Persian blocks interleaved), which merits integrity validation (`msgunfmt`, `msgfmt --check`).
- **Study notes:** Appears relatively recent by metadata, but binary cleanliness/consistency should be verified before trusting packaging quality.

