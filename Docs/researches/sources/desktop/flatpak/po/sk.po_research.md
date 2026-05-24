# Research: sources/desktop/flatpak/po/sk.po

Source group: `group-009696-c7f42fb5212e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/po/sk.po`

**Purpose**
- Slovak gettext catalog for Flatpak CLI/core user-facing strings.
- Localizes command help, option descriptions, runtime/install/update errors, warnings, and policy/auth prompts.

**Important symbols/configuration**
- PO header metadata:
  - `Language: sk`, `Content-Type: UTF-8`
  - `Plural-Forms: nplurals=3; plural=(n==1)?1:(n>=2&&n<=4)?2:0;` (critical for correct Slovak plural handling)
  - `POT-Creation-Date: 2026-04-29` vs `PO-Revision-Date: 2017-01-23` (large drift)
- Uses standard gettext units:
  - `msgid` source English key
  - `msgstr` Slovak translation
  - `#, fuzzy` marks uncertain/outdated translations
  - empty `msgstr ""` means untranslated

**Dependencies**
- Consumed by gettext/libintl at runtime/build packaging.
- Bound to C sources via file references like `app/flatpak-builtins-*.c`, `common/*.c`, `portal/*.c`, `system-helper/*.policy.in`.
- Accuracy depends on upstream POT sync and translator updates.

**Integration role**
- Cross-cuts almost all Flatpak surfaces:
  - command discovery/help (`flatpak-main.c`)
  - install/update/uninstall/transaction flows
  - repository/remote management
  - sandbox/runtime/context validation
  - portal and policy authentication messaging
- Acts as the Slovak UX layer over upstream Flatpak behavior.

**Risks**
- Significant staleness: many new 2026 strings are still untranslated or fuzzy.
- Fuzzy or outdated strings can mislead users on security-/policy-sensitive actions.
- Empty translations cause mixed-language CLI output (fallback to English), reducing usability.
- Terminology inconsistency risk across app/runtime/ref/branch/security prompts.

**Study notes**
- Prioritize review of:
  - security/auth/polkit prompts
  - destructive action confirmations (`uninstall`, `repair`, `remote-delete`)
  - new OCI/authenticator/sideload/portal strings
- Run gettext QA checks (`msgfmt --check`, fuzzy/untranslated counts) and track coverage trend.
- Normalize terminology glossary (runtime/app/ref/branch/commit/remote) before bulk updates.

