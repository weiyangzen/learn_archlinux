# Research: sources/base-system/e2fsprogs/debian/e2fsprogs-udeb.lintian-overrides

Source group: `group-001496-0bc615dd8833`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/debian/copyright`
- **Purpose & integration:** DEP-5 machine-readable license manifest for Debian packaging; defines legal metadata for source/binary redistribution.
- **Key config/symbols:** Global `Files: *` GPL-2 baseline plus many per-path overrides (GPL-2+, LGPL-2, BSD variants, Apache-2, Expat, ISC, 0BSD, Kazlib, Latex2e, MIT-US-export note).
- **Dependencies:** Debian copyright format 1.0 conventions and `/usr/share/common-licenses/*` references.
- **Risks & study notes:** High compliance complexity (mixed licenses, special exceptions, historical notices, path-specific grants). Any file moves/renames require corresponding stanza maintenance.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsck-static.install`
- **Purpose & integration:** Installs static `e2fsck` binary and manpage into `e2fsck-static` package.
- **Key config/symbols:** `/sbin/e2fsck.static`, `/usr/share/man/man8/e2fsck.static*`.
- **Dependencies:** `dh_install` pattern expansion.
- **Risks & study notes:** Packaging drift risk if build path or manpage naming changes.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsck-static.preinst`
- **Purpose & integration:** Pre-install maintainer script for `e2fsck-static`; cleans legacy doc symlink during upgrades.
- **Key config/symbols:** `set -e`, `PKG=e2fsck-static`, removes `/usr/share/doc/$PKG` when it is a symlink.
- **Dependencies:** POSIX shell, `rm`, debhelper `#DEBHELPER#` injection.
- **Risks & study notes:** Minimal but upgrade-path sensitive; assumes symlink cleanup is safe and intentional.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs-l10n.install`
- **Purpose & integration:** Installs locale tree into `e2fsprogs-l10n`.
- **Key config/symbols:** `usr/share/locale`.
- **Dependencies:** debhelper install staging.
- **Risks & study notes:** Broad path may pull all translations; verify package split expectations.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs-udeb.install`
- **Purpose & integration:** Defines minimal payload for installer (`udeb`) variant.
- **Key config/symbols:** Includes `mke2fs.conf`, selected shared libs, and core binaries (`e2fsck`, `mke2fs`, `resize2fs`, etc.).
- **Dependencies:** Debian Installer udeb conventions, runtime libs from same source.
- **Risks & study notes:** Tight size/function balance; missing tool/lib here can break installer workflows.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs-udeb.lintian-overrides`
- **Purpose & integration:** Suppresses specific lintian warning for udeb SONAME/package-name mismatch.
- **Key config/symbols:** Override for `package-name-doesnt-match-sonames` listing `libcom-err2 libe2p2 libext2fs2 libss2`.
- **Dependencies:** lintian override mechanism.
- **Risks & study notes:** Can hide genuine renaming issues if library naming changes later.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs-udeb.shlibs.local`
- **Purpose & integration:** Forces specific dependency mapping for udeb shlib resolution.
- **Key config/symbols:** Maps `libblkid`, `libcom_err`, `libuuid`, `libext2fs`, `libe2p` to udeb packages, with comment forcing `libblkid1-udeb`.
- **Dependencies:** `dh_shlibdeps` with local shlibs file.
- **Risks & study notes:** Manual overrides can become stale vs real linkage.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.docs`
- **Purpose & integration:** Declares docs for main package.
- **Key config/symbols:** `README`.
- **Dependencies:** `dh_installdocs`.
- **Risks & study notes:** Low risk; only tracks one file.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.install`
- **Purpose & integration:** Main file manifest for `e2fsprogs` binary package.
- **Key config/symbols:** Uses `dh-exec` and architecture guards (`[linux-any]`), installs tools, manpages, `etc`, udev rules, and systemd units.
- **Dependencies:** `dh-exec` conditional syntax, systemd/udev directory variables (`${deb_*dir}`).
- **Risks & study notes:** Cross-OS conditional coverage is critical; path or manpage glob mistakes cause missing files or FTBFS.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.postinst`
- **Purpose & integration:** Post-install hook updating initramfs when initramfs-tools is present.
- **Key config/symbols:** Conditional `update-initramfs -u`; `#DEBHELPER#`.
- **Dependencies:** `/usr/sbin/update-initramfs`, `/etc/initramfs-tools/initramfs.conf`.
- **Risks & study notes:** Extra install-time cost; safe guard checks reduce failures.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.postinst.dh9`
- **Purpose & integration:** Legacy/custom postinst with explicit systemd timer handling not covered by old debhelper behavior.
- **Key config/symbols:** `update_svc()` helper, `deb-systemd-helper`, starts `e2scrub_all.timer` and reloads daemon.
- **Dependencies:** systemd runtime, debhelper helper tools.
- **Risks & study notes:** Old compatibility path; service state logic can be subtle during upgrades.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.postrm.dh9`
- **Purpose & integration:** Legacy/custom postrm managing initramfs and systemd timer/service disable/stop.
- **Key config/symbols:** Runs actions except on `upgrade`; masks/disables units through helper function.
- **Dependencies:** `deb-systemd-helper`, `deb-systemd-invoke`, `update-initramfs`.
- **Risks & study notes:** Remove/upgrade branching is fragile; incorrect branch handling can leave wrong service state.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.preinst`
- **Purpose & integration:** Pre-install cleanup for doc symlink during upgrades (main package).
- **Key config/symbols:** Same pattern as static package (`PKG=e2fsprogs`, symlink removal).
- **Dependencies:** shell + debhelper injection.
- **Risks & study notes:** Low; still upgrade-path specific.

### FILE: `sources/base-system/e2fsprogs/debian/e2fsprogs.shlibs.local`
- **Purpose & integration:** Local shlibs mapping for in-source dependencies.
- **Key config/symbols:** Pins `libext2fs` and `libe2p` to `libext2fs2t64 (= ${binary:Version})`.
- **Dependencies:** `dh_shlibdeps`.
- **Risks & study notes:** Tight version pinning ensures consistency but increases coupling between binary packages.

### FILE: `sources/base-system/e2fsprogs/debian/fuse-ext2`
- **Purpose & integration:** Compatibility wrapper translating old `fuse-ext2` CLI behavior to `fuse2fs`.
- **Key config/symbols:** Parses `-o` options (`ro`, `rw`, `rw+`, `force`, `silent`), defaults to read-only unless forced writable.
- **Dependencies:** `getopt`, `/usr/bin/fuse2fs`.
- **Risks & study notes:** Option semantics intentionally conservative; parser edge cases matter for mount behavior.

### FILE: `sources/base-system/e2fsprogs/debian/fuse-ext2.1`
- **Purpose & integration:** Manpage documenting wrapper compatibility and migration to `fuse2fs`.
- **Key config/symbols:** Clarifies special handling of `ro/rw/force/rw+` and option forwarding.
- **Dependencies:** mdoc/man formatting.
- **Risks & study notes:** Must stay aligned with wrapper script behavior to avoid operator confusion.

### FILE: `sources/base-system/e2fsprogs/debian/fuse2fs.install`
- **Purpose & integration:** Installs `fuse2fs`, its manpage, and wrapper artifacts into package.
- **Key config/symbols:** Installs upstream binary/man plus local `debian/fuse-ext2` and `fuse-ext2.1`.
- **Dependencies:** debhelper install with source path mapping.
- **Risks & study notes:** Wrapper/man duplication requires consistency with link mappings.

### FILE: `sources/base-system/e2fsprogs/debian/fuse2fs.links`
- **Purpose & integration:** Declares compatibility symlinks for command and manpage aliases.
- **Key config/symbols:** `fuse-ext2` ↔ `fuseext2`, `mount.fuse-ext2` aliases, and man section aliases.
- **Dependencies:** `dh_link`.
- **Risks & study notes:** Bad links break legacy tooling expectations.

### FILE: `sources/base-system/e2fsprogs/debian/fuse2fs.postinst`
- **Purpose & integration:** Postinst cleanup for temporary usr-merge (`DEP17 P1`) diversions for old upgrade paths.
- **Key config/symbols:** Version gate `< 1.47.2~rc1-1~`; removes diversions for `/sbin/mount.fuse-*`.
- **Dependencies:** `dpkg-divert`, `dpkg --compare-versions`.
- **Risks & study notes:** Time-bounded migration logic; stale guards after trixie could be technical debt.

### FILE: `sources/base-system/e2fsprogs/debian/fuse2fs.postrm`
- **Purpose & integration:** Mirrors diversion removal on remove/upgrade error paths for old versions.
- **Key config/symbols:** Complex `$1` condition set with same version gate and `dpkg-divert --remove`.
- **Dependencies:** dpkg maintainer-script semantics.
- **Risks & study notes:** Condition precedence in shell is easy to misread; verify behavior in each maintscript action.

### FILE: `sources/base-system/e2fsprogs/debian/fuse2fs.preinst`
- **Purpose & integration:** Adds usr-merge mitigation diversions on install/upgrade from older versions.
- **Key config/symbols:** Version gate `< 1.47.2~rc1-1~`; `dpkg-divert --add` on `/sbin/mount.fuse-*`.
- **Dependencies:** `dpkg-divert`.
- **Risks & study notes:** Must pair correctly with postinst/postrm removal to avoid leftover diversions.

### FILE: `sources/base-system/e2fsprogs/debian/gbp.conf`
- **Purpose & integration:** Git-buildpackage defaults for source workflow.
- **Key config/symbols:** `pristine-tar=True`, upstream tag format `v%(version)s`, `debian-branch=debian/master`.
- **Dependencies:** `gbp` tooling.
- **Risks & study notes:** Branch/tag policy mismatch can break maintainer release workflow.

### FILE: `sources/base-system/e2fsprogs/debian/libblkid-dev.install`
- **Purpose & integration:** Development package manifest for `libblkid`.
- **Key config/symbols:** Installs shared/static dev artifacts: headers, `.so.*`, man3, `blkid.pc`.
- **Dependencies:** debhelper multiarch wildcard paths.
- **Risks & study notes:** Ensure SONAME symlink and pkg-config files remain synchronized with upstream install layout.

### FILE: `sources/base-system/e2fsprogs/debian/libblkid1.install`
- **Purpose & integration:** Runtime package payload for `libblkid1`.
- **Key config/symbols:** `lib/*/libblkid*.so.*`.
- **Dependencies:** multiarch library staging.
- **Risks & study notes:** Broad glob may include unintended variants if upstream naming changes.

### FILE: `sources/base-system/e2fsprogs/debian/libblkid1.symbols`
- **Purpose & integration:** ABI contract for `libblkid1`; drives dependency minima.
- **Key config/symbols:** Exported symbols with version floors and `#MISSING` markers for expected-but-absent symbols.
- **Dependencies:** `dpkg-gensymbols`.
- **Risks & study notes:** `#MISSING` lines require deliberate tracking; symbol churn affects reverse dependency compatibility.

