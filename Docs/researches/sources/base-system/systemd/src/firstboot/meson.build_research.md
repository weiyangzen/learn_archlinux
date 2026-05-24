# Research: sources/base-system/systemd/src/firstboot/meson.build

Source group: `group-008637-cc59d77c150d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/firstboot/firstboot.c`

- **Purpose**
  - Implements `systemd-firstboot`: initial provisioning for a host root or offline image root.
  - Configures first-boot state for locale, keymap, timezone, hostname, root account, kernel cmdline, machine-id, and machine tags.
  - Supports three input channels: CLI flags, credentials (`read_credential`/`get_credential_user_password`), and interactive prompts.

- **Important symbols / configuration**
  - Global arg state: `arg_*` variables (target root/image, prompt/copy toggles, credentials, reset/force behavior, UI toggles like `arg_welcome`, `arg_chrome`, `arg_mute_console`).
  - Main flow: `run()` → `parse_argv()` → optional image mount → per-domain `process_*()` calls.
  - File-gating logic: `should_configure()` determines whether config files are missing/unprovisioned or should be overwritten (`--force`).
  - Prompt helpers: `prompt_locale`, `prompt_keymap`, `prompt_timezone`, `prompt_hostname`, `prompt_root_password`, `prompt_root_shell`.
  - Write paths:
    - `/etc/locale.conf`, `/etc/vconsole.conf`, `/etc/localtime`, `/etc/hostname`
    - `/etc/passwd`, `/etc/shadow`
    - `/etc/kernel/cmdline`, `/etc/machine-id`, `/etc/machine-info`
  - Safety/atomicity: `chase_and_open_parent_at`, `O_NOFOLLOW`, temp+rename writes, lock file for passwd edits, regular-file verification for passwd/shadow.
  - CLI constraints:
    - `--root` and `--image` are mutually exclusive.
    - `--delete-root-password` conflicts with other root password sources.
    - `--machine-id` setup requires `--root` or `--image` unless `--force`.

- **Dependencies**
  - Heavy internal systemd utility stack: file/path helpers, locale/kbd/timezone/hostname validators, credential and password helpers, bus utilities, image dissection/mounting, terminal/prompt UI, MAC/label helpers.
  - Runtime service integration via D-Bus:
    - `reload_system_manager()` after locale write (host mode).
    - `reload_vconsole()` by restarting `systemd-vconsole-setup.service` (host mode).

- **Integration role**
  - Built as a standalone system utility but tightly coupled to systemd runtime and provisioning pipeline.
  - Works both online (host root) and offline (mounted disk image), with behavior differences for validation and post-write reloads.
  - Uses kernel cmdline `systemd.firstboot=` to suppress prompts when running on host without `--root/--image`.

- **Risks / edge cases**
  - Root account handling is security-critical; incorrect credential source or hash/plaintext mode (`arg_root_password_is_hashed`) can misconfigure auth.
  - `--force` can overwrite existing settings, including account files.
  - In image/offline mode, validation rules differ (e.g., locale/keymap installed-vs-valid checks), which can produce different acceptance behavior.
  - Prompt/UI code interacts with console state (`mute_console`, Plymouth, terminal reset); failures are mostly non-fatal but can affect UX.
  - `process_reset()` removes key config files; combined workflows require care to avoid accidental destructive reprovisioning.

- **Study notes**
  - Good entry points for deeper tracing: `run()`, `parse_argv()`, `should_configure()`, `process_root_account()`.
  - For auth-path auditing, follow `prompt_root_password()` → `hash_password()` → `write_root_passwd()`/`write_root_shadow()`.
  - For offline-image behavior, inspect `mount_image_privately_interactively()` flags and `dir_fd_is_root()` usage in validators/copy branches.

## `sources/base-system/systemd/src/firstboot/meson.build`

- **Purpose**
  - Registers the `systemd-firstboot` executable in Meson build metadata.

- **Important symbols / configuration**
  - Adds one executable template entry:
    - `name: systemd-firstboot`
    - `public: true`
    - `conditions: ['ENABLE_FIRSTBOOT']`
    - `sources: firstboot.c`

- **Dependencies**
  - Depends on surrounding build system variables (`executables`, `executable_template`) and feature toggle `ENABLE_FIRSTBOOT`.

- **Integration role**
  - Build-time gate: binary is only produced when firstboot support is enabled.
  - Exposes tool as public executable in the systemd build output/install set.

- **Risks / study notes**
  - Primary risk is build-configuration drift: if `ENABLE_FIRSTBOOT` is off, source changes won’t be exercised in packaged builds.
  - Minimal file; most behavior is controlled in `firstboot.c` and global meson options.

