# Research: sources/virtualization-containers/qemu/python/wheels/qemu_qmp-0.0.5-py3-none-any.whl

Source group: `group-036562-f60665713c4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/python/wheels/pycotap-1.3.1-py3-none-any.whl`

- **Purpose**: Vendored wheel for `pycotap` (`1.3.1`), a tiny `unittest` runner that emits TAP v13 to stdout.
- **Important symbols/config**: `LogMode`, `TAPTestResult`, `TAPTestRunner`; `__main__.py` runs `unittest.main(..., testRunner=pycotap.TAPTestRunner)`. Logging behavior is configurable via `message_log` and `test_output_log` (error stream, TAP diagnostics, YAML, or base64 attachment blocks).
- **Dependencies**: Standard library only (`unittest`, `sys`, `io/StringIO`, `base64`); no third-party runtime deps declared.
- **Integration role**: Acts as a packaged test-output adapter for TAP-consuming tooling in QEMU’s Python environment (useful for CI/reporting pipelines that expect TAP).
- **Risks**: Temporarily rebinds global `sys.stdout/sys.stderr` during test execution; this can interact badly with concurrent/parallel test output. TAP formatting mode differences (diagnostics vs YAML vs attachment) can break downstream parsers if expectations differ.
- **Study notes**: If touching test infrastructure, confirm which TAP consumer is used and which `LogMode` mapping it expects. Track whether `pycotap` is still actively required or can be replaced by native pytest/unittest reporters.

## FILE: `sources/virtualization-containers/qemu/python/wheels/qemu_qmp-0.0.5-py3-none-any.whl`

- **Purpose**: Vendored `qemu.qmp` library (`0.0.5`) providing async QEMU Monitor Protocol client functionality plus CLI tools.
- **Important symbols/config**: Public API in `qemu/qmp/__init__.py` exports `QMPClient`, `Message`, `EventListener`, `Runstate`, and major exceptions (`QMPError`, `ConnectError`, `ExecuteError`, etc.).  
  CLI entry points: `qmp-shell`, `qmp-shell-wrap`, and `qmp-tui` (TUI extra).  
  Key modules: `protocol.py` (state machine/transport), `qmp_client.py` (RPC execution/errors), `events.py` (event listener patterns), `legacy.py` (sync compatibility wrapper `QEMUMonitorProtocol`).
- **Dependencies**: Requires Python `>=3.8`; core runtime has no mandatory third-party deps. Optional extras: `tui` (`urwid`, `urwid-readline`, `Pygments`), `devel` tooling, and docs tooling.
- **Integration role**: Provides typed, scriptable QMP access for QEMU-related tooling/tests and user-facing monitor utilities in this wheel bundle.
- **Risks**: Marked **alpha** (`0.0.z` semantics explicitly allow incompatible API changes). `legacy.py` exists for backward compatibility and is intended to be removed before beta, so sync-callers are migration risk. Mixed licensing artifacts (LGPL + GPLv2 files) require careful redistribution/compliance handling.
- **Study notes**: Prefer `QMPClient` async APIs for new code; inventory internal callers of `QEMUMonitorProtocol`/`qmp-shell` to plan migration. Validate whether `qmp-tui` is expected in target environments, since it hard-fails when optional TUI deps are missing.