### FILE: `sources/base-system/e2fsprogs/debian/libcom-err2.install`
- **Purpose & integration:** Runtime package manifest for `libcom-err2`.
- **Key config/symbols:** `lib/*/libcom_err*.so.*`.
- **Dependencies:** debhelper install/multiarch.
- **Risks & study notes:** Straightforward; SONAME changes require synchronized package transitions.

### FILE: `sources/base-system/e2fsprogs/debian/libcom-err2.symbols`
- **Purpose & integration:** ABI symbol list for com_err library.
- **Key config/symbols:** `Build-Depends-Package: comerr-dev`; core symbols (`com_err`, hooks, error-table APIs) at `1.43.9`.
- **Dependencies:** symbol management via dpkg tools.
- **Risks & study notes:** Hook/global symbols are sensitive ABI surface; accidental removals are high impact.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs-dev.doc-base`
- **Purpose & integration:** Registers libext2fs documentation with Debian doc-base.
- **Key config/symbols:** Document metadata + HTML index under `/usr/share/doc/libext2fs2/html-info`.
- **Dependencies:** doc-base system.
- **Risks & study notes:** Paths must match installed docs; stale paths degrade doc discoverability.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs-dev.install`
- **Purpose & integration:** Dev package payload for `libext2fs` and `libe2p`.
- **Key config/symbols:** Installs `.so`, `.a`, headers, info docs, pkg-config files.
- **Dependencies:** multiarch install layout.
- **Risks & study notes:** Combines two dev interfaces in one package; watch for header/pkg-config split regressions.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs2t64.install`
- **Purpose & integration:** Runtime payload for `t64` transition package containing `libext2fs` and `libe2p` shared libs.
- **Key config/symbols:** `lib/*/libext2fs*.so.*` and `lib/*/libe2p*.so.*`.
- **Dependencies:** t64 ABI transition policy.
- **Risks & study notes:** Dual-lib package naming vs SONAME mismatch is intentional but transition-sensitive.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs2t64.lintian-overrides`
- **Purpose & integration:** Lintian override for intentional package-name/SONAME mismatch during transition.
- **Key config/symbols:** `package-name-doesnt-match-sonames libe2p2 libext2fs2`.
- **Dependencies:** lintian override semantics.
- **Risks & study notes:** Needs reevaluation after transition completion.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs2t64.postrm`
- **Purpose & integration:** Removes usr-merge diversions for key libs when package is removed.
- **Key config/symbols:** Loop over `e2p.so.2*` and `ext2fs.so.2*` under `/lib/#DEB_HOST_MULTIARCH#`.
- **Dependencies:** `dpkg-divert`; substvar replacement of `#DEB_HOST_MULTIARCH#`.
- **Risks & study notes:** Placeholder substitution correctness is critical; broken path leaves stale diversions.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs2t64.preinst`
- **Purpose & integration:** Adds matching diversions on install/upgrade for t64 transition mitigation.
- **Key config/symbols:** Same library list as postrm with `dpkg-divert --add`.
- **Dependencies:** dpkg maintscript execution ordering.
- **Risks & study notes:** Must remain paired with postrm; unmatched add/remove causes upgrade friction.

### FILE: `sources/base-system/e2fsprogs/debian/libext2fs2t64.symbols`
- **Purpose & integration:** Massive ABI definition for both `libe2p.so.2` and `libext2fs.so.2`.
- **Key config/symbols:** Thousands of exported symbols with version floors, including recent additions (`ext2fs_dec_nlink`, orphan-file, dirent helpers, IO helpers).
- **Dependencies:** `dpkg-gensymbols`, reverse-dependency ABI guarantees.
- **Risks & study notes:** Highest ABI-maintenance risk file in this set; symbol removals/renames are release-critical and need strict review.

### FILE: `sources/base-system/e2fsprogs/debian/libss2.install`
- **Purpose & integration:** Runtime package payload for `libss2`.
- **Key config/symbols:** `lib/*/libss*.so.*`.
- **Dependencies:** standard multiarch install mapping.
- **Risks & study notes:** Low complexity; SONAME transition handling still applies.

### FILE: `sources/base-system/e2fsprogs/debian/libss2.symbols`
- **Purpose & integration:** ABI contract for subsystem-command parsing library `libss`.
- **Key config/symbols:** `Build-Depends-Package: ss-dev`; symbols for invocation, parsing, pager, readline integration.
- **Dependencies:** dpkg symbols tooling.
- **Risks & study notes:** Interactive APIs and globals (`_ss_table`, pager state) are longstanding ABI points.

### FILE: `sources/base-system/e2fsprogs/debian/libuuid1.install`
- **Purpose & integration:** Runtime payload for `libuuid1`.
- **Key config/symbols:** `lib/*/libuuid*.so.*`.
- **Dependencies:** multiarch lib install.
- **Risks & study notes:** Must remain compatible with `uuid-runtime`/`uuid-dev` package split.

### FILE: `sources/base-system/e2fsprogs/debian/libuuid1.postinst`
- **Purpose & integration:** Ensures `libuuid` system user/group and state dir exist for runtime operations.
- **Key config/symbols:** Parses UID/GID ranges from `/etc/adduser.conf`, falls back to 100–999, creates `libuuid` user/group, enforces `/var/lib/libuuid` ownership/perms `2775`.
- **Dependencies:** `sed`, `getent`, `groupadd`, `useradd`, filesystem permissions.
- **Risks & study notes:** Maintscript account management is sensitive in minimal/chroot environments.

### FILE: `sources/base-system/e2fsprogs/debian/libuuid1.postrm`
- **Purpose & integration:** Cleanup on purge.
- **Key config/symbols:** Removes `/var/lib/libuuid` only on `purge`.
- **Dependencies:** maintscript action argument semantics.
- **Risks & study notes:** Data removal policy is conservative (purge-only), as expected.

### FILE: `sources/base-system/e2fsprogs/debian/libuuid1.symbols`
- **Purpose & integration:** ABI list for `libuuid1`.
- **Key config/symbols:** Core UUID APIs (`uuid_generate*`, parse/unparse, variant/type/time) with historical version floors.
- **Dependencies:** dpkg-gensymbols.
- **Risks & study notes:** Small, stable ABI surface; changes impact wide ecosystem.

### FILE: `sources/base-system/e2fsprogs/debian/logsave.install`
- **Purpose & integration:** Splits `logsave` utility into dedicated package payload.
- **Key config/symbols:** `sbin/logsave`, `man8/logsave.8`.
- **Dependencies:** `dh_install`.
- **Risks & study notes:** Minimal; ensure binary naming remains stable upstream.

### FILE: `sources/base-system/e2fsprogs/debian/rules`
- **Purpose & integration:** Central Debian build orchestration (debhelper + custom overrides) for all binary packages.
- **Key config/symbols:** Hardening flags; host/build cross handling; build profiles (`no-fuse2fs`, `no-static`, `noudeb`); generated docs; symbol update mode; custom shlibdeps/gencontrol; conditional systemd handling; test gating with `nocheck`.
- **Dependencies:** `debhelper`, `dpkg` make includes, autotools configure, pkg-config (`systemd`, `udev`), `dpkg-gensymbols`, `dh_*` toolchain.
- **Risks & study notes:** Highest operational complexity; profile/arch conditionals and manual symbol patch flow are common regression points.

### FILE: `sources/base-system/e2fsprogs/debian/salsa-ci.yml`
- **Purpose & integration:** Enables Debian Salsa CI pipeline templates for this packaging repo.
- **Key config/symbols:** Includes standard salsa-ci YAMLs; sets `SALSA_CI_IGNORED_BRANCHES`.
- **Dependencies:** Salsa CI shared pipelines.
- **Risks & study notes:** CI behavior mostly externalized; branch ignore pattern must match repo workflow.

### FILE: `sources/base-system/e2fsprogs/debian/ss-dev.examples`
- **Purpose & integration:** Declares example file(s) for `ss-dev`.
- **Key config/symbols:** `debugfs/debug_cmds.ct`.
- **Dependencies:** `dh_installexamples`.
- **Risks & study notes:** Low; example path must exist during build.

### FILE: `sources/base-system/e2fsprogs/debian/ss-dev.install`
- **Purpose & integration:** Development package payload for `libss`.
- **Key config/symbols:** Installs shared/static libs, headers, `mk_cmds`, shared data, manpage, and `ss.pc`.
- **Dependencies:** build outputs for mk_cmds and headers.
- **Risks & study notes:** Toolchain consumers depend on `mk_cmds` availability and `pkg-config` correctness.

### FILE: `sources/base-system/e2fsprogs/debian/ss-dev.postinst`
- **Purpose & integration:** Maintains transitional doc symlink backup cleanup after configure.
- **Key config/symbols:** `symlink_match()` helper; removes `/usr/share/doc/ss-dev.dpkg-backup` if target matches `libss2`.
- **Dependencies:** `readlink` behavior, maintscript arguments.
- **Risks & study notes:** Symlink resolution logic handles direct and canonical target; useful for upgrade safety.

### FILE: `sources/base-system/e2fsprogs/debian/ss-dev.postrm`
- **Purpose & integration:** Purge cleanup and abort-install/upgrade recovery for doc symlink backup.
- **Key config/symbols:** Deletes backup on purge; restores backup on aborted install/upgrade if conditions match.
- **Dependencies:** maintscript action args and filesystem state.
- **Risks & study notes:** Recovery logic is careful but branch-heavy; test unusual dpkg failure paths.

### FILE: `sources/base-system/e2fsprogs/debian/ss-dev.preinst`
- **Purpose & integration:** Pre-upgrade/install migration of doc symlink to backup file.
- **Key config/symbols:** Bash script; if existing `ss-dev` doc symlink points to `libss2`, rename to `.dpkg-backup`.
- **Dependencies:** `/bin/bash`, `readlink`, maintscript semantics.
- **Risks & study notes:** Uses bash (not `/bin/sh`), so shell dependency is explicit.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-dev.README.Debian`
- **Purpose & integration:** Historical Debian note explaining DFSG-driven removal of UUID draft text from Debian source.
- **Key config/symbols:** Mentions Ubuntu build expectations and upstream tarball workflow context.
- **Dependencies:** Documentation-only.
- **Risks & study notes:** Potentially outdated process guidance, but useful for provenance/compliance context.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-dev.install`
- **Purpose & integration:** Dev package payload for `libuuid`.
- **Key config/symbols:** Shared/static lib, headers, man3 pages, `uuid.pc`.
- **Dependencies:** multiarch layout and pkg-config.
- **Risks & study notes:** Standard dev split; verify with any future `libuuid` ABI/package transitions.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.install`
- **Purpose & integration:** Runtime utilities package manifest for UUID tools/daemon.
- **Key config/symbols:** `uuidgen`, `uuidd`, and manpages.
- **Dependencies:** upstream build output includes daemon binary.
- **Risks & study notes:** `uuidd` lifecycle/security handled by companion maintscripts.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.lintian-overrides`
- **Purpose & integration:** Suppresses lintian complaint about explicit path invocation in maintscript.
- **Key config/symbols:** Override references `prerm:5 /usr/sbin/uuidd`.
- **Dependencies:** lintian override.
- **Risks & study notes:** Acceptable exception, but avoid expanding overrides unnecessarily.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.postinst`
- **Purpose & integration:** Ensures `libuuid` user/group exists, then sets `uuidd` ownership and setuid/setgid mode.
- **Key config/symbols:** Creates IDs in fixed low ranges (`GID 1-999`, `UID 1-499`), `chown libuuid:libuuid /usr/sbin/uuidd`, `chmod 6755`.
- **Dependencies:** account tools, filesystem permissions.
- **Risks & study notes:** Security-sensitive due to `6755`; account creation policy differs from `libuuid1.postinst` defaults and merits consistency review.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.postrm`
- **Purpose & integration:** Purge-time runtime state cleanup.
- **Key config/symbols:** Removes `/var/run/uuidd` on `purge`.
- **Dependencies:** maintscript action arg.
- **Risks & study notes:** Runtime dir path assumptions should match service runtime behavior.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.prerm`
- **Purpose & integration:** Graceful daemon stop before removal/upgrade.
- **Key config/symbols:** If executable exists, runs `/usr/sbin/uuidd -k || true`.
- **Dependencies:** uuidd kill interface.
- **Risks & study notes:** Explicit absolute path explains lintian override; tolerant failure handling.

### FILE: `sources/base-system/e2fsprogs/debian/uuid-runtime.shlibs.local`
- **Purpose & integration:** Local shlibs constraint for runtime package dependency.
- **Key config/symbols:** `libuuid 1 libuuid1 (> 1.40.3-1)`.
- **Dependencies:** `dh_shlibdeps`.
- **Risks & study notes:** Manual lower-bound pin can become stale if ABI/dependency policy changes.

### FILE: `sources/base-system/e2fsprogs/debian/watch`
- **Purpose & integration:** `uscan` upstream version tracking configuration.
- **Key config/symbols:** `version=4`, SourceForge tarball regex, PGP sig URL mangling, alternate commented kernel.org source.
- **Dependencies:** `devscripts`/`uscan`.
- **Risks & study notes:** Source URL stability is external; regex should be reviewed when upstream naming changes.

