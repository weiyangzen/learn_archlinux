# Research: sources/virtualization-containers/libvirt/po/zh_Hant.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/po/zh_Hant.po`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_Hant.po/chunk-43bb1d7aa137-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_Hant.po/chunk-43bb1d7aa137-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_Hant.po/chunk-43bb1d7aa137-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_Hant.po/chunk-43bb1d7aa137-00004-of-00005_research.md` |
| 5 | 1048576-1209948 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/po/zh_Hant.po/chunk-43bb1d7aa137-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-43bb1d7aa137-00001-of-00005`

## CHUNK Notes: [`sources/virtualization-containers/libvirt/po/zh_Hant.po`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/po/zh_Hant.po)

- **Purpose**
  - Traditional Chinese gettext catalog for libvirt UI/CLI/runtime messages.
  - This chunk is the early portion of the file (header + large block of `msgid` entries), mostly with empty `msgstr` (untranslated).

- **Important symbols / configuration**
  - PO header fields: `Project-Id-Version: libvirt 12.0.0`, `Language: zh_Hant`, `Plural-Forms: nplurals=1; plural=0;`.
  - `#, c-format` marks format-checked strings with positional placeholders like `%1$s`, `%2$d`.
  - Source references (`#: ...`) map each string to concrete C files (e.g., `tools/virsh.c`, `src/qemu/...`, `src/conf/...`).
  - Includes many user-facing operational strings: CLI help text, daemon default paths (`$XDG_CONFIG_HOME`, `$XDG_RUNTIME_DIR`), validation and error diagnostics, auth/policy prompts.

- **Dependencies**
  - GNU gettext PO workflow (`xgettext`/`msgmerge`/`msgfmt`) and libvirt i18n loading at runtime.
  - Tight coupling to libvirt source message keys; when upstream `msgid` changes, this catalog must be merged/refreshed.
  - Translation platform metadata suggests Weblate-driven updates.

- **Integration role**
  - Central localization layer for multiple libvirt subsystems: virsh/virt-admin tooling, qemu/libxl/lxc/vbox/esx/hyperv drivers, security/auth, networking/storage.
  - A single catalog enables consistent translation across CLI, daemon errors, and policy authorization messages.

- **Risks**
  - Large untranslated surface (`msgstr ""`) means zh_Hant users will see English fallback for many strings.
  - Placeholder integrity risk: `%n$` tokens must be preserved exactly in translations.
  - Security-sensitive prompts (SSH host key verification, access-denied/auth messages) require precise wording to avoid operator mistakes.
  - Chunk is partial; completeness/quality assessment for whole file requires remaining chunks.

- **Study notes**
  - Prioritize translation/review by impact buckets:
    1. Security/auth prompts and destructive action messages.
    2. CLI usage/help for `virsh`/`virt-admin`.
    3. Frequent runtime failures (qemu/network/storage validation errors).
  - Validate with `msgfmt --check-format` and placeholder audits before shipping locale updates.

### Chunk 2: `chunk-43bb1d7aa137-00002-of-00005`

## `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk `43bb1d7aa137-00002-of-00005`)

- **Purpose:** This chunk is part of libvirt’s Traditional Chinese gettext catalog. It maps English `msgid` runtime/CLI strings to `msgstr` translations for user-facing errors, status output, and command help.
- **What appears in this slice:** Mostly `F`–`T` range strings, including:
  - Failure/error diagnostics (`Failed to...`, `Invalid...`, `Missing...`, `No ...`)
  - Capability/constraint checks (QEMU/driver/platform support limits)
  - `virsh`/`virt-admin` command help and table labels
  - Authorization policy text from `org.libvirt.api.policy.in`
  - Migration, storage, network, CPU/NUMA, PCI, security/TLS/SSH messages
- **Important symbols/config details:**
  - Positional format placeholders like `%1$s`, `%2$d`, `%1$llu` and `#, c-format` markers are pervasive and must stay type/order-correct in translation.
  - Source references (`#: src/...`, `tools/...`) tie each message to code locations and indicate broad cross-module usage.
  - Many `msgstr` entries in this excerpt are empty, meaning untranslated in this catalog segment.
