# Research: sources/arch-packaging/mkinitcpio/functions

## Purpose
Core bash function library for mkinitcpio build-time behavior: option parsing, module/file inclusion, dependency resolution, buildroot setup, and hook orchestration.

## Important symbols/config
- CLI parsing: `parseopts` supports short/long options with ambiguity handling.
- Kernel/compression helpers: `kver_x86`, `kver_generic`, `detect_compression`, `decompress_cat`, `_zboot_cat`, `_arm_zimage_cat`.
- Messaging/logging: `msg`, `warning`, `error`, `die`, with optional colors.
- Inclusion APIs used by hooks:
  - `add_module`, `add_all_modules`, `add_checked_modules`, symbol-based loaders.
  - `add_file`, `add_binary`, `add_symlink`, `add_dir`, `add_udev_rule`, `add_initcpio_binary`, `add_runscript`.
- Build orchestration: `initialize_buildroot`, `run_build_hook`, `parse_config`, `install_modules`, firmware and depmod integration.
- Safety gates: end-of-file guard only runs explicit function when invoked as `run_mkinitcpio_func`.

## Dependencies
- Depends heavily on host tools (`modinfo`, `depmod`, `ldd`, `find`, `cp`, `install`, compression tools).
- Reads runtime globals set by `mkinitcpio` (`_d_*`, `KERNELVERSION`, `BUILDROOT`, `_autodetect_cache`, etc.).

## Integration role
- This is the internal API surface for `install/*` hooks and primary implementation substrate for `mkinitcpio` and `lsinitcpio`.

## Risks
- Complex symlink/path handling and multi-format kernel parsing are bug-prone edge areas.
- Tool availability differences across distros can cause non-obvious failures.
- Extensive global-state coupling increases regression risk when adding new hooks/options.

## Study notes
- When extending hooks, prefer existing `add_*` helpers instead of ad hoc file/module logic.
- Symbol-based module discovery (`find_module_from_symbol`) is key for scalable driver inclusion.
