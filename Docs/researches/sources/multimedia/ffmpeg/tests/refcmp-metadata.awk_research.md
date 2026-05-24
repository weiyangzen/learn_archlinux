# Research: sources/multimedia/ffmpeg/tests/refcmp-metadata.awk

Source group: `group-023627-cddd7bd31bcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/.gitignore`
- **Purpose:** Ignores test-generated binaries, synthesized media, temp outputs, and copied refs under `tests/`.
- **Important entries:** `audiogen`, `audiomatch`, `base64`, `videogen`, `rotozoom`, `tiny_psnr`, `tiny_ssim`, `tests/data/`, `tests/vsynth1/`, `tests/test_copy.ffmeta`.
- **Integration role:** Keeps the tree clean when running FATE/local test tools.
- **Risk:** Broad ignore of `tests/data/` can hide accidental manual artifacts if someone expects git tracking there.
- **Study note:** Pairs directly with `testclean` behavior in `tests/Makefile`.

## `sources/multimedia/ffmpeg/tests/Makefile`
- **Purpose:** Main orchestration for FFmpeg test generation and FATE target assembly.
- **Important symbols/config:**
  - `KEEP_FILES` logic driven by `KEEP`.
  - Core refs: `VREF=tests/vsynth1/00.pgm`, `AREF=tests/data/asynth1.sw`.
  - Feature-gating helpers: `ALLYES`, `ENCDEC`, `TRANSCODE`, `FRAMECRC`, etc.
  - `LARGE_TESTS` overrides `CONFIG_LARGE_TESTS`.
  - `FATE_OUTDIRS` and many included `tests/fate/*.mak` modules define full suite.
- **Dependencies:** `ffmpeg`, `ffprobe`, host test tools (`audiogen`, `videogen`, `rotozoom`, `tiny_psnr`, `tiny_ssim`, etc.), optional `rsync`, `lcov`, `genhtml`.
- **Integration role:** Expands feature-dependent test lists, ensures generated inputs exist, runs `tests/fate-run.sh` per test, manages reports/cleanup/coverage.
- **Risk:** Include-order-sensitive modules (`seek.mak`, `concatdec.mak`, `ffmpeg.mak`, `filter-video.mak`) can regress silently if reordered.
- **Study note:** Read this with `fate-run.sh`; Makefile defines *what* runs, shell script defines *how* each test is executed and compared.

## `sources/multimedia/ffmpeg/tests/audiogen.c`
- **Purpose:** Deterministic synthetic audio generator for test inputs (`.sw` raw or `.wav`).
- **Important symbols/config:**
  - Integer-only waveform path: `int_cos`, `cos_table`, `FRAC_BITS`.
  - PRNG: `myrnd(seed, n)` for repeatable noise/ramp parameters.
  - CLI: `file [sample_rate] [channels] [seed]`, `MAX_CHANNELS=12`.
- **Dependencies:** Standard C stdlib/stdio; no FFmpeg libs.
- **Integration role:** Produces baseline test streams consumed across audio/FATE tests.
- **Risk:** Writes little-endian PCM explicitly; portability assumptions are in file format, not host endianness.
- **Study note:** Output sequence is structured (tones, sweeps, noise, per-channel ramps, AM tone) to exercise varied decoder/filter paths.

## `sources/multimedia/ffmpeg/tests/audiomatch.c`
- **Purpose:** Finds best temporal alignment between two PCM/WAV audio files by correlation.
- **Important symbols/config:**
  - Skips WAV headers by scanning RIFF chunks until `"data"`.
  - `maxshift=16384`; alternating shift search pattern around zero.
  - Reports: `presig`, `postsig`, normalized correlation `c`.
- **Dependencies:** Standard C + `math.h` + `inttypes.h`.
- **Integration role:** Used by test harness (`audio_match()` in `fate-run.sh`) to validate timing drift/offset behavior.
- **Risk:** Minimal WAV parsing (no robust validation), assumes 16-bit little-endian PCM interpretation.
- **Study note:** `sigamp * 0.94` heuristic shrinks search space when strong matches appear.

## `sources/multimedia/ffmpeg/tests/base64.c`
- **Purpose:** Tiny stdin→stdout base64 encoder used in test/report plumbing.
- **Important symbols/config:** `b64` alphabet, `putb64()` macro, `=` padding to 4-char blocks.
- **Dependencies:** `stdio` only.
- **Integration role:** Called by `fate-run.sh` to encode diff/error blobs into `.rep`.
- **Risk:** Encode-only utility; no error signaling beyond process exit.
- **Study note:** Based on `libavutil/base64.c` logic but standalone and minimal.

## `sources/multimedia/ffmpeg/tests/copycooker.sh`
- **Purpose:** Regression script checking `-acodec copy -vcodec copy` round-trip stability.
- **Important symbols/config:** Scans refs via `grep` into file list; creates `first.nut` and `second.nut`; logs `cmp` + `md5sum`.
- **Dependencies:** `ffmpeg_g`, `cmp`, `md5sum`, `diff`, `grep`, `sort`.
- **Integration role:** Historical/manual regression check against a reference log.
- **Risk:** Hardcoded `ffmpeg_g` and legacy paths make it brittle in modern builds.
- **Study note:** Useful for understanding old container-copy invariants, but likely superseded by FATE targets.

