### File: `sources/virtualization-containers/libvirt/po/ms.po` (chunk `00003/00004`)

**Purpose**
- Malay (`ms`) gettext catalog for libvirt/virsh user-facing strings.
- This chunk is a large error/diagnostic and CLI-help block (roughly `failed...`, `invalid...`, `missing...`, `unknown...`, `unsupported...` families), so it directly affects runtime operability and supportability for Malay users.

**Important symbols / configuration**
- `msgid` = source English string; `msgstr` = Malay translation.
- Many entries are marked `#, fuzzy` (tentative/outdated translations).
- Positional format placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`), requiring exact preservation.
- Obsolete history appears as `#~ msgid` / `#~ msgstr` at the end of the chunk (kept for translator reference, not active output).
- Many `msgstr ""` are untranslated in this range, implying fallback to English at runtime.

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and libvirt i18n loading via locale.
- Tight coupling to libvirt source error catalog and virsh command help text; message changes upstream drive fuzzy/untranslated states.

**Integration role**
- Used across:
  - daemon/hypervisor error paths,
  - virsh command usage/help text,
  - validation and migration/storage/network diagnostics.
- Because this chunk contains many low-level failures and parameter errors, translation quality here strongly impacts debugging workflows.

**Risks**
- Placeholder corruption risk: any mismatch in specifier type/order can cause malformed output or runtime formatting issues.
- `fuzzy` entries may be semantically stale after upstream msgid edits.
- Untranslated high-frequency errors reduce locale consistency (mixed Malay/English UX).
- Minor wording inconsistency in legacy strings (e.g., mixed capitalization in obsolete entries) can propagate if reused.
- Diagnostic ambiguity risk if translated text drops key technical tokens (option names, XML tags, protocol names).

**Study notes**
- Prioritize QA on high-frequency prefixes in this chunk: `failed to`, `invalid`, `missing`, `unsupported`, `unknown`.
- Run `msgfmt --check-format` on `ms.po` to validate format placeholders.
- Triage `fuzzy` entries touching CLI options/flags first (they are easiest to mistranslate).
- Keep protocol keywords, XML element names, and command-line flags untranslated where needed for operator fidelity.