- **Dependencies:** Standard GNU gettext PO flow (`xgettext/msgmerge/msgfmt`) plus libvirt’s i18n loading at runtime based on locale (e.g., `zh_Hant`).
- **Integration role:** Central localization artifact consumed by libvirt daemons/tools so the same internal error/help strings can be rendered in Traditional Chinese across drivers (QEMU, libxl, lxc, network, storage, RPC, security).
- **Risks in this chunk:**
  - Empty `msgstr` leads to English fallback and inconsistent UX.
  - Placeholder mismatch can cause format/runtime issues or broken output.
  - Multi-line/help text and punctuation/newline handling can drift from source intent.
  - Security/authorization and operational error strings require precise wording; mistranslation can mislead operators.
- **Study notes:**
  - This chunk is strongly operations-heavy (migration, device addressing, policy/auth, driver capability gating).
  - Repeated structural patterns (`Invalid ...`, `Missing ...`, `Only ... supported`) suggest good candidates for terminology consistency checks across the full PO.
  - High-value review targets are `c-format` entries and policy/authorization strings first.

### Chunk 3: `chunk-43bb1d7aa137-00003-of-00005`

## `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk `00003/00005`)

- **Purpose**
  - Traditional Chinese gettext catalog segment for libvirt user-facing text: daemon/driver errors, validation failures, and `virsh`/`virt-admin` command help strings.

- **Important symbols/config**
  - PO primitives: `msgid` (English source), `msgstr` (translation target), `#:` source references, and `#, c-format` markers.
  - This chunk is dominated by `msgstr ""` entries (untranslated in this slice).
  - High placeholder density (`%1$s`, `%2$d`, etc.) means positional format preservation is required.

- **Dependencies**
  - Upstream strings come from many components referenced in `#:` paths: `src/qemu/*`, `src/lxc/*`, `src/rpc/*`, `src/util/*`, `src/conf/*`, `src/vbox/*`, `tools/virsh-*`, etc.
  - Runtime dependency is gettext/libintl; build-time validation typically via `msgfmt` format checks.

- **Integration role**
  - Bridges core C modules and CLI tools to localized output.
  - Covers broad operational flows: migration, storage, networking, device hotplug, snapshots/checkpoints, auth/TLS/SASL, cgroups, and capability validation.
  - Includes both hard errors (`Unable to...`, `cannot...`, `Unsupported...`) and operator guidance/help (`Usage:`, command descriptions/options).

- **Risks**
  - Empty `msgstr` causes English fallback and inconsistent UX for zh_Hant users.
  - `c-format` placeholder mismatch can cause runtime formatting errors or broken diagnostics.
  - Terminology drift risk is high due to repeated near-duplicate error families (“Unable to…”, “cannot…”, “Unknown…”).

- **Study notes**
  - This slice is error-heavy and infrastructure-focused; useful for mapping libvirt failure surfaces by subsystem.
  - Source references can be mined to build a cross-module error taxonomy (QEMU, LXC, RPC, storage, network).
  - Prioritize translation QA for high-frequency operator paths: migration flags/URI handling, disk/snapshot workflows, authentication, and virsh command help.

### Chunk 4: `chunk-43bb1d7aa137-00004-of-00005`

## File: `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk `43bb1d7aa137-00004-of-00005`)

### Purpose
This chunk is part of libvirt’s Traditional Chinese gettext catalog. It maps English runtime/UI strings (`msgid`) to Traditional Chinese translations (`msgstr`), covering daemon errors, driver validation failures, and `virsh`/`virt-admin` CLI help and event output.

### Important symbols and configuration surface
- PO primitives: `msgid`, `msgstr`, source refs `#:` and formatting flags like `#, c-format`.
- Positional format placeholders are heavily used (`%1$s`, `%2$d`, `%1$llu`), plus embedded newlines in multi-line event text.
- Major semantic clusters in this chunk:
  - Domain/network/node/pool/secret event messages (`event '...' for domain ...`).
  - Validation failures (`invalid ...`, `missing ...`, `only ... supported`).
  - Migration/snapshot/hotplug constraints (live/offline migration, internal/external snapshots, post-copy, iothreads, hostdev, TPM, NVRAM).
  - Storage/backend protocol errors (RBD, iSCSI, NFS, Gluster, qcow2/raw constraints).
  - CLI option/help text for `virsh` commands.

