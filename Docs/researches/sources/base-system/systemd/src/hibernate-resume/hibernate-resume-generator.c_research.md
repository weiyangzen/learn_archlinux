# Research: sources/base-system/systemd/src/hibernate-resume/hibernate-resume-generator.c

Source group: `group-008645-941ede0ae089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/hibernate-resume/hibernate-resume-config.c`

- **Purpose:** Collects hibernation resume location from two sources (kernel cmdline and EFI `HibernateLocation` variable), validates, and chooses effective `device+offset`.
- **Important symbols/configuration:** `KernelHibernateLocation`, `EFIHibernateLocation`, `HibernateInfo`; `get_kernel_hibernate_location()`, `get_efi_hibernate_location()`, `acquire_hibernate_info()`, `compare_hibernate_location_and_warn()`. `ENABLE_EFI` gates EFI parsing/validation logic.
- **Dependencies:** cmdline parsing (`proc_cmdline_parse`), device normalization (`fstab_node_to_udev_node`), os-release parsing (`parse_os_release`), EFI var read (`efi_get_variable_string`), JSON parse/dispatch (`sd_json_parse`, `sd_json_dispatch`), device identity check (`devnode_same`).
- **Integration role:** Shared config backend used by both the generator and the runtime binary; central place where precedence is defined (`cmdline` first, else EFI).
- **Risks/behavioral edges:**  
  - `resume_offset` without `resume` is rejected.  
  - EFI metadata mismatch (`ID`/`IMAGE_ID`) causes skip, not hard failure.  
  - Cmdline/EFI mismatch only warns and proceeds with cmdline values.  
  - If neither source exists, returns `-ENODEV`.
- **Study notes:** JSON dispatch table is strict on `uuid`/`offset` mandatory fields; `offset` is treated as uint64. EFI path is synthesized as `/dev/disk/by-uuid/<uuid>` after validation.

## `sources/base-system/systemd/src/hibernate-resume/hibernate-resume-config.h`

- **Purpose:** Public interface and structs for acquiring/holding resume metadata.
- **Important symbols/configuration:** `EFIHibernateLocation` (uuid/offset/auto_swap + OS/kernel metadata), `HibernateInfo` (effective `device`/`offset` + owned `cmdline`/`efi` pointers), `acquire_hibernate_info()`, `compare_hibernate_location_and_warn()`, cleanup helpers.
- **Dependencies:** `sd-id128.h` for UUID type, `shared-forward.h` for shared forward declarations/macros.
- **Integration role:** Contract between config implementation and both executables (`systemd-hibernate-resume` and generator).
- **Risks/behavioral edges:** `HibernateInfo.device` is a borrowed pointer into `cmdline`/`efi` storage; misuse after cleanup would be invalid.
- **Study notes:** Header comment clarifies `offset` units are memory pages, important when tracing kernel interface expectations.

## `sources/base-system/systemd/src/hibernate-resume/hibernate-resume-generator.c`

- **Purpose:** Initrd generator that wires systemd units/drop-ins so resume service waits for the correct device and starts early enough.
- **Important symbols/configuration:** `parse_proc_cmdline_item()` handles `resumeflags`, `rootflags`, `noresume`; `process_resume()` writes dependency/timeouts; `add_dissected_swap_cryptsetup()` conditionally creates `systemd-cryptsetup@swap.service` for `/dev/disk/by-designator/swap-luks`. `HAVE_LIBCRYPTSETUP` and measured-boot check (`efi_measured_os`) alter output.
- **Dependencies:** generator helpers (`generator_open_unit_file`, `write_drop_in_format`, `generator_add_symlink`), unit name conversion (`unit_name_from_path`), initrd detection (`in_initrd`), soft reboot detection (`generator_soft_rebooted`), shared config acquisition.
- **Integration role:** Translates discovered resume metadata into boot-time unit graph (`sysinit.target` wants `systemd-hibernate-resume.service`) and device timeout policy.
- **Risks/behavioral edges:**  
  - Outside initrd or soft-rebooted initrd: exits without resume setup.  
  - If timeout flags absent, fallback timeout differs by source (`infinity` for explicit cmdline vs `2min` for EFI-derived).  
  - Cryptsetup auto-generation only when source is EFI `auto_swap` and no explicit cmdline resume.
- **Study notes:** Uses `arg_resume_options ?: arg_root_options` as timeout option source, so `rootflags` can indirectly affect resume-device wait settings.

## `sources/base-system/systemd/src/hibernate-resume/hibernate-resume.c`

- **Purpose:** Runtime tool that actually writes resume target info to kernel interface and attempts resume.
- **Important symbols/configuration:** CLI supports `[DEVICE [OFFSET]]` and `--clear`; `setup_hibernate_info_and_warn()` acquires metadata + mismatch warnings; `action_clear()` validates current EFI hibernate var before clearing.
- **Dependencies:** shared config module, initrd guard (`in_initrd`), block-device validation (`stat`, `stat_verify_block`), kernel resume trigger (`write_resume_config`), EFI clear helper (`clear_efi_hibernate_location_and_warn`).
- **Integration role:** Final execution step after generator/service activation; can also be manually invoked with explicit device/offset.
- **Risks/behavioral edges:**  
  - Refuses resume initiation outside initrd.  
  - `--clear` rejects extra positional args.  
  - On resume write failure, boot continues with warning/info log (non-fatal path).  
  - If auto-discovered EFI entry exists, it is cleared opportunistically after setup attempt.
- **Study notes:** When explicit args are passed, discovery/validation of cmdline/EFI is bypassed except normal device/stat checks; offset parsing uses `safe_atou64`.

## `sources/base-system/systemd/src/hibernate-resume/meson.build`

- **Purpose:** Build wiring for hibernate-resume components.
- **Important symbols/configuration:** Build gate `conf.get('ENABLE_HIBERNATE') != 1` skips subdir. Defines two executables: `systemd-hibernate-resume` and `systemd-hibernate-resume-generator`.
- **Dependencies:** Generator target reuses objects from `systemd-hibernate-resume` via `'objects': ['systemd-hibernate-resume']`; config code is supplied via `'extract': files('hibernate-resume-config.c')` in the main binary template.
- **Integration role:** Ensures both runtime tool and generator are built together only when hibernation support is enabled.
- **Risks/behavioral edges:** Feature availability is compile-time dependent; missing `ENABLE_HIBERNATE` entirely removes this subsystem from build outputs.
- **Study notes:** The shared config implementation is intentionally factored for reuse by both executables, reflected in Meson target composition.

