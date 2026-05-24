# Research: sources/base-system/cryptsetup/misc/fedora/cryptsetup.spec

Source group: `group-001267-9b8a49881586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/misc/fedora/cryptsetup.spec`

### Purpose
Fedora RPM spec for packaging `cryptsetup` 2.9.0 and splitting it into runtime, library, development, and feature-specific subpackages (`veritysetup`, `integritysetup`, `ssh-token`). It defines build flags, dependency policy, installed artifacts, and compatibility metadata (`Provides/Obsoletes`).

### Important symbols and configuration
- Core metadata: `Name: cryptsetup`, `Version: 2.9.0`, `Release: 1%{?dist}`.
- Licensing is composite and explicit about OpenSSL exception handling.
- `%global upstream_version %{version_no_tilde}` plus `Source0` pinned to `v2.8/...cryptsetup-%{upstream_version}.tar.xz` path pattern (notably directory/version coupling risk).
- Build config:
  - `./autogen.sh` then `%configure --enable-fips --enable-pwquality --enable-asciidoc`
  - Manual pages forcibly regenerated (`rm -f man/*.8`), requiring `asciidoctor`.
- Compatibility metadata:
  - `Obsoletes: %{name}-reencrypt <= %{version}`
  - `Provides: %{name}-reencrypt = %{version}`

### Dependencies
- Build-time: autotools toolchain, gettext, OpenSSL, `device-mapper`, `libuuid`, `json-c`, `libpwquality`, `libblkid`, `libssh`, `asciidoctor`.
- Runtime:
  - Main package requires exact-matched `cryptsetup-libs`.
  - `libpwquality >= 1.2.0`.
  - Subpackages (`veritysetup`, `integritysetup`, `ssh-token`) require matched `cryptsetup-libs`.
- Devel package ties to exact `cryptsetup-libs%{?_isa}` and `pkgconfig`.

### Integration role
- Acts as Fedora downstream integration layer between upstream cryptsetup source and distro policy:
  - Enables security-relevant features (`--enable-fips`, password quality checks).
  - Exposes separate operational tools (`cryptsetup`, `veritysetup`, `integritysetup`) as independently installable units.
  - Installs token plugin into `%{_libdir}/cryptsetup/` and prepares runtime dirs/tmpfiles (`/run/cryptsetup` ghost dir, tmpfiles conf).
  - Handles localization payload with `%find_lang cryptsetup`.
  - Registers shared library post-install hooks via `%ldconfig_scriptlets -n cryptsetup-libs`.

### Risks / maintenance concerns
- `Source0` path uses `v2.8` directory while package version is `2.9.0`; if upstream CDN layout changes, source fetch can break.
- Forced manpage regeneration increases reproducibility sensitivity to toolchain/version differences (`asciidoctor`, doc toolchain).
- Enabling FIPS/pwquality can create behavior divergence vs upstream defaults and may surface environment-specific failures.
- Exact-version runtime dependency coupling (`cryptsetup-libs = %{version}-%{release}`) is safe for ABI sync but strict for partial upgrades.

### Study notes
- Useful to compare with Debian packaging to understand cross-distro feature toggles (especially FIPS and token plugins).
- Track `%files libs` content for plugin/runtime directory conventions and how token modules are discovered.
- Check upstream release notes when bumping version: verify source URL pattern, new optional deps, and subpackage split validity.


