# Research: sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-unpause.1

Source group: `group-034625-c02cb8d60654`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [podman-container-attach.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-attach.1)
- Purpose: alias manpage stub for container attach docs.
- Key symbol/config: `.so man1/podman-attach.1`.
- Dependencies: canonical `man1/podman-attach.1`; roff `.so` include behavior.
- Integration role: preserves `podman-container-attach` entrypoint compatibility.
- Risks/study: dangling ref if target renamed; verify alias map during doc refactors.

### [podman-container-commit.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-commit.1)
- Purpose: alias to canonical commit manual.
- Key symbol/config: `.so man1/podman-commit.1`.
- Dependencies: target man1 file and manpage toolchain.
- Integration role: keeps container-prefixed command docs resolvable.
- Risks/study: alias drift vs canonical command naming.

### [podman-container-cp.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-cp.1)
- Purpose: alias page for copy command docs.
- Key symbol/config: `.so man1/podman-cp.1`.
- Dependencies: `podman-cp.1`.
- Integration role: compatibility path for container-scoped name.
- Risks/study: stale link if canonical page relocates.

### [podman-container-create.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-create.1)
- Purpose: redirects to create command manual.
- Key symbol/config: `.so man1/podman-create.1`.
- Dependencies: target manual presence.
- Integration role: alias layer in docs namespace.
- Risks/study: ensure generated package includes both stub and target.

### [podman-container-exec.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-exec.1)
- Purpose: alias for exec docs.
- Key symbol/config: `.so man1/podman-exec.1`.
- Dependencies: canonical exec page.
- Integration role: supports alternate command lookup.
- Risks/study: broken alias is silent until runtime `man` lookup.

### [podman-container-export.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-export.1)
- Purpose: link stub for export manual.
- Key symbol/config: `.so man1/podman-export.1`.
- Dependencies: export manpage.
- Integration role: container-prefixed synonym support.
- Risks/study: keep naming consistent with CLI aliases.

### [podman-container-init.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-init.1)
- Purpose: alias to init command docs.
- Key symbol/config: `.so man1/podman-init.1`.
- Dependencies: canonical init doc.
- Integration role: docs compatibility shim.
- Risks/study: confirm target exists in release artifacts.

### [podman-container-kill.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-kill.1)
- Purpose: alias to kill command manual.
- Key symbol/config: `.so man1/podman-kill.1`.
- Dependencies: kill manpage.
- Integration role: alternate discoverability path.
- Risks/study: alias proliferation can hide canonical command set.

### [podman-container-list.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-list.1)
- Purpose: maps “list” wording to process/listing docs.
- Key symbol/config: `.so man1/podman-ps.1`.
- Dependencies: `podman-ps.1`.
- Integration role: semantic alias (`list` -> `ps`).
- Risks/study: users may assume behavioral difference; docs should clarify synonym.

### [podman-container-logs.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-logs.1)
- Purpose: alias for logs manual.
- Key symbol/config: `.so man1/podman-logs.1`.
- Dependencies: logs target page.
- Integration role: container namespace linkage.
- Risks/study: monitor for target renames during command restructuring.

### [podman-container-ls.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-ls.1)
- Purpose: short-form alias for container listing docs.
- Key symbol/config: `.so man1/podman-ps.1`.
- Dependencies: `podman-ps.1`.
- Integration role: maps common `ls` terminology.
- Risks/study: multiple aliases to one target increase maintenance checks.

### [podman-container-mount.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-mount.1)
- Purpose: alias for mount docs.
- Key symbol/config: `.so man1/podman-mount.1`.
- Dependencies: mount manual.
- Integration role: command family consistency.
- Risks/study: verify mount/unmount alias pairs stay symmetric.

### [podman-container-pause.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-pause.1)
- Purpose: alias to pause command docs.
- Key symbol/config: `.so man1/podman-pause.1`.
- Dependencies: pause manpage.
- Integration role: legacy/namespace-compatible manual name.
- Risks/study: alias integrity testing should include state-control commands.

### [podman-container-port.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-port.1)
- Purpose: alias for port inspection docs.
- Key symbol/config: `.so man1/podman-port.1`.
- Dependencies: `podman-port.1`.
- Integration role: container subcommand documentation mapping.
- Risks/study: ensure packaging includes networking command manuals.

### [podman-container-ps.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-ps.1)
- Purpose: direct alias to canonical `ps` docs.
- Key symbol/config: `.so man1/podman-ps.1`.
- Dependencies: same-named canonical page.
- Integration role: explicit container-prefixed entry.
- Risks/study: low risk, but still sensitive to file moves.

### [podman-container-rename.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-rename.1)
- Purpose: alias for rename docs.
- Key symbol/config: `.so man1/podman-rename.1`.
- Dependencies: rename target.
- Integration role: compatibility alias.
- Risks/study: keep CLI alias set and docs alias set aligned.

### [podman-container-restart.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-restart.1)
- Purpose: alias to restart manual.
- Key symbol/config: `.so man1/podman-restart.1`.
- Dependencies: restart page.
- Integration role: container operation docs path.
- Risks/study: state-transition commands need accurate cross-linking.

