# Research: sources/base-system/systemd/src/udev/scsi_id/scsi_serial.c

Source group: `group-008878-e8505516053d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [README](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/README)
- Purpose: Minimal module description; `scsi_id` generates a unique SCSI identifier for a device.
- Important symbols/configuration: None; only contact metadata.
- Dependencies: None in-file.
- Integration role: Human-facing entry point for maintainers/users; confirms this directory’s functional intent.
- Risks: Documentation is sparse and likely outdated (old mailing list/contact), so behavior details must be derived from code.
- Study notes: Treat this as historical context only; rely on `.h/.c` files for actual semantics.

## [scsi.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi.h)
- Purpose: Low-level SCSI constants/structs shared by `scsi_id` logic, especially INQUIRY/VPD parsing and status handling.
- Important symbols/configuration:
  - `DEF_TIMEOUT`, `SENSE_BUFF_LEN`, `SCSI_INQ_BUFF_LEN`.
  - Descriptor typing enums as macros (`SCSI_ID_NAA`, `SCSI_ID_T10_VENDOR`, etc.).
  - `struct scsi_id_search_values` for page `0x83` matching strategy.
  - “True” SCSI status values (`SCSI_CHECK_CONDITION`, etc.).
- Dependencies: `<scsi/scsi.h>` and Linux SCSI ioctl ecosystem.
- Integration role: Defines protocol-level contract used heavily by [scsi_serial.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_serial.c).
- Risks: Macro-heavy constants can drift from kernel/spec expectations; misuse of legacy vs “true” status values can cause misclassification.
- Study notes: Map these IDs to SPC specs when verifying identifier selection logic.

## [scsi_id.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_id.c)
- Purpose: CLI/front controller for `scsi_id`; parses config/flags, probes device, prints serial or exported env variables.
- Important symbols/configuration:
  - Global runtime flags: `all_good`, `default_page_code`, `sg_version`, `reformat_serial`, `export`.
  - Config source: default `/etc/scsi_id.config` via `get_file_options()`.
  - Option handling: `-d/-f/-p/-s/-b/-g/-u/-v/-x`.
  - Validation helper: `scsi_string_is_valid()` guards exported WWN-like fields.
- Dependencies:
  - Internal systemd utilities (`option_parser`, logging, string sanitation, UTF-8 validation).
  - Backend APIs from [scsi_id.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_id.h): `scsi_std_inquiry()`, `scsi_get_serial()`.
- Integration role: User/udev-facing executable boundary translating device inquiry data into stable udev properties (`ID_*`).
- Risks:
  - Config parsing allows prefix matching (`startswith`) for vendor/model, so short patterns may overmatch.
  - Global mutable state may complicate reuse/testability.
  - Denylist/allowlist behavior (`good_dev`) can suppress IDs unexpectedly if config lines are wrong.
- Study notes: Priority for behavior tracing: `run()` -> `set_options()` -> `set_inq_values()` -> `per_dev_options()` -> `scsi_get_serial()` -> export/print path.

## [scsi_id.h](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_id.h)
- Purpose: Public interface and shared data model for `scsi_id` probe operations.
- Important symbols/configuration:
  - Size limits: `MAX_PATH_LEN`, `MAX_ATTR_LEN`, `MAX_SERIAL_LEN`, `MAX_BUFFER_LEN`.
  - `struct scsi_id_device` containing inquiry identity fields plus derived IDs (`serial`, `wwn`, `tgpt_group`, etc.).
  - `enum page_code` (`PAGE_80`, `PAGE_83`, `PAGE_83_PRE_SPC3`, default unspecified).
  - API: `scsi_std_inquiry()`, `scsi_get_serial()`.
- Dependencies: `basic-forward.h` and backend implementation in [scsi_serial.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_serial.c).
- Integration role: Contract between CLI layer ([scsi_id.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_id.c)) and SCSI transport/parser layer.
- Risks: Fixed-size buffers require strict bounds discipline across all call sites; correctness depends on null-termination guarantees.
- Study notes: Use this header as the canonical schema when auditing output fields and memory safety.

## [scsi_serial.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/udev/scsi_id/scsi_serial.c)
- Purpose: Core transport + parsing engine for SCSI INQUIRY/VPD pages (0x00/0x80/0x83), producing serial/WWN/target-port identifiers.
- Important symbols/configuration:
  - `id_search_list[]`: priority order for descriptor selection in VPD `0x83`.
  - SG v3/v4 handling via `sg_io_hdr` and `sg_io_v4`; fallback from v4 to v3 on `EINVAL/ENOSYS`.
  - Error categorization: `sg_err_category_new()` and retry behavior (`SG_ERR_CAT_RETRY`, limited resend count).
  - Parsing functions: `check_fill_0x83_id()`, `check_fill_0x83_prespc3()`, `do_scsi_page80_inquiry()`, `do_scsi_page83_inquiry()`.
- Dependencies:
  - Kernel/user-space SCSI interfaces (`<linux/bsg.h>`, `<scsi/sg.h>`, `SG_IO ioctl`).
  - systemd utility helpers (`memzero`, logging, random backoff, formatting helpers).
- Integration role: Implements `scsi_std_inquiry()` and `scsi_get_serial()` used by `scsi_id` front-end; this file determines identifier stability/quality.
- Risks:
  - Device firmware quirks and malformed page lengths require defensive parsing; mistakes can cause wrong IDs or truncated parsing.
  - Identifier choice can vary for non-compliant devices (noted in comments), impacting persistent naming stability.
  - Retry/timeouts are heuristic (`retry=3`, EBUSY reopen loop), so behavior may vary under transport issues.
- Study notes:
  - For debugging ID mismatches, inspect descriptor walk in `do_scsi_page83_inquiry()` and the priority table first.
  - Pre-SPC3 fallback path is special-cased for legacy EMC-style responses; verify this branch when legacy arrays are involved.


