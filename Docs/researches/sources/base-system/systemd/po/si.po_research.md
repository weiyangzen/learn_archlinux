# Research: sources/base-system/systemd/po/si.po

Source group: `group-008565-733d3d852f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/po/ru.po`
- **Purpose**: Russian gettext catalog for systemd policy/PAM/authentication-facing strings (polkit actions, `pam_systemd_home`, D-Bus unit actions).
- **Key symbols/config**: Standard PO header (`Plural-Forms` for Russian, UTF-8, Weblate metadata), many `c-format` entries with `%s`, and unit-template tokens like `$(unit)`.
- **Dependencies**: Upstream msgids from `src/*/*.policy`, `src/home/pam_systemd_home.c`, `src/core/dbus-unit.c`; consumed by gettext/polkit/systemd UI paths.
- **Integration role**: Provides localized authorization prompts and login/security-token error flows in Russian.
- **Risks**:
  - A few untranslated entries remain (notably machine “Inspect …” actions), causing English fallback.
  - Translation quality inconsistencies (some phrasing awkward/literal), but structurally mostly complete.
  - Placeholder safety must be preserved (`%s`, `$(unit)`), currently appears intact.
- **Study notes**: Recent and actively maintained (2026 revision), high coverage overall; good candidate as a baseline for other Slavic locales.

### `sources/base-system/systemd/po/si.po`
- **Purpose**: Sinhala PO catalog for the same systemd auth/policy strings.
- **Key symbols/config**: Sinhala `Plural-Forms: nplurals=2`; many entries present but nearly all `msgstr` are empty; one `#, fuzzy` mismatch appears.
- **Dependencies**: Same source references as other locales; generated/maintained via Weblate.
- **Integration role**: Intended Sinhala localization layer, but currently largely non-functional.
- **Risks**:
  - Very high English fallback due to extensive untranslated strings.
  - Existing fuzzy/wrong mapping (`Get system description` mapped to time-setting text) indicates semantic regression risk.
  - Stale catalog (`PO-Revision-Date: 2021`) vs 2026 POT.
- **Study notes**: Treat as backlog locale: prioritize removing fuzzy mistranslation and filling high-impact auth/login prompts first.

### `sources/base-system/systemd/po/sk.po`
- **Purpose**: Slovak localization catalog for systemd interactive/admin messages.
- **Key symbols/config**: Slovak plural rule (`nplurals=3`), heavy presence of `#, fuzzy`, plus many empty `msgstr`.
- **Dependencies**: Same policy/PAM/D-Bus source string set; Weblate-based workflow.
- **Integration role**: Partial Slovak UX for privileged operations and session/power/network controls.
- **Risks**:
  - Significant stale state (2021 revision against 2026 POT) with many untranslated and fuzzy entries.
  - Multiple fuzzy entries clearly reuse unrelated old translations, creating incorrect prompts.
  - Mixed completeness across domains (some login/hostname translated, many newer machine/home/network items not).
- **Study notes**: Needs systematic fuzzy triage; prioritize security/authentication prompts to reduce misleading text risk.

### `sources/base-system/systemd/po/sl.po`
- **Purpose**: Slovenian systemd PO file with broad coverage of auth/policy and PAM messages.
- **Key symbols/config**: Current metadata (2026), Slovenian 4-form plural rule, includes active and obsolete (`#~`) entries.
- **Dependencies**: Same upstream systemd string sources; maintained in Weblate.
- **Integration role**: Near-complete Slovenian localization for system administration and login/security flows.
- **Risks**:
  - A few untranslated entries remain (machine “Inspect …” actions/images).
  - Placeholder integrity issue likely present: one translation uses `$(enota)` instead of `$(unit)` in a templated message, which can break runtime substitution.
  - Minor semantic drift in isolated strings (e.g., wording mismatches) can confuse privileged actions.
- **Study notes**: Best quality among this group; main action is placeholder/token audit plus filling remaining empty entries.

### `sources/base-system/systemd/po/sr.po`
- **Purpose**: Serbian localization for systemd polkit/PAM/D-Bus/user-facing operational prompts.
- **Key symbols/config**: Serbian plural rule (`nplurals=3`), modern metadata (`PO-Revision-Date: 2026-04-12`, Poedit), broad translation coverage in policy sections.
- **Dependencies**: Same core systemd source domains (home/login/network/resolve/sysupdate/timedate/dbus-unit).
- **Integration role**: Provides Serbian UI for most administrative operations and authorization paths.
- **Risks**:
  - Entire blocks still untranslated in `pam_systemd_home.c`, machine inspect entries, and `dbus-unit.c` tail messages.
  - Mixed completeness means inconsistent language experience (Serbian + English fallback in sensitive auth paths).
  - High-sensitivity prompts with `%s`/`$(unit)` should be validated when translated to avoid token breakage later.
- **Study notes**: Strong recent progress but incomplete; next pass should target untranslated auth/login and unit-control strings first.

