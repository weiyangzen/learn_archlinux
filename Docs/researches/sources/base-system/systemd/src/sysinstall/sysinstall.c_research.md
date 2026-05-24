# Research: sources/base-system/systemd/src/sysinstall/sysinstall.c

Source group: `group-008840-c2f6c632dcb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/sysinstall/meson.build`

**Purpose**
- Registers the `systemd-sysinstall` executable in systemd’s Meson build graph.

**Important Symbols / Configuration**
- `executables += [ executable_template + { ... } ]`: uses shared template metadata.
- `'name': 'systemd-sysinstall'`: output binary name.
- `'public': true`: marks it as a public-facing installed tool.
- `'conditions': ['ENABLE_SYSINSTALL']`: build is feature-gated.
- `'sources': files('sysinstall.c')`: single translation unit entrypoint.

**Dependencies**
- Build-time dependency on the `ENABLE_SYSINSTALL` option and whatever `executable_template` injects (compiler/link flags, install settings).

**Integration Role**
- Connects the sysinstall code to the overall systemd build only when sysinstall support is enabled.

**Risks**
- If `ENABLE_SYSINSTALL` is off, no binary is produced (expected, but easy to miss in packaging/tests).
- Single-source declaration means missing/renamed `sysinstall.c` breaks build immediately.

**Study Notes**
- This file is intentionally minimal; most behavior is centralized in systemd’s shared Meson templates and `sysinstall.c`.

---

## `sources/base-system/systemd/src/sysinstall/sysinstall.c`

**Purpose**
- Implements `systemd-sysinstall`: interactive/non-interactive OS installation onto a target block device, including partitioning (`systemd-repart`), kernel/link setup (`bootctl`), credential propagation/encryption (`systemd-creds`), optional EFI variable writes, and optional reboot.

**Important Symbols / Configuration**
- Global args/state:
  - Device/flow: `arg_node`, `arg_erase` (tri-state), `arg_confirm`, `arg_summary`, `arg_reboot`.
  - Installer behavior: `arg_welcome`, `arg_chrome`, `arg_mute_console`.
  - Boot handling: `arg_touch_variables` (tri-state), `arg_kernel_image`.
  - Content/config: `arg_definitions`, `arg_credentials`, `arg_copy_locale/keymap/timezone`.
- CLI parser: `parse_argv()` with many `OPTION_LONG(...)` handlers.
- Core orchestration: `run()` + `DEFINE_MAIN_FUNCTION(run)`.
- Repart IPC:
  - `connect_to_repart()`, `acquire_device_list()`, `invoke_repart()`, `validate_run()`.
  - Calls: `io.systemd.Repart.ListCandidateDevices`, `io.systemd.Repart.Run`.
- Bootctl IPC:
  - `connect_to_bootctl()`, `invoke_bootctl_link()`, `invoke_bootctl_install()`.
  - Calls: `io.systemd.BootControl.Link`, `io.systemd.BootControl.Install`.
- Credentials:
  - Read host settings into firstboot creds: `read_credentials()` subtree.
  - Encrypt via `systemd-creds`: `encrypt_one_credential()` / `encrypt_credentials()`.
- UX:
  - Prompt helpers: `prompt_block_device`, `prompt_erase`, `prompt_touch_variables`, `prompt_confirm`.
  - Summary table: `show_summary()`.
  - Welcome/chrome/end marker: `print_welcome()`, `chrome_show/hide`, `end_marker()`.

**Dependencies**
- Heavy internal systemd utility stack (`prompt-util`, `image-policy`, `mount-util`, `json-util`, `varlink-util`, `machine-credential`, `efi-*`, etc.).
- External binaries launched via varlink exec:
  - `systemd-repart`
  - `bootctl`
  - `systemd-creds`
- Runtime services/interfaces:
  - Varlink endpoint `/run/systemd/io.systemd.Shutdown` for reboot.
  - EFI variables and ESP/XBOOTLDR probing for kernel discovery.
  - Block device nodes and partition mounting support.

**Integration Role**
- Acts as a high-level installer coordinator, delegating domain work to existing systemd tools over varlink rather than re-implementing partitioning/boot/credential logic.
- Bridges user intent (prompts/flags) to:
  1. disk layout decisions and execution (`repart`),
  2. target image mounting/policy enforcement,
  3. kernel + bootloader installation (`bootctl`),
  4. first-boot personalization via encrypted credentials.

**Risks**
- Destructive operations:
  - `arg_erase` path can wipe data; safety relies on validation + prompts unless flags disable confirmation.
- Device selection hazards:
  - Candidate list is advisory; manual input accepted if it passes block-device checks.
- EFI/kernel coupling:
  - Auto kernel selection (`find_current_kernel`) depends on current boot EFI metadata; unusual boot environments may fail.
- IPC/tool availability:
  - Missing callout binaries or varlink failures abort install.
- Unmount robustness:
  - Unmount failures are warnings; process continues, leaving possible cleanup debt.
- Credential handling:
  - Encryption step is mandatory before boot linking; failure halts flow.
- Tri-state defaults:
  - `arg_erase` / `arg_touch_variables` auto/prompt behavior is subtle and could be misread by operators.

**Study Notes**
- Error mapping is deliberate: specific varlink errors become semantic errno (`ENOSPC`, `E2BIG`, `EHWPOISON`) to drive retry/prompt logic.
- `validate_run()` is key control logic: dry-run repart first, possibly escalates to erase requirement, then asks user.
- `image_policy` restricts what partitions are accepted/mounted, indicating security-aware install assumptions.
- The design is orchestration-first: most “real work” is delegated, making varlink contract stability critical.

