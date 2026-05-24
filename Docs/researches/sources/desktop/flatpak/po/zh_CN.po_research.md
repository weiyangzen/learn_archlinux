# Research: sources/desktop/flatpak/po/zh_CN.po

Source group: `group-009702-ba871c8b92dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/zh_CN.po`

- **Purpose**: Simplified Chinese (`zh_CN`) localization catalog for Flatpak CLI/system components. It maps English `msgid` strings to Chinese `msgstr` for user-visible help text, prompts, warnings, errors, and status output.
- **File Type/Structure**: GNU gettext PO file with standard header, source references (`#:`), format flags (for example `#, c-format`), active translations, and obsolete entries (`#~`) kept for history.
- **Key Configuration**:  
  `Project-Id-Version: flatpak master`, `POT-Creation-Date: 2026-04-29`, `PO-Revision-Date: 2026-04-19`, `Language: zh_CN`, `Plural-Forms: nplurals=1; plural=0;`, `X-Generator: Gtranslator 50.0`.
- **Important Symbols/Conventions**: Uses placeholder-bearing strings (`%s`, `%d`, `%u`, positional formats like `%2$s`), option metavars (`ARCH`, `BRANCH`, `FILE`, etc.), and command synopsis strings that must stay syntactically aligned with source code.
- **Dependency Surface**: Tightly coupled to Flatpak source message catalogs across many modules (`app/*`, `common/*`, `portal/*`, `oci-authenticator/*`, `system-helper/*.policy.in`). Also depends on gettext/msgfmt validation rules for format safety.
- **Integration Role**: Part of Flatpak’s i18n pipeline; built into locale message catalogs and loaded at runtime when locale is `zh_CN`, affecting CLI UX, installer flows, permission prompts, and policy/auth dialogs.
- **Coverage Signal**: Very broad scope, including build/export/import, install/update/uninstall flows, remotes, permissions, portal self-update prompts, OCI auth/registry errors, and policykit action descriptions.
- **Risks**:  
  Placeholder integrity risk (`c-format` strings must preserve specifiers/order).  
  Terminology consistency risk across security-sensitive terms (GPG/authenticator/collection ID/policy).  
  UX ambiguity risk from mistranslation or awkward phrasing in operational prompts and errors.  
  Drift risk due to large catalog and frequent upstream string churn.
- **Notable Maintenance Clues**: Presence of obsolete/fuzzy-style remnants (`#~`, `#, fuzzy`) indicates ongoing catalog evolution; these should be reviewed during sync to avoid stale wording.
- **Study Notes**: Prioritize QA on high-impact strings: destructive prompts, authentication/policy messages, and command usage lines. Run gettext checks (`msgfmt --check-format`) and perform targeted glossary consistency review for repeated technical terms.

