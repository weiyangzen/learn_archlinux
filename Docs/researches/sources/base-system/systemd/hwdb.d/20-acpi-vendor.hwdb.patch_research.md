# Research: sources/base-system/systemd/hwdb.d/20-acpi-vendor.hwdb.patch

Source group: `group-008429-72bfe1fef79e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/hwdb.d/.gitattributes`
- **Purpose**: Git attribute overrides for generated/reference data files in this directory.
- **Important config**:
  - `/*.txt -whitespace`
  - `/pci.ids -whitespace`
  These disable whitespace error checks for those paths.
- **Dependencies**: Git attributes engine only; no runtime systemd dependency.
- **Integration role**: Keeps large imported data files from triggering whitespace-noise in diffs/CI hooks.
- **Risks**: Can hide genuinely bad whitespace edits in those files.
- **Study notes**: Treat these files as upstream/imported datasets where formatting churn is expected.

### `sources/base-system/systemd/hwdb.d/.gitignore`
- **Purpose**: Ignore generated/import base file `20-acpi-vendor.hwdb.base`.
- **Important config**:
  - `/20-acpi-vendor.hwdb.base`
- **Dependencies**: Git ignore behavior.
- **Integration role**: Supports a patch-based workflow where `.base` is local build/import input and only curated outputs are tracked.
- **Risks**: If base regeneration changes unexpectedly, drift may be missed unless patch refresh is part of workflow.
- **Study notes**: This strongly implies: import upstream base -> apply local patch -> track final `.hwdb` + `.patch`.

### `sources/base-system/systemd/hwdb.d/20-acpi-vendor.hwdb`
- **Purpose**: ACPI vendor ID mapping database for systemd hwdb/udev, setting `ID_VENDOR_FROM_DATABASE` from ACPI IDs.
- **Important symbols/configuration**:
  - Match key format: `acpi:<PNP/ACPI pattern>:` (glob-like patterns, sometimes character classes, e.g. `ACP[0-9A-F]*`).
  - Assigned property: `ID_VENDOR_FROM_DATABASE=<Vendor Name>`.
  - Header states source imports from UEFI exports plus additional external additions.
- **Dependencies**:
  - Consumed by systemd hwdb tooling (compile/query) and udev property resolution.
  - Semantics depend on hwdb matching/override order for duplicate keys.
- **Integration role**: Improves hardware identification quality in userspace logs, diagnostics, and device metadata by mapping firmware IDs to human-readable vendors.
- **Risks**:
  - **Duplicate/conflicting IDs** exist (example: `AXE*` mapped to two vendors; `LED*` appears twice). Effective result depends on match precedence/order.
  - **Formatting/syntax anomalies** exist (e.g. `acpi:UND*`, `acpi:UNE*`, `acpi:UNF*` lines shown without trailing `:` unlike normal entries), which may affect parsing/matching.
  - Very large static table: easy to introduce subtle regressions during manual edits.
- **Study notes**:
  - Validate with `systemd-hwdb` compile/query tests after edits.
  - Audit duplicates and malformed patterns before downstream release.

### `sources/base-system/systemd/hwdb.d/20-acpi-vendor.hwdb.patch`
- **Purpose**: Downstream patch transforming `20-acpi-vendor.hwdb.base` into repository-tracked `20-acpi-vendor.hwdb`.
- **Important changes captured**:
  - Adds header note about “various additions from other sources.”
  - Adds many vendor entries (e.g. `AAC`, `ABP`, `AMW`, `AOC`, `APA`, etc.).
  - Corrects/normalizes mappings (e.g. `AUO -> AU Optronics`, `GSM -> LG Electronics`, `WYS -> Wyse Technology`).
  - Removes several `"DO NOT USE - ..."` aliases.
  - Alters pattern specificity (`ACP*` -> `ACP[0-9A-F]*`).
  - Introduces/retains duplicate keys in some cases.
- **Dependencies**:
  - Patch application workflow (`patch`/`git apply`-style).
  - Assumes a specific `.base` content version; line offsets are tied to that snapshot.
- **Integration role**: Encodes local policy/data curation as a reproducible delta rather than maintaining a fully hand-edited fork.
- **Risks**:
  - Upstream base drift can cause patch fuzz/failures.
  - Patch includes changes that may introduce parse inconsistencies (notably `UND/UNE/UNF` entries lacking `:` in patched output).
  - Duplicate-key insertions may create ambiguous final mappings.
- **Study notes**:
  - Rebase patch periodically against current upstream export.
  - Add an automated validation step: apply patch -> compile hwdb -> query spot checks for changed IDs.

