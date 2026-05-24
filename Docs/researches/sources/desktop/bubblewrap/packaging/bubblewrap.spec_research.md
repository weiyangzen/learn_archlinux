# Research: sources/desktop/bubblewrap/packaging/bubblewrap.spec

Source group: `group-009643-fa34dc1fc137`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/bubblewrap/packaging/bubblewrap.spec`

**Purpose**
- RPM spec for packaging `bubblewrap` (`/usr/bin/bwrap`) from a fixed Git commit tarball.
- Targets deployment as a core runtime helper for unprivileged container execution, including compatibility paths for older RHEL behavior.

**Important symbols / configuration**
- `%global commit0` and `%global shortcommit0`: pin source to exact upstream commit (`66d12bb...`) and derive archive naming.
- `Version: 0`, `Release: 1%{?dist}`: commit-based snapshot packaging rather than tagged semantic release.
- `Source0`: pulls GitHub archive by commit from `projectatomic/bubblewrap`.
- `%build`:
  - runs `./autogen.sh` with `NOCONFIGURE=1` (bootstrap from autotools sources),
  - configures with `--with-priv-mode=none` and `--disable-silent-rules`.
- `%files`:
  - conditionally sets setuid bit (`4755`) for `bwrap` on `rhel <= 7`,
  - non-setuid install path for other targets.

**Dependencies**
- Build toolchain: `git`, `autoconf`, `automake`, `libtool`.
- Feature/system deps: `libcap-devel`, `pkgconfig(libselinux)`.
- Docs/manpage tooling: `libxslt`, `docbook-style-xsl`.

**Integration role**
- Acts as distro packaging glue between upstream source snapshot and RPM deliverables.
- Encodes platform-specific privilege model behavior (setuid fallback for older RHEL) that directly affects runtime security and functionality.
- Installs binary, man page, license/docs, and bash completion into standard RPM filesystem locations.

**Risks / maintenance concerns**
- Commit-pinned snapshot with `Version: 0` can reduce traceability vs official upstream release tags.
- Source host still points to `projectatomic` org path; repo/org movement would break fetch.
- Security-sensitive file mode branching (`setuid` on older RHEL) increases need for distro-specific audit/testing.
- Autotools bootstrap in build (`autogen.sh`) adds fragility if upstream build bootstrap requirements change.

**Study notes**
- This spec is intentionally conservative about privilege mode (`--with-priv-mode=none`) while preserving legacy setuid packaging where required.
- Good file to compare against newer distro specs for transitions from setuid to user namespaces and for SELinux/capability handling changes.

