## `sources/virtualization-containers/libvirt/po/ru.po` (Chunk `00002/00007`)
- **Purpose:** Russian gettext catalog segment for libvirt/virsh messages, mainly error/reporting strings for VM lifecycle, storage, networking, migration, device management, auth, and XML/JSON parsing paths.
- **Important symbols/config:** `msgid` (English source key), `msgstr` (Russian translation), format markers like `#, c-format` / `#, sh-format`, positional placeholders (`%1$s`, `%2$d`, `%1$llu`) that must stay type/order-compatible with source.
- **Dependencies:** GNU gettext toolchain (`xgettext/msgmerge/msgfmt`), libvirt runtime error/reporting paths, and virsh CLI help/output strings; this PO file depends on stable `msgid` text from libvirt C sources.
- **Integration role:** Provides RU localization for user-visible diagnostics and command help. It is a pure presentation layer; behavior is defined in code, but operator usability/debug speed depends heavily on these translations.
- **Observed in this chunk:** Very high density of “Failed to…”, “Invalid…”, “Missing…”, “Only…”, and “No…” strings, plus virsh command/help text. Several entries still have empty `msgstr` (untranslated), indicating partial coverage.
- **Risks:**
  - Placeholder mismatch risk (type/order/count) can break formatting or produce misleading errors.
  - Empty `msgstr` causes fallback to English and inconsistent UX.
  - Terminology drift across similar messages (e.g., “destroy/undefine/remove”) can confuse operational actions.
  - Security/ops ambiguity risk if auth/TLS/permission errors are translated inconsistently.
- **Study notes:**
  - Prioritize validation with `msgfmt --check-format` to catch placeholder issues.
  - Track untranslated entries in this byte range for completion.
  - For root-cause analysis, map critical `msgid` strings back to libvirt source with `rg "exact msgid text"` to locate emitting subsystem and execution path.

