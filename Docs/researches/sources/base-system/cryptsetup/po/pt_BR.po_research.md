# Research: sources/base-system/cryptsetup/po/pt_BR.po

Source group: `group-001280-68ba45455c44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/cryptsetup/po/pt_BR.po`

**Purpose**
- Brazilian Portuguese (`pt_BR`) gettext catalog for `cryptsetup` user-facing text.
- Maps upstream English `msgid` strings to Portuguese `msgstr` across CLI tools and core library error/warning/help output.

**Important symbols / configuration**
- Header metadata defines translation scope/versioning:
  - `Project-Id-Version: cryptsetup 2.1.0`
  - `Language: pt_BR`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - Translator/team and bug-report fields.
- Source references (`#: lib/...`, `src/...`) tie each message to concrete code locations.
- Contains translator terminology guidance comments (e.g., preferred terms for `device mapper`, `passphrase`, `salt`).
- Includes active, fuzzy, and obsolete entries (`#, fuzzy`, `#~ msgid/...`) indicating historical/stale translation state.

**Dependencies**
- GNU gettext PO workflow (`msgid`/`msgstr`, plural rules, fuzzy/obsolete markers).
- Upstream `cryptsetup` message keys from multiple components:
  - Core lib (`lib/setup.c`, `lib/utils*.c`, `lib/luks1/*`, `lib/luks2/*`, `lib/verity/*`, `lib/integrity/*`, etc.).
  - Frontend tools (`src/cryptsetup.c`, `src/veritysetup.c`, `src/integritysetup.c`, `src/cryptsetup_reencrypt.c`, helpers).

**Integration role**
- Used at runtime/build-time localization so `cryptsetup` and companion commands emit Portuguese diagnostics, confirmations, prompts, and help text.
- Covers operationally critical strings (format/repair/reencrypt warnings, keyslot/token actions, parameter validation), so translation correctness directly affects operator decisions.

**Risks**
- Version drift risk: catalog tied to `2.1.0`; newer upstream strings may be missing or changed.
- Fuzzy/obsolete entries at file end can hide incomplete review and stale wording if not cleaned during release.
- Some strings appear linguistically inconsistent/typo-prone (e.g., mixed terminology, occasional grammar issues), which can reduce clarity for high-risk disk/crypto operations.
- Very large single catalog increases maintenance burden and chance of untranslated/incorrectly updated entries after upstream churn.

**Study notes**
- Prioritize review of safety-critical prompts/warnings (`Operation aborted`, wipe/format/restore/convert messages, integrity/verity corruption notices).
- Verify consistency of security terms across modules (LUKS/LUKS2, keyslot, digest/hash, token, journal/integrity).
- Check fuzzy and `#~` obsolete blocks to confirm what is intentionally retired vs. pending update.
- Cross-check plural behavior and formatting placeholders (`%s`, `%d`, `PRIu64`) to avoid runtime formatting or semantic errors in localized output.