## `sources/multimedia/ffmpeg/tests/extended.ffconcat`
- **Purpose:** Template concat script stressing ffconcat parsing with repeated segments and boundary conditions.
- **Important symbols/config:** `%SRCFILE%` placeholder; many `inpoint/outpoint` slices; includes `duration` and `file_packet_meta`.
- **Dependencies:** Consumed by `concat()` in `fate-run.sh` (placeholder substituted via `awk`).
- **Integration role:** Exercises concat demuxer packet/timestamp behavior under segmented reuse of same source.
- **Risk:** Time string precision and edge slices may expose rounding-dependent behavior across versions.
- **Study note:** Final entries include only `outpoint` or only `inpoint`, useful for edge-case coverage.

## `sources/multimedia/ffmpeg/tests/fate-run.sh`
- **Purpose:** Core per-test executor/comparator for FATE.
- **Important symbols/config:**
  - Inputs include `CMD`, `CMP`, `REF`, `FUZZ`, thread/cpuflags, keep/report modes.
  - Many helper wrappers (`ffmpeg`, `ffprobe`, `framecrc`, `enc_dec`, `transcode`, `concat`, etc.).
  - Comparison modes: `diff`, `rawdiff`, `oneoff`, `stddev`, `oneline`, `grep`, `null`.
  - Writes report line: `test:status_or_signal:base64(diff):base64(stderr)`.
- **Dependencies:** `ffmpeg/ffprobe`, test utilities (`tiny_psnr`, `audiomatch`, `base64`), POSIX shell tools.
- **Integration role:** Runtime heart of the suite; Makefile delegates almost all test execution semantics here.
- **Risk:** `eval $command` is powerful and dangerous if untrusted input reaches `CMD`; also lots of mutable global shell state.
- **Study note:** Keep/cleanup behavior and `gen` reference-updating path are key when debugging baselines.

## `sources/multimedia/ffmpeg/tests/fate-valgrind.supp`
- **Purpose:** Valgrind suppression rules for known external/library false positives.
- **Important symbols/config:** Suppressions for `zlib-inflate` and libc `strtod` path (`av_strtod` call chain).
- **Dependencies:** Valgrind Memcheck naming/signatures.
- **Integration role:** Reduces noise in memory-check test runs.
- **Risk:** Stale suppressions can hide newly reintroduced real issues in same call paths.
- **Study note:** Comments link historical upstream bug trackers; useful for provenance checks.

## `sources/multimedia/ffmpeg/tests/fate.sh`
- **Purpose:** End-to-end automation script for build+test+report in a configured slot.
- **Important symbols/config:**
  - Config-driven vars: `slot`, `repo`, `samples`, `branch`, toolchain/cross flags, `fate_targets`.
  - Steps: lock → checkout/update → configure → compile/install → run fate → report → clean.
  - Version gating via `ffbuild/version.sh` and `version-$slot`.
- **Dependencies:** `git`, `make`, shell toolchain, optional `fate_recv` transport.
- **Integration role:** CI/farm runner around FATE and report packaging.
- **Risk:** Uses hard reset on tracked source checkout in `update()`; safe for disposable mirrors but destructive if mispointed.
- **Study note:** `fate_environments` loop allows multiple env variants per build artifact.

## `sources/multimedia/ffmpeg/tests/md5.sh`
- **Purpose:** Portable MD5 command discovery shim.
- **Important symbols/config:** Defines `do_md5sum()` based on available backend: `md5sum`, BSD `md5`, `/sbin/md5`, or `openssl md5`.
- **Dependencies:** External binaries; optional `sed`.
- **Integration role:** Normalizes checksum output format for scripts/tests.
- **Risk:** If none found, function prints message instead of hard failing; downstream may mis-handle this as checksum text.
- **Study note:** This script is sourced by `fate-run.sh`.

## `sources/multimedia/ffmpeg/tests/refcmp-metadata.awk`
- **Purpose:** Compare metadata outputs with numeric tolerance and preserve stable reference text on pass.
- **Important symbols/config:**
  - Params: `ref` (reference file), `fuzz` (relative threshold, default `0.1`).
  - Numeric check via regex and relative delta `abs((val/ref)-1)`.
  - On success prints reference lines; on fail prints current lines and stderr diagnostics.
- **Dependencies:** AWK runtime + optional reference file.
- **Integration role:** Stabilizes tests with floating output jitter while still flagging significant drift.
- **Risk:** Relative error formula is sensitive if reference numeric values are near zero.
- **Study note:** “print reference on pass” keeps diffs deterministic despite tiny runtime float variations.

## `sources/multimedia/ffmpeg/tests/reference.pnm`
- **Purpose:** Binary PPM (`P6`, `256x256`) reference image asset used in synthetic video generation tests.
- **Important symbols/config:** Header confirms `P6`, dimensions, max value `255`; payload is raw RGB bytes.
- **Dependencies:** Consumed by tools like `rotozoom`/test generation rules (`tests/data/vsynth2.yuv` in Makefile).
- **Integration role:** Fixed visual seed for deterministic image/video test vectors.
- **Risk:** Binary asset corruption is hard to review in text diffs; accidental encoding conversion can break many tests.
- **Study note:** Treat as opaque test fixture; verify via checksum rather than manual inspection.

