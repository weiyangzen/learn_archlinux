## `sources/virtualization-containers/libvirt/po/it.po` (chunk `...00006-of-00006`)

**Purpose**
- Italian gettext catalog content for libvirt user-facing messages (CLI/daemon errors, validation failures, capability/support notices).
- This chunk is mostly **obsolete entries** (`#~ msgid/msgstr`) and many **`fuzzy`** markers, so it reflects historical or partially reviewed translations rather than clean active strings.

**Important symbols / configuration patterns**
- Gettext markers: `msgid`, `msgstr`, `#, fuzzy`, and obsolete prefix `#~`.
- Extensive format placeholders: `%s`, `%d`, and positional forms like `%1$s`, `%2$d` that must stay placeholder-compatible across locales.
- Message families visible in this chunk:
  - XML/schema parsing and missing attributes (`missing ... attribute`, `Cannot parse <address> ...`).
  - Hypervisor/QEMU capability gating (`... not supported with this QEMU binary`).
  - Device/domain lifecycle and virsh output (`Domain %s started`, `Failed to ... domain %s`).
  - Network/storage/protocol validation (VNC/SPICE/NBD/TPM/iothreads/NUMA/etc).

**Dependencies**
- GNU gettext toolchain behavior for `.po` handling (especially how obsolete/fuzzy entries are treated).
- Upstream libvirt source message keys (`msgid`) generated from C code and tools (virsh, drivers, XML parsers).
- Runtime formatting libraries expecting placeholder/type correctness.

**Integration role**
- Provides localized operator feedback for Italian users across libvirt subsystems.
- Acts as a translation memory/history layer in this chunk: many strings appear retained for reference after upstream message churn.

**Risks**
- High stale-content risk: `#~` and `fuzzy` entries indicate untranslated drift from current code paths.
- Placeholder mismatch risk in translated strings (`%1$s`/`%d` ordering or type errors) can cause runtime formatting failures or broken output.
- Terminology inconsistency risk across similar error classes (same concept translated differently over time).
- Large obsolete tail increases maintenance noise and makes active-coverage auditing harder.

**Study notes**
- Treat this chunk as historical/maintenance-heavy, not purely active runtime surface.
- For quality review, prioritize:
  - Active (non-`#~`) entries first.
  - Placeholder parity checks (`msgid` vs `msgstr`).
  - Recurrent domains: QEMU capability checks, XML attribute validation, domain lifecycle operations.
- If modernizing, run gettext validation (`msgfmt --check-format`) and prune or refresh fuzzy/obsolete entries in sync with current libvirt POT.