### Dependencies
- GNU gettext runtime and locale selection (`zh_Hant`).
- Extraction pipeline from C sources (`xgettext`/build tooling) using source references to `src/*` and `tools/*`.
- Strong coupling to libvirt format-string contracts in C code (`c-format` placeholders must stay exact).

### Integration role
- User-facing localization layer for both:
  - CLI tools (`virsh`, `virt-admin`, `vsh`).
  - Core/libvirt driver error paths (QEMU, LXC, libxl, network/storage/node-device subsystems).
- Acts as a cross-module UX consistency layer: identical English error families become consistent translated terminology.

### Risks
- Many entries in this slice show empty `msgstr`, implying untranslated fallback to English.
- Placeholder mismatch risk is high due to positional specifiers and multiline formatting.
- Ambiguous short strings (`no`, `failed`, `internal`) need context-sensitive translation to avoid incorrect tone/meaning.
- Terminology drift risk across subsystems (e.g., snapshot vs checkpoint, hostdev vs interface, migration states).

### Study notes
- Treat this chunk as a taxonomy map of libvirt failure/validation surfaces; it’s useful for quickly identifying feature boundaries and unsupported combinations.
- Prioritize QA on:
  - `c-format` placeholder integrity.
  - Event message line breaks and indentation.
  - Highly repeated prefixes (`failed to`, `missing`, `invalid`, `only ... supported`) for translation consistency.

### Chunk 5: `chunk-43bb1d7aa137-00005-of-00005`

## CHUNK Research Notes: `sources/virtualization-containers/libvirt/po/zh_Hant.po` (chunk 5/5)

- **Purpose**: Traditional Chinese (`zh_Hant`) gettext catalog segment for libvirt, mapping English runtime/CLI strings (`msgid`) to localized strings (`msgstr`) for errors, validation failures, and command help.
- **What this chunk contains**: Late-alphabet slice (`re*` through `z*`) with dense coverage of:
  - QEMU/libvirt validation errors (`unsupported`, `unknown`, `unexpected`, capability checks).
  - Migration/storage/snapshot/vCPU/security/virtio/vhost/vTPM/vsock/network/firewall failure messages.
  - `virsh` / `virt-admin` command help text and option descriptions.
- **Important symbols/configuration**:
  - `#: path:line` source references tie each message to exact C/tooling locations.
  - `#, c-format` marks format-checked strings with positional placeholders like `%1$s`, `%2$d`.
  - Many strings reference concrete feature gates/flags (for example `VIR_MIGRATE_*`, TLS, post-copy, QEMU binary capability checks), which must remain semantically precise in translation.
- **Dependencies**:
  - GNU gettext workflow (`po` catalogs, extraction/merge/compile).
  - Upstream libvirt components that emit these messages (`src/qemu/*`, `src/conf/*`, `src/remote/*`, `tools/virsh-*`, `tools/virt-admin.c`).
- **Integration role**: User-facing localization layer for libvirt daemon/API and CLI tools; this file directly affects operational diagnostics, troubleshooting clarity, and command discoverability for Traditional Chinese users.
- **Risks in this chunk**:
  - Most `msgstr` entries shown are empty, so UI likely falls back to English for many critical paths.
  - High placeholder-density messages are fragile; translation mistakes in `%N$` specifiers can cause runtime formatting issues or misleading output.
  - Security/migration/storage errors are operationally sensitive; ambiguous translation would increase incident/debug time.
- **Study notes**:
  - Strong concentration of “capability/compatibility guardrail” messages indicates libvirt’s heavy runtime validation model.
  - Error taxonomy here is useful for building a troubleshooting index by domain: migration, storage pools/volumes, snapshots/checkpoints, network filters, security labeling, device hotplug, and QEMU feature negotiation.
  - Prioritize translation QA on `c-format` + high-frequency operator workflows (`virsh domain/network/pool/volume` paths).