### [podman-container-rm.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-rm.1)
- Purpose: alias for remove command docs.
- Key symbol/config: `.so man1/podman-rm.1`.
- Dependencies: `podman-rm.1`.
- Integration role: standard alias for cleanup action.
- Risks/study: ensure no mismatch with `rmi` image removal docs.

### [podman-container-run.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-run.1)
- Purpose: alias to run command manual.
- Key symbol/config: `.so man1/podman-run.1`.
- Dependencies: run manpage.
- Integration role: container-prefixed command doc compatibility.
- Risks/study: high-traffic command; broken alias is user-visible quickly.

### [podman-container-start.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-start.1)
- Purpose: alias for start docs.
- Key symbol/config: `.so man1/podman-start.1`.
- Dependencies: start manual.
- Integration role: lifecycle command alias coverage.
- Risks/study: confirm all lifecycle actions share same alias pattern.

### [podman-container-stats.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-stats.1)
- Purpose: alias to stats docs.
- Key symbol/config: `.so man1/podman-stats.1`.
- Dependencies: stats page.
- Integration role: monitoring command discoverability.
- Risks/study: stale alias can mislead operational users.

### [podman-container-stop.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-stop.1)
- Purpose: alias for stop manual.
- Key symbol/config: `.so man1/podman-stop.1`.
- Dependencies: stop page.
- Integration role: lifecycle alias mapping.
- Risks/study: maintain symmetry with start/restart/kill docs.

### [podman-container-top.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-top.1)
- Purpose: alias to process view docs.
- Key symbol/config: `.so man1/podman-top.1`.
- Dependencies: top manpage.
- Integration role: container introspection doc alias.
- Risks/study: ensure platform-specific caveats live in canonical page.

### [podman-container-umount.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-umount.1)
- Purpose: legacy spelling alias for unmount.
- Key symbol/config: `.so man1/podman-unmount.1`.
- Dependencies: `podman-unmount.1`.
- Integration role: supports both `umount` and `unmount` naming.
- Risks/study: dual-spelling aliases can be missed in cleanup scripts.

### [podman-container-unmount.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-unmount.1)
- Purpose: explicit unmount alias page.
- Key symbol/config: `.so man1/podman-unmount.1`.
- Dependencies: same canonical unmount page.
- Integration role: modern spelling counterpart to `umount` alias.
- Risks/study: duplicate targets are intentional; document this for maintainers.

### [podman-container-unpause.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-unpause.1)
- Purpose: alias to unpause docs.
- Key symbol/config: `.so man1/podman-unpause.1`.
- Dependencies: unpause page.
- Integration role: lifecycle reversal command mapping.
- Risks/study: ensure pause/unpause aliases remain paired.

### [podman-container-update.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-update.1)
- Purpose: alias for update command docs.
- Key symbol/config: `.so man1/podman-update.1`.
- Dependencies: update manual.
- Integration role: runtime configuration command alias.
- Risks/study: changes in options live only in canonical page.

### [podman-container-wait.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-container-wait.1)
- Purpose: alias for wait command docs.
- Key symbol/config: `.so man1/podman-wait.1`.
- Dependencies: wait page.
- Integration role: scripting-oriented command discoverability.
- Risks/study: ensure alias included in CLI help/man index generation.

### [podman-generate-kube.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-generate-kube.1)
- Purpose: alias from legacy word order to canonical kube generate docs.
- Key symbol/config: `.so man1/podman-kube-generate.1`.
- Dependencies: kube-generate manpage.
- Integration role: preserves usability across command syntax evolution.
- Risks/study: word-order aliases are easy to break during renames.

### [podman-help.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-help.1)
- Purpose: alias for top-level help/manual entry.
- Key symbol/config: `.so man1/podman.1`.
- Dependencies: root `podman.1`.
- Integration role: maps explicit “help” lookup to main manual.
- Risks/study: if main page split, this alias must be revisited.

### [podman-image-build.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-build.1)
- Purpose: image namespace alias for build docs.
- Key symbol/config: `.so man1/podman-build.1`.
- Dependencies: build manpage.
- Integration role: aligns image subcommands with generic command docs.
- Risks/study: build is central; alias health should be tested in CI doc checks.

### [podman-image-history.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-history.1)
- Purpose: alias to image history docs.
- Key symbol/config: `.so man1/podman-history.1`.
- Dependencies: history page.
- Integration role: image-prefixed discoverability.
- Risks/study: potential ambiguity with non-image history contexts.

### [podman-image-import.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-import.1)
- Purpose: alias for import manual.
- Key symbol/config: `.so man1/podman-import.1`.
- Dependencies: import docs.
- Integration role: image workflow alias mapping.
- Risks/study: keep import/load semantics clear in canonical docs.

### [podman-image-list.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-list.1)
- Purpose: long-form “list” alias for image listing docs.
- Key symbol/config: `.so man1/podman-images.1`.
- Dependencies: `podman-images.1`.
- Integration role: semantic synonym (`list` -> `images`).
- Risks/study: synonym sprawl can complicate doc search indexing.

