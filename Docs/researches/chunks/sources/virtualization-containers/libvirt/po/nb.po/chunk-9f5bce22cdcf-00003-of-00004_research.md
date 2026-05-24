## File: `sources/virtualization-containers/libvirt/po/nb.po` (chunk `chunk-9f5bce22cdcf-00003-of-00004`)

- **Purpose:** Norwegian Bokmål gettext catalog entries for libvirt/virsh messages. This chunk is dominated by runtime errors, validation failures, migration/storage/network diagnostics, and CLI help text.
- **Important symbols/configuration:** Uses gettext PO primitives `msgid`/`msgstr`; many entries are marked `#, c-format` (positional format placeholders like `%1$s`, `%1$d`, `%1$zu`) and some `#, fuzzy` (needs translator review). Many `msgstr ""` indicate untranslated strings in this locale file.
- **Dependencies:** Depends on gettext tooling/runtime, libvirt message extraction workflow, and C-side format strings from libvirt/virsh sources. Runtime selection depends on locale environment (`LANG`/`LC_MESSAGES`).
- **Integration role:** This file is the localization layer for user-facing text emitted by libvirt APIs and virsh commands. If `msgstr` is empty/fuzzy, users typically see English fallback; completed translations improve operability for nb locale users.
- **Risks:** Format-placeholder mismatches in translated strings can break message formatting; fuzzy/outdated translations can mislead operators; untranslated high-volume error paths reduce localization value; terminology drift across domains (network/storage/migration/security) can make troubleshooting inconsistent.
- **Study notes:**  
  Focus review on `c-format` entries first (highest correctness risk), then high-frequency operational paths (`failed to ...`, `invalid ...`, `missing ...`, `unsupported ...`). Keep placeholder order/count exact, preserve escapes/newlines, and normalize key technical terms consistently across related message families.  
  Since this is only chunk 3/4, global file metadata (headers/plural rules/overall completion) cannot be fully assessed from this slice alone.
