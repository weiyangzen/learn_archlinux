# Research: sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-config/bits-cfg.txt

Source group: `group-036827-68183bef809f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/functional/acpi-bits/bits-config/bits-cfg.txt`

**Purpose**
- Defines runtime behavior for BITS (BIOS Implementation Test Suite) in this QEMU functional test area.
- Primarily controls whether BITS runs interactively or in batch mode and which batch operations execute automatically.

**Important symbols / configuration**
- `[bits]`: Main config section.
- `batch` key:
  - Empty/unset (`# batch =`) means batch mode disabled.
  - Active value in this file: `batch = test acpi smbios`.
- Documented batch keywords:
  - `test`: run full BITS testsuite.
  - `acpi`: dump ACPI structures.
  - `smbios`: dump SMBIOS structures.
- Comments note parsing/usage is implemented in `boot/python/init.py` inside the BITS zip (external to this snippet).

**Dependencies**
- Depends on BITS runtime/parser honoring this INI-style file.
- Depends on support for `test`, `acpi`, `smbios` operations in the BITS environment.
- In practice, outputs/log persistence relies on BITS batch-log save behavior.

**Integration role**
- Acts as a test harness input for QEMU ACPI/firmware functional validation flows.
- Enables deterministic automation by running all three operations in one boot/run, useful for CI-like execution and artifact capture.

**Risks / caveats**
- Running all batch actions can increase runtime and output volume.
- ACPI/SMBIOS dumps may vary across firmware/machine configs, causing noisy diffs if not normalized.
- Coupling to external parser logic (`boot/python/init.py`) means behavior changes there can silently change test semantics.

**Study notes**
- If researching failures, verify:
  1. How `batch` tokens are split/validated in BITS parser.
  2. Where logs are written and how callers collect them.
  3. Whether test expectations treat ACPI/SMBIOS output as strict golden files or informational artifacts.

