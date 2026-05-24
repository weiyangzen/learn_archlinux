# Research: sources/base-system/systemd/tmpfiles.d/user/20-systemd-varlink.conf

Source group: `group-009177-4c434092efed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/tmpfiles.d/user/20-systemd-varlink.conf`

**Purpose**
- Defines per-user `tmpfiles.d` rules to create a Varlink registry directory in user runtime space and register systemd Varlink service names via symlinks.

**Important symbols / configuration**
- `d %t/varlink/registry/ 0755`
  - `d` = ensure directory exists.
  - `%t` = user runtime directory placeholder (as interpreted by `tmpfiles.d`).
  - Mode `0755`.
- `L %t/varlink/registry/io.systemd.Unit ... ../../systemd/io.systemd.Manager`
- `L %t/varlink/registry/io.systemd.Manager ... ../../systemd/io.systemd.Manager`
  - `L` = create/update symlink.
  - Both names map into the same manager endpoint target.

**Dependencies**
- Depends on `systemd-tmpfiles` semantics (`tmpfiles.d(5)`).
- Depends on expected runtime path layout (`%t/...`) and existence/validity of `../../systemd/io.systemd.Manager` relative target.

**Integration role**
- Provides user-session discovery entries for Varlink interfaces (`io.systemd.Unit`, `io.systemd.Manager`) by populating `%t/varlink/registry`.
- Likely consumed by clients performing Varlink service lookup in the registry.

**Risks**
- Relative symlink target can break if runtime directory layout changes.
- If `%t` is unavailable or tmpfiles processing is skipped, registry entries won’t exist.
- Mode `0755` makes directory world-readable/executable within user runtime tree; acceptable only if intended by design.

**Study notes**
- Confirm at runtime how/when this file is applied in user sessions.
- Verify whether both interface names intentionally alias a single manager endpoint.

---

## `sources/base-system/systemd/tmpfiles.d/user/meson.build`

**Purpose**
- Build/install script for user tmpfiles configuration in this directory.

**Important symbols / configuration**
- `files = [ '20-systemd-varlink.conf' ]`: explicit manifest of installed tmpfiles snippets.
- `install_data(f, install_dir : usertmpfilesdir)`: installs each listed file into the user tmpfiles directory.
- Conditional:
  - `if install_sysconfdir`
  - `install_emptydir(sysconfdir / 'user-tmpfiles.d')`
  - Ensures admin override/drop-in directory exists under sysconf when enabled.

**Dependencies**
- Meson variables supplied by higher-level build definitions:
  - `usertmpfilesdir`
  - `install_sysconfdir`
  - `sysconfdir`

**Integration role**
- Connects source config (`20-systemd-varlink.conf`) to packaged/install tree.
- Prepares `/etc`-side user tmpfiles directory for local overrides without shipping extra files there.

**Risks**
- Misconfigured Meson variables could install to wrong path or skip expected override directory creation.
- Adding new tmpfiles snippets requires updating `files` list; omission silently drops install of new file.

**Study notes**
- Trace where `usertmpfilesdir` is defined to confirm final destination on target distros.
- Check packaging expectations for `user-tmpfiles.d` existence vs. lazy creation by admins/packages.

