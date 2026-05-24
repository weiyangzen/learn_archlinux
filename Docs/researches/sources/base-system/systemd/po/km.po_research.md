# Research: sources/base-system/systemd/po/km.po

Source group: `group-008562-635f2a2d1ade`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/po/kk.po` (Kazakh)

- **Purpose**: Kazakh localization catalog for systemd/polkit/PAM-facing strings (service control auth prompts, login/home-area flows, network/locale/timedate actions).
- **Important symbols/config**:
  - Standard gettext structure: `msgid`/`msgstr`, source refs (`#:`), `#, c-format`.
  - Header has locale metadata (`Language: kk`, `Plural-Forms: nplurals=2; plural=n != 1;`, Weblate metadata).
  - Contains runtime placeholders (`%s`, `$(unit)`) that must be preserved exactly.
- **Dependencies**:
  - Generated from systemd POT (`POT-Creation-Date: 2026-05-18`).
  - Consumed by gettext/libintl in systemd components (`pam_systemd_home`, `org.freedesktop.*.policy`, `dbus-unit.c` auth messages).
- **Integration role**: Provides localized strings shown in polkit auth dialogs and PAM/login prompts for Kazakh users across multiple systemd daemons.
- **Risks**:
  - A few untranslated entries remain (notably machine inspection strings).
  - Placeholder integrity is critical; any `%s` / `$(unit)` mismatch would break formatting or messaging.
- **Study notes**:
  - Coverage is high and recent (`PO-Revision-Date: 2026-03-07`), but not complete.
  - Good candidate for targeted completion pass on remaining empty `msgstr` entries.

## FILE: `sources/base-system/systemd/po/km.po` (Khmer)

- **Purpose**: Khmer localization for same systemd auth/operation strings.
- **Important symbols/config**:
  - Header defines Khmer singular plural rule (`nplurals=1; plural=0;`).
  - Includes `#, fuzzy` marker on at least one DHCP-related message.
  - Many translated entries preserve placeholders (`%s`, `$(unit)`), but some strings stay empty.
- **Dependencies**:
  - Same gettext/POT pipeline and source references to systemd policy + PAM + core unit DBus messages.
- **Integration role**: User-visible Khmer text in privileged operation prompts, login/auth failures, and management dialogs.
- **Risks**:
  - Incomplete translation in several entries (e.g., machine inspect/image inspect; network link management).
  - `fuzzy` indicates uncertain translation quality and likely needs reviewer confirmation.
  - Mixed English technical terms in `msgstr` may reduce UX consistency.
- **Study notes**:
  - Partially mature translation set (`PO-Revision-Date: 2025-09-28`) with gaps likely from newly added upstream strings.
  - Prioritize resolving empty + fuzzy entries before release packaging.

## FILE: `sources/base-system/systemd/po/kn.po` (Kannada)

- **Purpose**: Kannada PO template/state file for systemd strings.
- **Important symbols/config**:
  - Header is effectively placeholder/auto-generated (`PO-Revision-Date: YEAR-MO-DA...`, `Last-Translator: Automatically generated`, `Language-Team: none`).
  - Nearly all `msgstr` values are empty.
- **Dependencies**:
  - Same gettext integration path; references all major systemd policy/PAM/dbus message sources.
- **Integration role**: Currently acts as untranslated catalog; runtime will likely fall back to English for most/all strings.
- **Risks**:
  - Localization coverage is effectively zero.
  - Missing finalized metadata (revision date/team) suggests unmaintained or bootstrap state.
- **Study notes**:
  - Needs full translation pass and QA for placeholder safety (`%s`, `$(unit)`), plus proper header completion.
  - Add plural-form metadata explicitly if required by project conventions (currently absent in shown header).

## FILE: `sources/base-system/systemd/po/ko.po` (Korean)

- **Purpose**: Korean localization for systemd user-facing auth and operation messages.
- **Important symbols/config**:
  - Complete gettext metadata with SPDX header and active translator history.
  - Up-to-date revision (`PO-Revision-Date: 2026-05-21`), Korean plural rule (`nplurals=1; plural=0;`).
  - Placeholder-bearing entries (`%s`, `$(unit)`) are translated with structure retained.
- **Dependencies**:
  - Same POT/source refs from policy files, PAM home module, and DBus unit management.
- **Integration role**: High-coverage Korean UI/CLI/polkit messaging across systemd components.
- **Risks**:
  - Minor wording/consistency issues and occasional typo-like artifacts can exist in large catalogs; functional risk is low if placeholders remain intact.
- **Study notes**:
  - This appears to be the most maintained file in the group.
  - Best used as a quality baseline for style and completeness expectations in other locales.

## FILE: `sources/base-system/systemd/po/kw.po` (Cornish)

- **Purpose**: Cornish localization catalog scaffold for systemd strings.
- **Important symbols/config**:
  - Header includes complex Cornish plural formula (`nplurals=6; ...`) already configured.
  - Metadata still placeholder/auto state (`PO-Revision-Date: YEAR-MO-DA...`, `Language-Team: none`).
  - `msgstr` entries are empty throughout shown content.
- **Dependencies**:
  - Standard gettext/systemd POT chain with broad source coverage.
- **Integration role**: Present but effectively non-functional as localization content due to missing translations.
- **Risks**:
  - Complete untranslated catalog means English fallback and no localized UX.
  - Complex plural rule increases QA importance once pluralized strings are added.
- **Study notes**:
  - Structurally ready (plural logic present) but content work has not been done.
  - Requires end-to-end translation + review workflow before it contributes meaningful runtime localization.

