# Research: sources/base-system/sudo/po/it.mo

Source group: `group-008386-500815ddfb72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/po/gl.po`
- **Purpose:** Galician gettext catalog (`.po`) for `sudo` user-facing messages.
- **Important symbols/config:** Standard PO header fields (`Project-Id-Version: sudo 1.8.15b1`, `Plural-Forms: nplurals=2; plural=(n != 1);`, translator metadata). Uses `msgid`/`msgstr`, `#, c-format`, `#, fuzzy`, and obsolete `#~` entries.
- **Dependencies:** GNU gettext toolchain (`msgfmt`, `msgmerge`), `sudo` source message keys from files listed in `#:` references.
- **Integration role:** Source translation file that would be compiled into `gl.mo` and loaded at runtime via locale resolution (`LANG/LC_MESSAGES`).
- **Risks:**  
  - Appears **old** versus newer locales (1.8-era strings).  
  - Some untranslated entries (`msgstr ""`) and fuzzy entries.  
  - Potential translation QA issues/typos in some strings; format-string safety must be preserved.
- **Study notes:** Prioritize format validation and completeness checks before release; compare against current POT to detect missing newer strings.

## `sources/base-system/sudo/po/hr.mo`
- **Purpose:** Compiled Croatian gettext catalog (`.mo`) for runtime use.
- **Important symbols/config:** Binary message table containing header metadata and translated strings; includes `Project-Id-Version: sudo-1.9.18b1`, Croatian plural rule (`nplurals=3`).
- **Dependencies:** Generated from PO data (typically `hr.po`) by `msgfmt`; consumed by libc/gettext at runtime.
- **Integration role:** Deployed artifact (`sudo.mo`) used directly by `sudo` for Croatian UI/error text.
- **Risks:** Binary is hard to review in diffs; possible PO/MO drift if `.po` changed without recompiling.
- **Study notes:** Validate by rebuilding from `hr.po` and diffing semantic message coverage rather than raw binary bytes.

## `sources/base-system/sudo/po/hr.po`
- **Purpose:** Croatian source translation catalog for modern `sudo` messages.
- **Important symbols/config:** Header shows `sudo-1.9.18b1`, 2025 revision, plural form with 3 variants; extensive coverage of newer subsystems (`exec_intercept`, `approval/audit plugins`, AppArmor, seccomp, etc.).
- **Dependencies:** Gettext pipeline and current POT extracted from `sudo` source tree.
- **Integration role:** Authoritative editable translation source for generating `hr.mo`.
- **Risks:** Large catalog with many `%` placeholders (`%s`, `%d`, `%zu`) increases format-mismatch risk; consistency issues can appear in long/technical strings.
- **Study notes:** Run strict `msgfmt --check-format`-style validation and targeted review for security/CLI wording consistency.

## `sources/base-system/sudo/po/hu.mo`
- **Purpose:** Compiled Hungarian runtime catalog.
- **Important symbols/config:** Embedded metadata indicates older baseline (`sudo 1.8.21b2`, 2018 revision); Hungarian plural rule (`nplurals=2`).
- **Dependencies:** Built from Hungarian PO (shown separately).
- **Integration role:** Runtime localization artifact for Hungarian users.
- **Risks:** Likely missing newer `sudo` 1.9.x strings/features; stale terminology relative to newer locales.
- **Study notes:** Treat as legacy localization snapshot; compare against current POT to quantify update gap.

## `sources/base-system/sudo/po/hu.po`
- **Purpose:** Editable Hungarian translation source.
- **Important symbols/config:** Old POT alignment (`2017-08-03`), includes classic modules but less modern coverage than 1.9.18 catalogs.
- **Dependencies:** Gettext; source references map to older `sudo` file/line structure.
- **Integration role:** Source for generating `hu.mo`.
- **Risks:** Version skew with newer codebase can cause fallback-to-English for missing msgids after upgrades.
- **Study notes:** Needs msgmerge refresh against latest POT; then review newly introduced policy/intercept/plugin strings.

## `sources/base-system/sudo/po/id.mo`
- **Purpose:** Compiled Indonesian runtime translation.
- **Important symbols/config:** Metadata aligns with `sudo 1.9.18b1` (2025); binary contains full modern string set including intercept/audit/approval messages.
- **Dependencies:** Generated from Indonesian PO via gettext tooling.
- **Integration role:** Installed runtime catalog used when locale is Indonesian.
- **Risks:** Binary reviewability and potential stale build artifact risks as with other `.mo` files.
- **Study notes:** Ensure reproducible build from `id.po`; verify binary refresh in CI when PO changes.

## `sources/base-system/sudo/po/id.po`
- **Purpose:** Indonesian source translation catalog for current sudo branch.
- **Important symbols/config:** Modern header (`1.9.18b1`, 2025), broad feature coverage, consistent use of `c-format` entries and translated CLI help text.
- **Dependencies:** Current POT and gettext toolchain.
- **Integration role:** Primary editable source producing `id.mo`.
- **Risks:** Placeholder integrity (`%s/%d/%zu`) and nuanced security wording correctness are key; very large catalog raises regression risk during merges.
- **Study notes:** Focus QA on high-impact auth/policy/audit strings and on consistency of terminology across related messages.

## `sources/base-system/sudo/po/it.mo`
- **Purpose:** Compiled Italian runtime catalog.
- **Important symbols/config:** Binary catalog with metadata for `sudo-1.9.18b1` (2025); includes modern message families.
- **Dependencies:** Built from Italian PO source (not included here, but implied).
- **Integration role:** Runtime localization artifact loaded by gettext for Italian locale.
- **Risks:** Same MO opacity issues; can silently diverge from source PO if not rebuilt.
- **Study notes:** Verify provenance against corresponding `.po` and check that plural/forms metadata matches expected Italian rule (`nplurals=2; plural=(n!=1)`).

