# Research: sources/base-system/systemd/factory/templates/vconsole.conf.in

Source group: `group-008428-848945274b4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/factory/templates/locale.conf.in`
- **Purpose:** Template for a fallback `/etc/locale.conf` shipped by systemd “factory” output.
- **Important symbols/config:** `LANG="{{ SYSTEMD_DEFAULT_LOCALE }}"` uses a Jinja placeholder resolved at build/generation time.
- **Dependencies:** Requires `jinja2_cmdline` rendering (wired in `meson.build`) and a provided `SYSTEMD_DEFAULT_LOCALE` value.
- **Integration role:** Produces installed `locale.conf` under factory `etc`, providing baseline locale when no site-specific config exists.
- **Risks:** If template rendering fails or variable is unset/mis-set, locale may be invalid or default unexpectedly.
- **Study notes:** Track where `SYSTEMD_DEFAULT_LOCALE` is defined in the broader build config to understand effective defaults.

## `sources/base-system/systemd/factory/templates/meson.build`
- **Purpose:** Build/install rules for factory template artifacts under `factorydir/etc`.
- **Important symbols/config:**  
  - `factory_etc_dir = factorydir / 'etc'`  
  - `custom_target(... locale.conf.in -> locale.conf ...)` via `jinja2_cmdline`  
  - `custom_target(... vconsole.conf.in -> vconsole.conf ...)` via `jinja2_cmdline`  
  - Conditional install of `nsswitch.conf` when `conf.get('ENABLE_NSS') == 1`.
- **Dependencies:** Meson build system, `jinja2_cmdline`, config object `conf`, and `factorydir`.
- **Integration role:** Central glue that materializes templated config files and controls whether NSS config is included.
- **Risks:** Build-time dependence on Jinja toolchain; `ENABLE_NSS` gating can silently change runtime name-service behavior.
- **Study notes:** Verify where `ENABLE_NSS` is set and how `factorydir` maps into final image/rootfs.

## `sources/base-system/systemd/factory/templates/nsswitch.conf`
- **Purpose:** Factory default NSS policy file defining lookup order for users/groups/hosts/services/etc.
- **Important symbols/config:**  
  - `passwd/group/shadow`: `files` plus `systemd` sources.  
  - `group`: `[SUCCESS=merge]` action for merging successful results.  
  - `hosts`: `mymachines resolve [!UNAVAIL=return] files myhostname dns` (prioritizes local/systemd sources before DNS fallback).
- **Dependencies:** NSS modules/providers corresponding to `systemd`, `resolve`, `mymachines`, `myhostname`, `dns`, `db`, `nis`, and local files.
- **Integration role:** Determines identity and hostname resolution semantics for systems using this factory baseline.
- **Risks:** Missing/unavailable NSS modules can alter lookup behavior; ordering choices can affect security, latency, and name resolution correctness.
- **Study notes:** Compare with distro-specific `nsswitch.conf` defaults to spot behavioral deltas (especially `hosts` and `group` lines).

## `sources/base-system/systemd/factory/templates/vconsole.conf.in`
- **Purpose:** Template for fallback `/etc/vconsole.conf`.
- **Important symbols/config:** Commented line `#KEYMAP={{ SYSTEMD_DEFAULT_KEYMAP }}` indicates optional default keymap injection point.
- **Dependencies:** Jinja rendering via Meson target; `SYSTEMD_DEFAULT_KEYMAP` variable availability.
- **Integration role:** Generates `vconsole.conf` in factory `etc`, but currently leaves keymap inactive by default due to comment.
- **Risks:** Commented default may lead to unset console keymap unless configured elsewhere; unexpected keyboard layout issues on console.
- **Study notes:** Check whether downstream build/profile uncomments or overrides keymap, and where console defaults are otherwise enforced.

