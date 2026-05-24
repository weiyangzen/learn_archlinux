# Research: sources/base-system/findutils/xargs/testsuite/xargs.posix/arg_max_64bit_linux_bug.exp

Source group: `group-002102-6b2d138bc825`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOF.exp`
- **Purpose:** POSIX `-E EOF` end-marker handling baseline test.
- **Symbols/config/deps/integration/risk:** `xargs_start p {-E EOF} EOF.xi` in DejaGnu harness; depends on `EOF.xi` fixture and `.xo` oracle. Risk: exact terminator semantics must be token-exact.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOF.xo`
- **Purpose:** Expected stdout for `EEOF.exp` (`one two`), proving input stops at `EOF`.
- **Integration/study note:** Acts as oracle for `-E` parsing correctness.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOFb.exp`
- **Purpose:** `-E EOF` should not match embedded token (`bEOF`).
- **Symbols/deps/risk:** `xargs_start p {-E EOF} EOFb.xi`; validates exact-token matching, not substring matching.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOFb.xo`
- **Purpose:** Expected output includes `bEOF`, `three`, `four`, confirming no premature termination.
- **Study note:** Guards against buggy substring stop logic.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOFe.exp`
- **Purpose:** Ensure `EOFe` does not match `EOF` sentinel.
- **Config/integration:** Uses `-E EOF` with `EOFe.xi`; checks strict token equality.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/EEOFe.xo`
- **Purpose:** Oracle keeps `EOFe three four`, proving non-match behavior.
- **Risk:** Case/suffix matching regressions.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/E_-IARG.exp`
- **Purpose:** Interaction of `-E_` with `-IARG` replacement.
- **Symbols/deps:** `xargs_start p {-E_ -IARG echo from ARG to xARGy} eof_.xi`; checks replacement and end-marker precedence.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/E_-IARG.xo`
- **Purpose:** Only two replaced lines emitted; parsing stops at `_`.
- **Study note:** Confirms `-E` still effective under `-I`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/E_.exp`
- **Purpose:** Plain `-E_` termination test.
- **Deps/integration:** `xargs_start p {-E_} eof_.xi`; simple sentinel behavior without replacement mode.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/E_.xo`
- **Purpose:** Oracle `one two`; input after `_` ignored.
- **Risk:** Default tokenization vs custom EOF marker regressions.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG-E_.exp`
- **Purpose:** Option-order test: `-IARG` before `-E_`.
- **Config/risk:** `xargs_start p {-IARG ... -E_} eof_.xi`; expected to disable EOF semantics in this mode/order (per oracle).

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG-E_.xo`
- **Purpose:** `_` is processed as data; `-E_` appears literal in output command args.
- **Study note:** Documents surprising/legacy precedence interaction.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG-s15.exp`
- **Purpose:** Replacement mode with tight size cap `-s15`.
- **Symbols/deps:** `-IARG -s15 echo ARG` on `stairs.xi`; checks one-per-line behavior due to size pressure.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG-s15.xo`
- **Purpose:** One argument per invocation across all tokens.
- **Risk:** ARG_MAX/size accounting differences across platforms.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG.exp`
- **Purpose:** Baseline `-IARG` replacement with whitespace/control-character-heavy items.
- **Deps/risk:** `items.xi` fixture includes spaces, tabs, FF/VT/newlines; validates quoting and replacement safety.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/IARG.xo`
- **Purpose:** Oracle preserves embedded spacing/control chars around replacement.
- **Study note:** High-value parser fidelity test for token boundaries.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L2-n2.exp`
- **Purpose:** Conflict test between `-L2` and `-n2`.
- **Config/deps:** Sets `LC_ALL=C`; `xargs_start p {-L2 -n2} ldata.xi`; stderr warning expected in `.xe`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L2-n2.xe`
- **Purpose:** Expected warning: `--max-lines` and `--max-args` mutually exclusive.
- **Integration role:** Verifies diagnostics text and conflict resolution path.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L2-n2.xo`
- **Purpose:** Output grouped by `-n2`, showing `-L2` ignored.
- **Risk:** Option precedence changes would break this oracle.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L2_2.exp`
- **Purpose:** `-L2` grouping behavior on alternate line-layout fixture `ldatab.xi`.
- **Dependencies:** Harness + fixture-specific newline structure.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L2_2.xo`
- **Purpose:** Oracle demonstrates two logical input lines per execution, not fixed arg count.
- **Study note:** Distinguishes line-based from arg-based batching.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L3.exp`
- **Purpose:** `-L3` line-based batching test.
- **Config/integration:** Uses `ldata.xi`; validates larger line groups.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/L3.xo`
- **Purpose:** Expected grouped output in 3-line chunks.
- **Risk:** Locale/tokenization side effects if not in C locale.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/arg_max_32bit_linux_bug.exp`
- **Purpose:** Regression for Linux execve arg-pointer accounting limit (32-bit case).
- **Symbols/deps/risk:** `xargs_start p { true } 32767-ys.xi`; historical portability guard around ARG_MAX math.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/arg_max_64bit_linux_bug.exp`
- **Purpose:** Same regression on 64-bit pointer-size boundary.
- **Config/integration:** Uses `16383-ys.xi`; paired with 32-bit variant to cover `sizeof(void*)` difference.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/childfail.exp`
- **Purpose:** Exit-code propagation when child command fails.
- **Symbols/deps:** `xargs_start 123 { false } files.xi`; expected xargs status `123`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/empty.exp`
- **Purpose:** Behavior with no stdin input but explicit command.
- **Integration:** `xargs_start p {echo this plus that}`; checks default one execution behavior.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/empty.xo`
- **Purpose:** Oracle `this plus that`; confirms command ran once on empty input.
- **Risk:** `-r`/no-run-if-empty defaults differ between implementations.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/empty_def.exp`
- **Purpose:** Empty input with default command (no explicit utility args).
- **Symbols/deps:** `xargs_start p {}` tests default `echo`-style behavior under harness.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/empty_def.xo`
- **Purpose:** Expected empty output (blank line only).
- **Study note:** Confirms no unexpected tokens emitted.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/hithere.exp`
- **Purpose:** Size-limited batching with fixed prefix args (`echo hi there`).
- **Config/deps:** `-s470` on `files.xi`; tests how many path args fit with prefix overhead.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/hithere.xo`
- **Purpose:** Oracle shows split into two invocations with prefix repeated.
- **Risk:** Command-size accounting bugs (prefix + separators + NUL overhead).

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n1.exp`
- **Purpose:** Max-args baseline `-n1`.
- **Integration:** `stairs.xi` fixture, one token per command.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n1.xo`
- **Purpose:** Oracle is one output line per item.
- **Study note:** Fundamental batching invariant for many higher tests.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2-s21-x.exp`
- **Purpose:** Combined `-n2 -s21 -x` strict-fit behavior.
- **Symbols/risk:** `xargs_start f ... skip`; likely expects failure/early stop when next pair would exceed size.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2-s21-x.xo`
- **Purpose:** Only first fitting groups emitted.
- **Integration role:** Confirms `-x` prevents fallback to smaller batch.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2-s21.exp`
- **Purpose:** Same sizing without `-x`; xargs may reduce group size.
- **Deps:** `stairs.xi` with variable-length tokens.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2-s21.xo`
- **Purpose:** Oracle mixes pairs and singletons to respect `-s21`.
- **Study note:** Contrasts directly with `n2-s21-x`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2.exp`
- **Purpose:** Simple `-n2` batching.
- **Integration:** Base behavior sanity check for pair grouping.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n2.xo`
- **Purpose:** Expected two-per-line output across entire fixture.
- **Risk:** Tokenization or trailing-item handling regressions.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n3-s31.exp`
- **Purpose:** `-n3` with size cap `-s31` on descending-length fixture.
- **Deps/risk:** `stairs2.xi` stresses fit decisions and reflow.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n3-s31.xo`
- **Purpose:** Oracle shows dynamic downgrade from triples to pairs/singleton when required.
- **Study note:** Good for verifying greedy packing algorithm.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n3.exp`
- **Purpose:** `-n3` batching on pathname fixture.
- **Integration role:** Ensures predictable 3-arg chunking with realistic long tokens.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/n3.xo`
- **Purpose:** Oracle lines contain triplets except final remainder.
- **Risk:** Off-by-one remainder bugs.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/noeof.exp`
- **Purpose:** Input without terminal newline/EOF marker edge case.
- **Config/deps:** `xargs_start p {} noeof.xi`; checks last token still consumed.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/noeof.xo`
- **Purpose:** Expected `first second`.
- **Study note:** Guards against dropping unterminated final token.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/quotes.exp`
- **Purpose:** Quoting and embedded newline parsing.
- **Dependencies:** `quotes.xi` fixture carries quoting complexity.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/quotes.xo`
- **Purpose:** Oracle confirms quoted tab/newline content preserved as arguments.
- **Risk:** Shell-like parser regressions.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-123.exp`
- **Purpose:** Exit-status 123 mapping when child exits 1..125 range plus option conflict warning path.
- **Config:** `LC_ALL=C`; `-n1 -IARG sh -c ARG`; expected warning in `.xe` and stdout in `.xo`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-123.xe`
- **Purpose:** Expected warning for mutually exclusive `-n` and `-I`.
- **Integration role:** Diagnostic stability test.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-123.xo`
- **Purpose:** Oracle prints results of first commands before failure mapping.
- **Study note:** Confirms partial progress before nonzero aggregate exit.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-124.exp`
- **Purpose:** Exit-status 124 scenario (`xargs_start 124 ...`) in replacement/shell mode.
- **Risk:** Marked `skip`, so platform/shell signal behavior may vary.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-125.exp`
- **Purpose:** Exit-status 125 regression with historical portability notes (Savannah bug #19969).
- **Config/risk:** Uses `skip`; comments document unreliable `kill $$` technique on macOS.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-126.exp`
- **Purpose:** Exit-status 126 when command is found but not executable (`/`).
- **Integration:** `xargs_start 126 {/} {} skip`; shell/exec error mapping test.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/rc-127.exp`
- **Purpose:** Exit-status 127 when command not found (`./missing`).
- **Risk/study note:** Also marked `skip`, likely environment-dependent path behavior.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s118.exp`
- **Purpose:** Pure size limit `-s118` with no `-n/-L`.
- **Dependencies:** `stairs.xi`; checks maximum packing in one invocation.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s118.xo`
- **Purpose:** All items fit one line at size 118.
- **Study note:** Useful upper-bound control point vs `s25/s15/s14`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s14.exp`
- **Purpose:** Tight size budget `-s14` on `stairs.xi`.
- **Config/risk:** `xargs_start f ... skip`; may depend on implementation min-size constraints.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s14.xo`
- **Purpose:** Oracle shows first batch has 3 items, later mostly singletons as strings grow.
- **Integration role:** Verifies byte-accurate packing and boundary handling.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s14_2.exp`
- **Purpose:** Same `-s14` constraint on alternate fixture `stairs2.xi`.
- **Risk:** Marked `skip`; likely non-portable boundary behavior.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s15.exp`
- **Purpose:** `-s15` size packing baseline.
- **Dependencies:** `stairs.xi`; checks deterministic split pattern.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s15.xo`
- **Purpose:** Oracle pattern similar to `s14` but with slightly larger first groups.
- **Study note:** Pair with `IARG-s15` to compare replacement-mode overhead.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s25.exp`
- **Purpose:** Medium size cap `-s25`.
- **Integration:** Demonstrates mixed group widths with more packing headroom.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s25.xo`
- **Purpose:** Oracle has 5-item then 2-item then 2-item batches, repeated.
- **Risk:** Byte-counting including spaces/newlines must be exact.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s42.exp`
- **Purpose:** `-s42` on long path tokens.
- **Config/risk:** `xargs_start f ... skip`; may trigger platform differences in minimal command allowance.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s42.xo`
- **Purpose:** Oracle mostly one pathname per line due to long tokens and small limit.
- **Study note:** Stress test for long-arg single-item acceptance.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s470.exp`
- **Purpose:** Large size cap `-s470` on `files.xi`.
- **Integration:** Ensures near-max packing across two invocations.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s470.xo`
- **Purpose:** Oracle splits full file list into two long lines.
- **Risk:** Platform-dependent ARG_MAX defaults if harness not normalizing.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s48.exp`
- **Purpose:** `-s48` threshold just below multi-path fit.
- **Dependencies:** `files.xi`; likely forces one per invocation.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s48.xo`
- **Purpose:** Oracle outputs one path per line for all items.
- **Study note:** Complements `s42`/`s470` to map transition points.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/s6.exp`
- **Purpose:** Extremely small `-s6` limit boundary case.
- **Config/risk:** `xargs_start f {-s6} files.xi skip`; probably skipped because many impls cannot run with such low cap predictably.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/savannah-11865.exp`
- **Purpose:** Regression test for Savannah bug #11865 (`-iARG` + `-s86` replacement sizing).
- **Symbols/deps:** `echo ARG is xARGx` on long paths; validates replacement expansion under size limits.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/savannah-11865.xo`
- **Purpose:** Oracle is one replaced path per line, suffix/prefix preserved.
- **Risk:** Replacement-length miscalculation could overflow or mis-batch.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/space-I.exp`
- **Purpose:** `-IARG` behavior on whitespace-rich `space.xi`.
- **Integration/study note:** Paired with `space.exp` to compare replacement vs plain parsing.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/space.exp`
- **Purpose:** Baseline whitespace parsing without replacement mode.
- **Config:** `echo this plus that` with `space.xi`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/space.xo`
- **Purpose:** Oracle only prints fixed command text, indicating input handling doesn’t alter explicit args.
- **Risk:** Unexpected extra args from malformed blank parsing.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-18714.exp`
- **Purpose:** Regression: form feed is not a default separator in POSIX locale.
- **Symbols/deps:** `printf "[%s]\n"` on `formfeeds.xi`; comments define `<blank>` semantics.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-18714.xo`
- **Purpose:** Oracle preserves FF within each token (`[1^L2^L3^L4]` pattern).
- **Study note:** Critical locale/token-class correctness guard.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-18714b.exp`
- **Purpose:** Regression sibling: vertical tab is not a default separator.
- **Dependencies/risk:** Uses `verticaltabs.xi`; guards against using broad `isspace()` semantics.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-18714b.xo`
- **Purpose:** Oracle keeps VT embedded in tokens.
- **Integration role:** Confirms both FF and VT handling fixes stay intact.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-20273.exp`
- **Purpose:** Regression for EOF-marker interaction in pipeline/shell wrapper scenario.
- **Symbols/config:** Custom launcher string `sh -c {$XARGS $XARGSFLAGS -E2; cat}` with `sv-bug-20273.xi`.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/sv-bug-20273.xo`
- **Purpose:** Expected lines `1` and `3`, showing `2` treated as EOF marker and remaining stream handled as intended.
- **Risk:** Complex harness command quoting can be fragile.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/uc_L2.exp`
- **Purpose:** `-L2` behavior variant (`uc_` case) against `ldata.xi`.
- **Integration:** Likely documents a specific historical behavior/compat mode.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/uc_L2.xo`
- **Purpose:** Oracle groups differ from other `-L2` tests, capturing edge semantics.
- **Study note:** Compare with `L2_2.xo`/`L3.xo` to infer line-continuation rules.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/unmatched-n2-x.exp`
- **Purpose:** Unmatched quote/input parse case with `-n2 -x`.
- **Config/risk:** `xargs_start f ... skip`; checks strict mode behavior when tokenization fails.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/unmatched.exp`
- **Purpose:** Baseline unmatched-quote handling without extra options.
- **Dependencies:** `unmatched.xi` malformed input fixture.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/unmatched.xo`
- **Purpose:** Oracle outputs only `one` before parse failure/stop.
- **Risk:** Parser error recovery differences across platforms.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/unmatched2.exp`
- **Purpose:** Second malformed-input variant.
- **Integration role:** Expands coverage for quote/parser edge cases.

### `sources/base-system/findutils/xargs/testsuite/xargs.posix/unmatched2.xo`
- **Purpose:** Oracle again `one`, validating same early-stop behavior on alternative malformed pattern.
- **Study note:** Together with `unmatched.*` helps pinpoint parser-state regressions.