### [podman-image-load.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-load.1)
- Purpose: alias for image load docs.
- Key symbol/config: `.so man1/podman-load.1`.
- Dependencies: load manpage.
- Integration role: image command namespace cohesion.
- Risks/study: verify load/import aliases both present and distinct.

### [podman-image-ls.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-ls.1)
- Purpose: short-form alias for image list docs.
- Key symbol/config: `.so man1/podman-images.1`.
- Dependencies: images page.
- Integration role: maps common `ls` usage.
- Risks/study: same target as `image-list`; ensure intentional duplication tracked.

### [podman-image-pull.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-pull.1)
- Purpose: alias to pull command docs.
- Key symbol/config: `.so man1/podman-pull.1`.
- Dependencies: pull manual.
- Integration role: registry interaction docs under image namespace.
- Risks/study: target often updated; alias should remain stable.

### [podman-image-push.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-push.1)
- Purpose: alias for push docs.
- Key symbol/config: `.so man1/podman-push.1`.
- Dependencies: push page.
- Integration role: publish workflow alias.
- Risks/study: docs for auth/transport live in canonical page only.

### [podman-image-rm.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-rm.1)
- Purpose: maps common `rm` term to image remove manual.
- Key symbol/config: `.so man1/podman-rmi.1`.
- Dependencies: `podman-rmi.1`.
- Integration role: compatibility between `rm` and `rmi` naming.
- Risks/study: high confusion risk; canonical page should call out synonym.

### [podman-image-save.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-save.1)
- Purpose: alias to save command docs.
- Key symbol/config: `.so man1/podman-save.1`.
- Dependencies: save page.
- Integration role: export workflow alias for image namespace.
- Risks/study: maintain distinction from `export` command docs.

### [podman-image-search.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-search.1)
- Purpose: alias for registry search manual.
- Key symbol/config: `.so man1/podman-search.1`.
- Dependencies: search page.
- Integration role: image discovery command mapping.
- Risks/study: network-related options tracked only in canonical docs.

### [podman-image-tag.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-tag.1)
- Purpose: alias to tag manual.
- Key symbol/config: `.so man1/podman-tag.1`.
- Dependencies: tag docs.
- Integration role: image metadata workflow alias.
- Risks/study: ensure paired coverage with untag alias.

### [podman-image-umount.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-umount.1)
- Purpose: image namespace alias using `umount` spelling.
- Key symbol/config: `.so man1/podman-image-unmount.1`.
- Dependencies: `podman-image-unmount.1`.
- Integration role: backward-compatible spelling.
- Risks/study: spelling aliases can diverge if only one gets updated.

### [podman-image-untag.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-image-untag.1)
- Purpose: alias for untag docs.
- Key symbol/config: `.so man1/podman-untag.1`.
- Dependencies: untag manpage.
- Integration role: image housekeeping command alias.
- Risks/study: semantic overlap with `rmi` should remain clearly documented.

### [podman-machine-ls.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-machine-ls.1)
- Purpose: short-form alias for machine list docs.
- Key symbol/config: `.so man1/podman-machine-list.1`.
- Dependencies: machine-list page.
- Integration role: human-friendly shorthand mapping.
- Risks/study: machine subcommands may evolve separately from container/image sets.

### [podman-play-kube.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-play-kube.1)
- Purpose: alternate word order alias for kube play docs.
- Key symbol/config: `.so man1/podman-kube-play.1`.
- Dependencies: kube-play manual.
- Integration role: preserves user muscle memory for older syntax patterns.
- Risks/study: similar to generate-kube; keep both order variants intentional.

### [podman-system-events.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-system-events.1)
- Purpose: system namespace alias to events docs.
- Key symbol/config: `.so man1/podman-events.1`.
- Dependencies: events page.
- Integration role: maps grouped `system` command family to canonical command.
- Risks/study: namespace reorganizations can orphan these links.

### [podman-system-info.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-system-info.1)
- Purpose: system namespace alias for info docs.
- Key symbol/config: `.so man1/podman-info.1`.
- Dependencies: info manual.
- Integration role: consistent “system-*” docs entrypoints.
- Risks/study: alias may mask where canonical docs reside.

### [podman-umount.1](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/podman-umount.1)
- Purpose: top-level legacy spelling alias.
- Key symbol/config: `.so man1/podman-unmount.1`.
- Dependencies: unmount canonical page.
- Integration role: command spelling compatibility.
- Risks/study: verify both top-level and container/image `umount` aliases stay aligned.

### [quadlet.5](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/podman/docs/source/markdown/links/quadlet.5)
- Purpose: section-5 alias mapping old/short name `quadlet` to canonical systemd unit docs.
- Key symbol/config: `.so man5/podman-systemd.unit.5` (not man1).
- Dependencies: `man5/podman-systemd.unit.5`; correct section indexing.
- Integration role: preserves discovery for users searching `quadlet(5)`.
- Risks/study: section mismatch or missing man5 install would break lookup; ensure packaging installs section-5 docs and links.

