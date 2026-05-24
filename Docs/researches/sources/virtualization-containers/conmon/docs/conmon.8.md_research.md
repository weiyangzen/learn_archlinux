# Research: sources/virtualization-containers/conmon/docs/conmon.8.md

Source group: `group-028269-3ea188253fc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/conmon/docs/Makefile`

### Purpose
Builds and installs conmon manpage artifacts from Markdown source (`*.8.md` -> `*.8`), plus cleanup.

### Important symbols / configuration
- `PREFIX ?= /usr/local`: default install prefix (overridable by environment/CLI).
- `DATADIR := ${PREFIX}/share`, `MANDIR := $(DATADIR)/man`: install path derivation.
- `GOMD2MAN ?= go-md2man`: external converter command, overridable.
- `docs` target: expands all section-8 markdown files via `$(wildcard *.8.md)` and `patsubst`.
- Pattern rule `%.8: %.8.md`: conversion rule using `$(GOMD2MAN) -in ... -out ...`.
- `install` target: installs generated `conmon*.8` into `${DESTDIR}/${MANDIR}/man8`.
- `clean` target: removes generated `conmon*.8`.

### Dependencies
- Tooling: `make`, `go-md2man`, `install`, `rm` (`$(RM)` from make defaults/environment).
- Inputs: local `*.8.md` docs.
- Packaging flow dependency on `DESTDIR` for staged installs.

### Integration role
Acts as the doc build/install layer in conmon’s packaging/release workflow, producing man pages expected by system packages and local installs.

### Risks
- If `go-md2man` is missing or incompatible, docs build fails.
- `install` assumes generated `conmon*.8` exists; skipping `docs` first can fail packaging/install.
- Glob `conmon*.8` may unintentionally include extra matching files if present.
- Path variables are simple; mis-set `PREFIX/DESTDIR` can install into unintended locations.

### Study notes
- Verify how top-level build invokes `docs`/`install` (dependency chain not shown here).
- Check reproducibility of generated manpages across `go-md2man` versions.
- Confirm whether non-`conmon*.8` pages are intentionally excluded from install.

---

## FILE: `sources/virtualization-containers/conmon/docs/conmon.8.md`

### Purpose
Authoritative manpage source for `conmon(8)`, documenting CLI behavior for monitoring/managing OCI-format container lifecycle.

### Important symbols / configuration
- Document scope: command synopsis, description, and extensive option reference.
- Key operational option groups visible in text:
  - Container identity/runtime linkage: `--cid`, `--name`, `--cuuid`, `--runtime`, `--runtime-arg`, `--runtime-opt`.
  - I/O and attach behavior: `--stdin`, `--terminal`, `--exec-attach`, `--socket-dir-path`, `--full-attach`, `--leave-stdin-open`.
  - Lifecycle and process state: `--restore`, `--timeout`, `--sync`, pidfile options (`--container-pidfile`, `--conmon-pidfile`), exit hooks (`--exit-command*`, `--exit-delay`, `--exit-dir`).
  - Logging controls: log path/level/tag/labels, rotation (`--log-rotate`, `--log-size-max`, `--log-max-files`, `--log-global-size-max`), journald behavior (`--no-container-partial-message`), allowlist dir constraints.
  - Host/system integration: `--systemd-cgroup`, `--syslog`, `--sdnotify-socket`, `--no-new-keyring`, `--no-pivot`.
- Cross-project references in `SEE ALSO`: podman/buildah/cri-o/crun/runc.

### Dependencies
- Runtime context: Linux + OCI runtime ecosystem.
- External integrators likely pass these flags (not shown here) from higher-level tools (e.g., CRI-O/Podman class tooling).
- Render dependency on doc toolchain (from Makefile) to generate `conmon.8`.

### Integration role
Defines user/operator-facing contract for conmon CLI options; doubles as a compatibility and operations reference for downstream orchestration layers and packagers.

### Risks
- Large option surface increases risk of doc drift vs implementation.
- Some flags have nuanced behavior/interactions (e.g., `--full-attach` vs `--socket-dir-path`, logging options) that may be misused if not tested/documented with examples.
- Security-sensitive settings (log path allowlist, exec/runtime args, keyring/pivot controls) depend on correct caller usage.

### Study notes
- Compare this manpage against actual CLI parser/help output to detect stale or missing flags.
- Map options to source modules (logging, attach, runtime exec/restore) for impact analysis.
- Validate defaults and constraints (e.g., label format, rotation defaults) in code, since manpage states behavior but not enforcement details.

