# Research: sources/base-system/sudo/po/sudo.pot

Source group: `group-008391-8e8d382714c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/po/sudo.pot`
- **Purpose:** Master gettext template for sudo UI/error/help strings; source of truth for translators.
- **Important symbols/config:** Header shows `Project-Id-Version: sudo 1.9.18`, `POT-Creation-Date: 2025-10-05`; entries use `msgid/msgstr`, source refs (`#:`), and flags like `c-format`.
- **Dependencies:** Generated from sudo C sources (`src/*`, `lib/util/*`) via gettext tooling; consumed by `.po` files via `msgmerge`.
- **Integration role:** Defines the canonical message inventory tied to policy/plugins, SELinux/AppArmor, sudoedit, CLI parsing, and runtime errors.
- **Risks:** Format-string placeholders (`%s`, `%u`, `%zu`, etc.) must stay exact across translations; frequent line-ref churn can cause merge noise; template is marked `#, fuzzy` in header (needs care during translation sync).
- **Study notes:** Useful for mapping user-facing behavior to code paths because it centralizes cross-module diagnostics.

## `sources/base-system/sudo/po/sv.mo`
- **Purpose:** Compiled Swedish message catalog (binary runtime artifact).
- **Important symbols/config:** Embedded metadata shows older base (`Project-Id-Version: sudo 1.9.14b1`, POT date 2023-06-07, revision 2024-01-17, `Plural-Forms: nplurals=2`).
- **Dependencies:** Built from `sv.po` using `msgfmt`; loaded by libc/gettext at runtime under Swedish locale.
- **Integration role:** What users actually see when `LANG=sv*`; provides localized sudo errors/help text.
- **Risks:** Appears behind current template (1.9.18), so newer msgids may be untranslated/fallback to English; binary file is not review-friendly in diffs.
- **Study notes:** Validate freshness by comparing against `sudo.pot`; regenerate after PO updates.

## `sources/base-system/sudo/po/sv.po`
- **Purpose:** Editable Swedish translation source.
- **Important symbols/config:** Header indicates `sudo 1.9.14b1`, POT date 2023-06-07; includes many translated `c-format` strings and historical obsolete entries (`#~`).
- **Dependencies:** Synced against POT via `msgmerge`; compiled to `sv.mo` via `msgfmt`; uses translator workflow metadata (`Poedit`).
- **Integration role:** Maintains Swedish UX for core sudo flows (auth prompts, policy/plugin errors, SELinux messages, sudoedit safety checks).
- **Risks:** Version lag vs current POT can miss newer strings/options; obsolete entries increase maintenance noise; placeholder integrity is critical.
- **Study notes:** Prioritize merge with current `sudo.pot`, then run placeholder/lint checks (`msgfmt --check-format`).

## `sources/base-system/sudo/po/tr.mo`
- **Purpose:** Compiled Turkish runtime catalog.
- **Important symbols/config:** Embedded header reflects older snapshot (`sudo 1.9.9b1`, POT 2021-12-08, revision 2021-12-17, `Plural-Forms: nplurals=1`).
- **Dependencies:** Produced from `tr.po`; consumed by gettext during sudo execution.
- **Integration role:** Runtime localization for Turkish users.
- **Risks:** Significant staleness vs current POT likely causes English fallbacks and missing newer diagnostics/options; binary format obscures review.
- **Study notes:** Strong candidate for refresh cycle (`msgmerge` + translation pass + `msgfmt` rebuild).

## `sources/base-system/sudo/po/tr.po`
- **Purpose:** Editable Turkish translation file.
- **Important symbols/config:** Based on `sudo 1.9.9b1`; contains extensive translated diagnostics plus many obsolete (`#~`) legacy strings.
- **Dependencies:** gettext PO lifecycle (`msgmerge`, manual translation, `msgfmt`); tied to sudo source msgids.
- **Integration role:** Source for Turkish localization shipped in package.
- **Risks:** Old POT baseline means probable gaps for newer sudo features/messages; some wording inconsistencies/typos in translations may persist; format placeholders must remain exact.
- **Study notes:** Update against latest POT first, then resolve fuzzy/untranslated units and run format checks.

## `sources/base-system/sudo/po/uk.mo`
- **Purpose:** Compiled Ukrainian runtime catalog.
- **Important symbols/config:** Metadata aligns with current stream (`sudo 1.9.18b1`, POT 2025-10-05, revision 2025-10-08, `Plural-Forms: nplurals=1`).
- **Dependencies:** Built from `uk.po` via `msgfmt`; loaded by gettext under Ukrainian locale.
- **Integration role:** Up-to-date localized runtime messaging for sudo.
- **Risks:** Still subject to standard `.mo` risks (opaque diffs, placeholder correctness), but staleness risk appears low.
- **Study notes:** Use as reference locale for current-template completeness.

## `sources/base-system/sudo/po/uk.po`
- **Purpose:** Editable Ukrainian translation source, apparently current with latest template.
- **Important symbols/config:** Matches POT timestamp (2025-10-05) and recent revision (2025-10-08); includes new strings like `-R` deprecation and container/no-new-privileges messaging.
- **Dependencies:** Standard gettext workflow; compiled into `uk.mo`.
- **Integration role:** High-coverage translation for sudo 1.9.18-era message set across execution, plugins, SELinux/AppArmor, and CLI UX.
- **Risks:** Long/complex translated diagnostics can drift semantically; placeholder fidelity remains critical; obsolete trailing entries should be pruned periodically.
- **Study notes:** Good baseline for detecting untranslated additions in other locales (sv/tr).

