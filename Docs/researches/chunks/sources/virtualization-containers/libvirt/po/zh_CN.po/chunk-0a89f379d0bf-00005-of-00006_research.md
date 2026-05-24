## CHUNK Notes — `sources/virtualization-containers/libvirt/po/zh_CN.po` (bytes `1048576-1310720`)

### Purpose
This chunk is part of libvirt’s Simplified Chinese gettext catalog, mapping English `msgid` diagnostics/help text to `msgstr` translations for CLI, daemon logs, and API-facing error messages.

### Important Symbols / Configuration
- `msgid` / `msgstr`: source string and Chinese translation.
- `#, c-format`: formatted strings with positional placeholders like `%1$s`, `%2$d`; ordering must be preserved.
- `#, fuzzy`: translation marked uncertain/outdated and needs review.
- `#~ msgid` / `#~ msgstr`: obsolete/removed historical entries kept for translator context.
- High density of capability/validation wording: `unsupported`, `unknown`, `unexpected`, range checks, feature gates.

### What This Chunk Covers (functional themes)
- VM lifecycle/actions: shutdown/suspend/start/snapshot/checkpoint.
- Storage and snapshot constraints: pool/volume state, external/internal snapshot limits, backing store checks.
- Migration constraints: tunnel/TLS/post-copy/zero-copy flags and protocol compatibility.
- Device/model compatibility: virtio/vhost/vsock/vTPM/vDPA/video/vCPU hotplug rules.
- Security/policy errors: SELinux/AppArmor/security context operations.
- Networking and protocol errors: transport modes, URI parsing, DNS/DHCP/network update constraints.
- Extensive “unknown/unsupported” taxonomies for parser and capability failures.

### Dependencies
- Runtime localization stack (gettext/libintl).
- Upstream libvirt subsystems that emit these exact `msgid`s (QEMU/Xen/storage/network/security drivers, virsh command layer).
- Translator workflow/tooling (`msgmerge`, PO editors) for fuzzy/obsolete maintenance.

### Integration Role
This file is a user-facing reliability layer: it does not change behavior, but determines operator comprehension of failures, feature limits, and remediation hints across libvirt tools/services.

### Risks Observed in This Chunk
- Placeholder integrity risk in `c-format` lines (wrong placeholder order/type can break output).
- Many `fuzzy` entries imply potentially stale or inaccurate translations.
- Terminology inconsistency (e.g., mixed translations for “domain”, “pool”, “snapshot”, “controller”) can confuse troubleshooting.
- Obsolete `#~` entries are large; if not curated, they increase maintenance noise and review burden.
- Some translations read awkward or semantically shifted, which can reduce clarity for critical error paths.

### Study Notes
- Prioritize audit of `fuzzy` + `c-format` entries first (highest correctness impact).
- Build a term glossary for repeated core nouns (domain/pool/volume/checkpoint/migration).
- Compare high-frequency failure strings with current upstream English to catch drift.
- Run automated PO format checks (`msgfmt --check-format`) before release/localization sync.
