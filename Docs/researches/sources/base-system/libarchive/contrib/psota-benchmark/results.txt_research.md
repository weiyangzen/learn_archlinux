# Research: sources/base-system/libarchive/contrib/psota-benchmark/results.txt

Source group: `group-003612-7b661b473f19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/libarchive/contrib/psota-benchmark/results.txt`
- **Purpose:** Archived benchmark report (email + raw output) comparing `bsdtar`, GNU `tar`, and `star` (2007) using the companion `tcp.sh` script.
- **Important content/config:**  
  - Test matrix includes two Linux/Gentoo hosts (64-bit dual-core and 32-bit single-core), tmpfs and disk scenarios, repeated runs (“best of 3/5”).  
  - Operations measured: `create`, `list`, `extract`, `compare`.  
  - Archive format explicitly set to PAX in the run description.
- **Dependencies implied:** External tar implementations, Linux timing behavior, filesystem characteristics (`tmpfs`, `reiserfs`), and script logic from `tcp.sh`.
- **Integration role in repo:** Historical benchmark artifact under `contrib/`; serves as context/documentation for performance claims and script behavior, not as an automated test fixture.
- **Risks / caveats captured in-file:**  
  - Tim Kientzle note: `bsdtar compare` values are invalid because that operation is unsupported.  
  - `list` can be biased by `lseek()` optimization on uncompressed tar files.  
  - Scope is narrow: only uncompressed archives on disk; compressed/tape behavior may differ substantially.
- **Study notes:** Treat numbers as methodology-era evidence, not current performance truth; prioritize understanding benchmark assumptions and operation semantics over raw rankings.

### FILE: `sources/base-system/libarchive/contrib/psota-benchmark/tcp.sh`
- **Purpose:** Bash “Tar Comparison Program” to benchmark three archivers across create/list/extract/compare and print best runtime with derived KB/s.
- **Important symbols/configuration:**  
  - `n=3`: repetitions per operation.  
  - `TAR="bsdtar gnutar star"` and per-tool options `OPT=("" "--seek" "-no-fsync")`.  
  - `pax="--format=pax"` controls archive format.  
  - `OPN=(create list extract compare)` labels output.  
  - `TIMEFORMAT=$'%R\t%U\t%S\t%P'`, `LC_ALL=C` normalize timing/locale formatting.  
  - `use_times()` parses `/tmp/tcp` timing lines via `awk`, appends computed speed from `du -k`, chooses one “best” line via `sort | head -1`.
- **Dependencies:** `bash`, `awk`, `du`, `find`, `wc`, `sync`, `uname`, `free`, `gcc`, `grep`, `head`, `/proc/cpuinfo`, plus installed `bsdtar`/`gnutar`/`star`.
- **Integration role in repo:** Benchmark harness in `contrib/psota-benchmark`; likely used to generate/refresh `results.txt` style output for manual analysis.
- **Risks / weaknesses:**  
  - Uses fixed temp path `/tmp/tcp` (collision/race risk; no `mktemp`).  
  - Minimal quoting (`$src`, `$dst`, `$dst_path`) and explicit “no whitespace in args” constraint; fragile shell safety.  
  - No `trap` cleanup on interruption; temp files/dirs may persist after abnormal exit.  
  - “Best run” selection uses lexical `sort`, not explicit numeric sort on real time.  
  - `compare` failures are not treated like hard errors; unsupported ops can yield misleading near-zero timings (matches note in `results.txt`).  
  - Throughput metric is archive-size-based and operation-dependent; not a full end-to-end I/O efficiency model.
- **Study notes:** Useful as a period-specific micro-benchmark script; if reused today, first modernize temp handling, quoting, numeric sorting, error semantics, and workload coverage (compressed streams, pipes, tape/network targets).

