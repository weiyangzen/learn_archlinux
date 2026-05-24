# Research: sources/multimedia/gstreamer/ci/run_retry.ps1

Source group: `group-023691-b94635db33d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/ci/README.txt`

### Purpose
Documents the scope of the GStreamer CI repository and gives a minimal workflow to reproduce CI failures locally using the same Docker image and job environment.

### Important symbols / configuration
- CI image reference is taken from job logs (example includes both tag and digest).
- Reproduction flow:
  1. `docker pull <image>`
  2. `docker run -it <image>`
  3. Clone relevant GStreamer branch (`main` example shown).
  4. Export environment variables based on job logs and root `.gitlab-ci.yml`.
  5. Run script steps from the CI job section.

### Dependencies
- Docker runtime and registry access (`registry.freedesktop.org` example).
- Git access to `https://gitlab.freedesktop.org/gstreamer/gstreamer.git`.
- CI job logs and `.gitlab-ci.yml` from the main GStreamer repo.

### Integration role
Acts as operator-facing entry documentation for debugging CI jobs outside the hosted runner environment; links CI image selection, repository branch context, and CI variable setup.

### Risks / caveats
- Instructions are intentionally high-level; missing exact env vars or script paths can cause non-reproducible results.
- Manual adaptation is required (“Adapt the above to your situation”), so reproducibility depends on user interpretation.
- Text includes a typo-like fragment (“at he root”), suggesting low editorial rigor.

### Study notes
- Key reproducibility anchor is the exact container image from logs.
- Variable parity with CI (`.gitlab-ci.yml` + job log exports) is the main determinant of fidelity.
- This file is onboarding guidance, not executable automation.

---

## FILE: `sources/multimedia/gstreamer/ci/run_retry.ps1`

### Purpose
Wraps a command/job execution with automatic retries when failures match known transient/spurious Windows build errors.

### Important symbols / configuration
- `$ErrorActionPreference = "Stop"`: fail fast on PowerShell errors.
- `$ERRORS`: fixed list of retry-eligible patterns, including:
  - compiler OOM (`C1060`, `cc1plus.exe out of memory`)
  - command invocation failure (`D8027`)
  - filesystem/permission issues (`os error 5`, `Errno 13`)
  - linker/SDK transient issues (`LNK1104`, missing `mspdbcore.dll`)
- `$RETRIES = 3`: max retry budget (total attempts up to 4 including first run).
- `$LOGFILE`: temp log path for pattern scanning.
- Execution mode:
  - If `$env:JOB` exists, runs via `iex` to bypass PowerShell argument parsing issue.
  - Else executes from positional `$args`.

### Dependencies
- PowerShell runtime.
- External command supplied via `$env:JOB` or CLI args.
- File IO for temp log (`GetTempPath`, `Tee-Object`, `Get-Content`, `Remove-Item`).

### Integration role
Likely used in CI job wrappers on Windows runners to reduce flaky failures from infrastructure/toolchain instability without masking deterministic failures.

### Risks / caveats
- Uses string/regex matching on logs; missed wording variants won’t retry.
- `iex $env:JOB` introduces command-injection risk if environment is untrusted.
- Line-by-line log scan may be costly for very large logs.
- Single temp filename (`logfile.txt`) may collide under parallel invocation in same temp dir.
- Retry logic only triggers on matched patterns; unknown transient failures still hard-fail.

### Study notes
- Failure classification is explicit and conservative: retries happen only for recognized signatures.
- Exit semantics preserve original non-zero code when retry budget is exhausted or failure is non-spurious.
- The script balances CI stability with signal retention by not blindly retrying all failures.

