# Research: sources/virtualization-containers/containerd/internal/cri/systemd/util.go

Source group: `group-028481-2b10ddf068c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/internal/cri/systemd/util.go`

**Purpose**
- Provides a Linux-only utility to detect whether the host booted with `systemd` as init.
- Implements behavior analogous to `sd_booted(3)` by checking `/run/systemd/system`.

**Important symbols / configuration**
- `runningSystemd bool`: cached detection result.
- `detectSystemd sync.Once`: ensures filesystem probe runs once per process.
- `IsRunningSystemd() bool`: public probe API for callers in CRI/systemd-related paths.
- Build tag `//go:build linux`: file is excluded on non-Linux platforms.

**Dependencies**
- Standard library only:
  - `os` for `os.Lstat`.
  - `sync` for `sync.Once`.
- No external runtime/config dependencies beyond host path `/run/systemd/system`.

**Integration role**
- Acts as a low-level environment capability check for containerd CRI code that may need systemd-specific behavior.
- Caching via `sync.Once` avoids repeated I/O and keeps call sites cheap.

**Risks / edge cases**
- One-shot cache means result cannot reflect runtime environment changes after first call.
- Any `Lstat` error (missing path, permission issue, transient FS issue) is treated as “not running systemd” (silent false).
- Detection heuristic is path-based; correctness depends on systemd runtime conventions.

**Study notes**
- This is intentionally minimal and side-effect free.
- Concurrency model is straightforward: lock-free reads after `sync.Once` initialization.
- Useful pattern for other environment probes where stable process-lifetime caching is acceptable.

