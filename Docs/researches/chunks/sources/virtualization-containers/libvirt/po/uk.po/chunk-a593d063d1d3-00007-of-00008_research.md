## `sources/virtualization-containers/libvirt/po/uk.po` (chunk `a593d063d1d3-00007-of-00008`)

### Purpose
This chunk is Ukrainian localization data for libvirt user-facing text, mainly error/validation messages and `virsh` help text. It maps English `msgid` strings to Ukrainian `msgstr` for runtime diagnostics and CLI output.

### Important symbols and configuration
- Gettext PO structure is standard: `msgid`/`msgstr`, with `#, c-format` for formatted substitutions.
- Heavy use of positional format placeholders like `%1$s`, `%2$d`, `%1$llu`, `%1$zd`; ordering must stay exact in translation.
- Many protocol/feature constants are embedded and should remain literal:
  - `VIR_MIGRATE_*` flags, `QEMU`, `SEV`, `SGX`, `NUMA`, `vhostuser`, `virtiofs`, `swtpm`, `AppArmor`, `SELinux`.
- CLI/help strings are included (`show version`, `start`, `shutdown`, `wait for job...`) and must stay consistent with command behavior.
- Obsolete entries are present (`#~ msgid ...`), indicating retired upstream strings still kept in catalog history.

### Dependencies
- Depends on gettext tooling and libvirt i18n loading path for runtime translation.
- Text content is coupled to many subsystems surfaced by libvirt:
  - QEMU capability checks
  - Storage/network/snapshot/migration validation
  - Security labeling and authentication flows
  - virsh command UX

### Integration role
This file is a cross-cutting UX layer: it does not implement logic, but directly affects operator comprehension for failures, unsupported configurations, and command guidance across virtualization/container workflows.

### Risks observed in this chunk
- At least one untranslated active entry:  
  - `msgid "setting IP addresses for SLIRP networking is not supported"` has empty `msgstr`.
- High placeholder-risk area: many `c-format` strings with indexed parameters; any index/type mismatch can cause broken output.
- Terminology consistency drift risk across large domains (`буфер даних`/`сховище`, `домен`, `пристрій`, etc.).
- Mixed punctuation/casing quality issues appear in places; likely needs QA pass for style consistency.
- Large block of obsolete `#~` entries can hide stale terminology and increase maintenance noise.

### Study notes
- Verify formatted strings with `msgfmt --check-format` and PO linting before release.
- Prioritize review of active untranslated/partially translated entries in this `s..v` lexical region.
- For future updates, track upstream libvirt msgid churn in QEMU capability and migration-related strings; this chunk is dense with those and likely to change frequently.
