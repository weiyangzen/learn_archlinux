# Research: sources/base-system/shadow/po/hu.po

Source group: `group-004521-6f8df9550838`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/po/he.po`
- **Purpose**: Hebrew gettext catalog for `shadow` user/group/account-management tools (`login`, `passwd`, `useradd`, `usermod`, `su`, etc.).
- **Important symbols/configuration**:
  - Header metadata shows very old translation revision (`PO-Revision-Date: 2004-07-21`) against a much newer template (`POT-Creation-Date: 2025-12-30`), indicating drift.
  - `Language: he`, UTF-8 encoding, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Uses gettext markers like `#, c-format` (format-string safety), `#, fuzzy` (needs review), and many `msgstr ""` untranslated entries.
  - Contains active plus obsolete `#~` legacy strings, useful for historical context but not shipped as active translations.
- **Dependencies**:
  - GNU gettext toolchain (`msgfmt`, `msgmerge`) and runtime locale loading.
  - Tight coupling to exact upstream `msgid` strings in shadow source; changed msgids invalidate old translations.
- **Integration role**:
  - Provides localized CLI output/help/errors for Hebrew users; where missing/fuzzy, behavior degrades to English or stale wording.
  - Covers broad subsystem surface (PAM, SELinux, chroot, TCB, subuid/subgid, BTRFS, passwd/group DB tooling), so translation quality affects many admin flows.
- **Risks**:
  - High untranslated/fuzzy volume likely from template drift since 2004.
  - Potential format-string mismatch risk in `c-format` entries if placeholders are not kept aligned.
  - Plural handling is limited to declared 2-form rule; correctness depends on language expectations and upstream plural usage.
- **Study notes**:
  - Prioritize clearing `fuzzy` and empty `msgstr` for auth/security-critical paths first (`login`, `passwd`, `su`, account locking/expiry).
  - Run `msgfmt --check --check-format` and coverage stats (`msgfmt --statistics`) to quantify breakage before merging.

## `sources/base-system/shadow/po/hu.po`
- **Purpose**: Hungarian gettext catalog for the same `shadow` toolset; provides localized operational/help/error text.
- **Important symbols/configuration**:
  - Header indicates old base/versioning (`Project-Id-Version: 4.0.18`, `PO-Revision-Date: 2007-11-25`) vs template date `2025-12-30`, so it is also stale.
  - `Language: hu`, UTF-8, `Plural-Forms: nplurals=1; plural=0;` (single plural form rule in this file).
  - Many translated entries exist, but substantial `fuzzy` and untranslated strings remain, especially for newer features/options.
  - Includes `c-format` messages and obsolete `#~` legacy blocks.
- **Dependencies**:
  - gettext compile/runtime as above; exact `msgid` identity is required for lookup.
  - Depends on translator maintenance via `msgmerge` with current POT to keep option/help text synchronized.
- **Integration role**:
  - Primary localization layer for Hungarian CLI UX across account lifecycle operations.
  - Better populated than `he.po` in many classic strings, but gaps are visible in newer subsystem messages (SELinux, subordinate IDs, newer command options).
- **Risks**:
  - Staleness against current POT can cause mixed-language output and incomplete help text.
  - `fuzzy` entries may carry semantically outdated translations.
  - Plural rule choice (`nplurals=1`) can constrain grammatical accuracy for count-based messages.
- **Study notes**:
  - Audit high-change command help blocks (`useradd/usermod/group*`, `passwd`, `lastlog/faillog`) first, since option text evolves frequently.
  - Validate with `msgfmt --check-format` and review all `fuzzy` entries touching authentication/authorization and destructive operations.

