### `sources/virtualization-containers/libvirt/po/ru.po` (chunk `00001/00007`)

**Purpose**
- Russian gettext catalog for libvirt user-facing text (CLI help, daemon messages, errors, status/event output).
- Maps English `msgid` strings to Russian `msgstr` for runtime localization.

**Important symbols / configuration**
- PO header metadata is present and important:
  - `Project-Id-Version: libvirt 6.0.0`
  - `POT-Creation-Date: 2026-01-09`
  - `PO-Revision-Date: 2025-10-02`
  - `Language: ru`
  - Russian plural rule in `Plural-Forms` (`nplurals=3 ...`).
  - `X-Generator: Weblate 5.13.3`
- Formatting markers heavily used:
  - `#, c-format`, `#, sh-format`
  - Positional placeholders like `%1$s`, `%2$d`, `%3$zu`.
- Many strings contain technical literals that must remain intact:
  - CLI flags (`--help`, `--daemon`, `--migration`, etc.)
  - XML/tag-like text (`<virtualport>`, `<cpu><numa>`)
  - Protocol names and file paths.

**Dependencies**
- GNU gettext toolchain (`msgfmt`, locale runtime loading via libintl/gettext).
- libvirt components that emit these messages (`virsh`, `virtlockd`, `virtlogd`, drivers such as QEMU/Xen/CH/bhyve/etc.).
- Translation workflow tooling (Weblate, POT updates from source).

**Integration role**
- Loaded when locale is Russian (e.g., `LANG=ru_*`), affecting operator UX, diagnostics, and admin guidance.
- Serves as the localization boundary between core libvirt code and end-user output.

**Risks observed in this chunk**
- Multiple `msgstr ""` entries indicate untranslated messages; these will fall back to English at runtime.
- High placeholder-density strings risk format mismatches if translators alter/remove `%...` tokens.
- Technical-token corruption risk (flags, XML element names, protocol names) if translated inconsistently.
- Some wording quality issues/typos are visible in translated text; may reduce clarity in operational errors.

**Study notes**
- Validate catalog with format checks (`msgfmt --check --check-format ru.po`).
- Prioritize untranslated/empty `msgstr` and newly added hypervisor/security-related messages.
- Review consistency of key terms (`domain`, `snapshot`, `checkpoint`, `pool`, `hostdev`) across the full file.
- For source tracing, search by exact `msgid` in libvirt code to understand context before revising translation.
