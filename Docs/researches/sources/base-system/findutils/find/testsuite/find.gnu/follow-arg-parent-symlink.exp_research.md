# Research: sources/base-system/findutils/find/testsuite/find.gnu/follow-arg-parent-symlink.exp

Source group: `group-002082-f6a6c4171645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/findutils/find/testsuite/find.gnu/access.exp`
- Purpose: validates `-readable`, `-writable`, `-executable` predicates against controlled mode bits.
- Symbols/config: `fs_superuser` gate, `find_start p`, explicit `chmod` matrix.
- Dependencies: Tcl/Expect harness utilities (`touch`, `find_start`), POSIX permission semantics.
- Integration role: permission-predicate regression check for GNU `find`.
- Risks: skipped as root; ACLs/capabilities or non-POSIX FS can diverge from simple mode-bit expectations.
- Study notes: compare with `access.xo` to confirm per-predicate inclusion/exclusion.

### `sources/base-system/findutils/find/testsuite/find.gnu/access.xo`
- Purpose: expected oracle for `access.exp`.
- Symbols/config: prefixed output lines (`r`, `w`, `x`) per predicate arm.
- Dependencies: stable traversal/output ordering from harness.
- Integration role: locks expected truth table for access predicates.
- Risks: ordering differences across implementations could fail despite semantic correctness.
- Study notes: includes directory `tmp` itself as readable/writable/executable.

### `sources/base-system/findutils/find/testsuite/find.gnu/comma.exp`
- Purpose: checks comma operator sequencing with `-false , -name .`.
- Symbols/config: `find_start p` over current dir with `-maxdepth 2`.
- Dependencies: parser/evaluator support for GNU comma operator.
- Integration role: expression-evaluation semantics regression test.
- Risks: implicit default print behavior can be misunderstood.
- Study notes: first expression side effect is discarded; second controls match.

### `sources/base-system/findutils/find/testsuite/find.gnu/comma.xo`
- Purpose: expected output for comma-operator test.
- Symbols/config: single `.` match.
- Dependencies: root entry naming.
- Integration role: confirms second operand result is used.
- Risks: path normalization differences (`./` vs `.`).
- Study notes: minimal oracle intentionally isolates expression behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/delete.exp`
- Purpose: verifies `-delete` removes matched subtree entry.
- Symbols/config: global `FTSFIND`, `FINDFLAGS`, `-path tmp/top/two -delete`.
- Dependencies: configured find binary variants through harness globals.
- Integration role: delete-action correctness across build modes/options.
- Risks: deletion order/traversal interactions can vary with flags.
- Study notes: post-delete `-print` snapshot validates surviving tree.

### `sources/base-system/findutils/find/testsuite/find.gnu/delete.xo`
- Purpose: expected remaining tree after delete.
- Symbols/config: `tmp/top/two` absent.
- Dependencies: deterministic traversal of remaining directories.
- Integration role: oracle for delete behavior.
- Risks: hidden files/extra entries would change output.
- Study notes: confirms only targeted path removed.

### `sources/base-system/findutils/find/testsuite/find.gnu/deletedir.exp`
- Purpose: tests deleting a directory created during run.
- Symbols/config: callback `createdir`, `find_start ... createdir`, `-delete -print`.
- Dependencies: harness callback hooks and runtime filesystem mutation support.
- Integration role: race-like behavior regression for dynamic entries.
- Risks: timing-sensitive on slow/parallel environments.
- Study notes: validates `find` handles late-created directory path.

### `sources/base-system/findutils/find/testsuite/find.gnu/deletedir.xo`
- Purpose: expected printed deleted directory.
- Symbols/config: single path `tmp/top/dir`.
- Dependencies: callback successfully executes before match point.
- Integration role: oracle for dynamic directory deletion.
- Risks: nondeterministic callback timing could intermittently fail.
- Study notes: output presence implies both match and delete succeeded.

### `sources/base-system/findutils/find/testsuite/find.gnu/deletefile.exp`
- Purpose: same pattern as `deletedir` but for a file.
- Symbols/config: callback `touchfile`, `-path tmp/top/file -delete -print`.
- Dependencies: runtime file creation during traversal.
- Integration role: verifies file-target `-delete` under dynamic conditions.
- Risks: timing race around file creation and visit.
- Study notes: ensures deletion action applies to regular files too.

### `sources/base-system/findutils/find/testsuite/find.gnu/deletefile.xo`
- Purpose: expected deleted file path output.
- Symbols/config: `tmp/top/file`.
- Dependencies: successful callback and match.
- Integration role: oracle for dynamic file delete.
- Risks: ordering/timing can cause no output if file missed.
- Study notes: presence means delete predicate evaluated true.

### `sources/base-system/findutils/find/testsuite/find.gnu/depth-d.exp`
- Purpose: validates `-d` depth-order alias behavior with empty dirs.
- Symbols/config: `-d -mindepth 1 -type d -empty -print`.
- Dependencies: support for GNU `-d` option.
- Integration role: traversal-order compatibility coverage.
- Risks: cleanup commented out can leave residue if reused badly.
- Study notes: compares behavior with `depth.exp`.

### `sources/base-system/findutils/find/testsuite/find.gnu/depth-d.xo`
- Purpose: expected empty directory match under `-d`.
- Symbols/config: only `tmp/top/two`.
- Dependencies: non-empty `one` due to file child.
- Integration role: oracle for depth traversal + `-empty`.
- Risks: unexpected files in tmp tree would alter result.
- Study notes: confirms leaf empty dir detection.

### `sources/base-system/findutils/find/testsuite/find.gnu/depth.exp`
- Purpose: tests standard `-depth` option with same scenario as `-d`.
- Symbols/config: `-depth -mindepth 1 -type d -empty`.
- Dependencies: POSIX/GNU depth-first traversal semantics.
- Integration role: baseline for `-depth` behavior.
- Risks: cleanup and temp path reuse assumptions.
- Study notes: intended parity with `depth-d.exp`.

### `sources/base-system/findutils/find/testsuite/find.gnu/depth.xo`
- Purpose: expected output for `-depth` test.
- Symbols/config: `tmp/top/two`.
- Dependencies: directory emptiness at evaluation time.
- Integration role: regression oracle for depth-first filtering.
- Risks: traversal side effects could theoretically change emptiness.
- Study notes: same oracle as `depth-d.xo` confirms alias equivalence.

### `sources/base-system/findutils/find/testsuite/find.gnu/empty.exp`
- Purpose: validates `-empty` for regular files.
- Symbols/config: creates zero-byte `tmp/empty` and non-empty `tmp/notempty`.
- Dependencies: shell redirection behavior (`true >`, `echo >`).
- Integration role: core predicate correctness test.
- Risks: platform-specific `echo` behavior can vary but still writes data/newline.
- Study notes: scoped to files via `-type f`.

### `sources/base-system/findutils/find/testsuite/find.gnu/empty.xo`
- Purpose: expected match for empty-file test.
- Symbols/config: `tmp/empty`.
- Dependencies: exact file sizes as prepared.
- Integration role: oracle for `-empty` predicate.
- Risks: accidental truncation of non-empty file would break assumption.
- Study notes: single-line output is intentional.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-many-rtn-failure.exp`
- Purpose: checks `-exec ... +` truth value vs process exit code when command fails.
- Symbols/config: `find_start f`, `/tmp -exec false {} + -printf ... -quit`.
- Dependencies: POSIX semantics for batched `-exec`.
- Integration role: validates distinction between expression truth and program status.
- Risks: `/tmp` content irrelevant due to `-quit` but path existence required.
- Study notes: expected printed line yet overall non-zero status.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-many-rtn-failure.xo`
- Purpose: output oracle for failure-status test.
- Symbols/config: `yep`.
- Dependencies: `-exec ... +` returns true in expression context.
- Integration role: confirms pipeline continues to `-printf`.
- Risks: harness must separately assert exit status; output alone is insufficient.
- Study notes: pairs with `.exp` `find_start f` mode.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-many-rtn-success.exp`
- Purpose: same as above but successful invoked command.
- Symbols/config: `-exec true {} +`.
- Dependencies: batched exec implementation.
- Integration role: verifies both expression truth and zero process status.
- Risks: none significant beyond `/tmp` availability.
- Study notes: contrasts only status expectation with failure variant.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-many-rtn-success.xo`
- Purpose: expected output for success case.
- Symbols/config: `yep`.
- Dependencies: `-printf` reached.
- Integration role: shared oracle text with failure case.
- Risks: requires status assertions external to `.xo`.
- Study notes: demonstrates why harness status mode matters.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-one-rtn-fail.exp`
- Purpose: tests `-exec ... \;` failure returns false in expression.
- Symbols/config: `-exec false \; -o ( -printf "yep" -quit )`.
- Dependencies: logical `-o` short-circuit semantics.
- Integration role: single-invocation exec return semantics coverage.
- Risks: grouping/escaping correctness is critical.
- Study notes: printed `yep` proves left side false.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-one-rtn-fail.xo`
- Purpose: oracle for failed `-exec \;` logic.
- Symbols/config: `yep`.
- Dependencies: right branch executes via `-o`.
- Integration role: confirms boolean behavior of `-exec \;`.
- Risks: output alone does not capture underlying command error text.
- Study notes: complements status expectations in comments.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-one-rtn-success.exp`
- Purpose: validates successful `-exec ... \;` yields true.
- Symbols/config: `-exec true \; -printf "yep" -quit`.
- Dependencies: standard `-exec` per-match behavior.
- Integration role: baseline true-path for single exec mode.
- Risks: none significant.
- Study notes: ensures `-printf` runs without `-o` fallback.

### `sources/base-system/findutils/find/testsuite/find.gnu/exec-one-rtn-success.xo`
- Purpose: output oracle for successful single exec.
- Symbols/config: `yep`.
- Dependencies: command invocation success.
- Integration role: paired with failure test for contrast.
- Risks: relies on `true` utility availability.
- Study notes: minimal signal, status implicit.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-hier.exp`
- Purpose: checks `-execdir ... +` batches are directory-local, not mixed.
- Symbols/config: `safe_path` gate, `tmp` and `tmp/two`.
- Dependencies: secure PATH requirement for `-execdir`.
- Integration role: validates execution grouping by working directory.
- Risks: skipped when PATH unsafe; hides regressions in some environments.
- Study notes: expected outputs show separate `./tmp` and `./two`.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-hier.xo`
- Purpose: oracle for hierarchical `-execdir` grouping.
- Symbols/config: two lines, one per directory context.
- Dependencies: directory-specific execution.
- Integration role: ensures no cross-dir argument coalescing.
- Risks: output order assumptions (root then child).
- Study notes: braces expansion path is `./name` style.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-in-unreadable.exp`
- Purpose: exercises `-execdir ... +` with unreadable child directory.
- Symbols/config: `chmod 300 tmp/sub`, `-maxdepth 1`.
- Dependencies: permission handling, `safe_path`.
- Integration role: robustness test around restricted subdirs.
- Risks: platform permission model may differ for owner/root.
- Study notes: cleanup resets perms to allow removal.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-multiple.exp`
- Purpose: comprehensive test of `-execdir` with `+` and `;` across many dirs/files.
- Symbols/config: script body prints `basename pwd` + arg, `SKIP_OLD` toggling, per-dir `runme`.
- Dependencies: shell, sort, harness multi-run support.
- Integration role: catches batching, cwd, and duplication bugs (incl. Savannah #29949 context).
- Risks: ordering tied to `LC_ALL=C sort`; locale drift mitigated locally.
- Study notes: validates each empty file seen exactly once per directory for both modes.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-multiple.xo`
- Purpose: expected matrix of directory basename to `./file` mappings.
- Symbols/config: 6 dirs (`a..f`) × 4 files.
- Dependencies: deterministic sort in helper script.
- Integration role: strong oracle for no duplicates/misses/mixed cwd.
- Risks: extra files (e.g., script itself) avoided by `-type f -empty`.
- Study notes: confirms argument paths are relative with `./` prefix.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-one.exp`
- Purpose: basic `-execdir ... \;` smoke test with `-name`.
- Symbols/config: safe path gate, match `fred`.
- Dependencies: `-execdir` security checks.
- Integration role: baseline correctness for single-entry execution.
- Risks: minimal; mostly verifies plumbing.
- Study notes: output should be `./fred`, not full path.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-one.xo`
- Purpose: expected output for single `-execdir`.
- Symbols/config: `./fred`.
- Dependencies: command executed in parent directory of match.
- Integration role: path-prefix behavior oracle.
- Risks: path formatting differences.
- Study notes: contrasts with `-exec` behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-pwd.exp`
- Purpose: verifies working directory for `-execdir ... +`.
- Symbols/config: executable empty script `tmp/foo`, `SKIP_OLD`.
- Dependencies: shell execution and cwd correctness.
- Integration role: detects running command in wrong directory.
- Risks: no `.xo` provided here; likely status-only expectation.
- Study notes: script lookup via `./foo` is key signal.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-pwd1.exp`
- Purpose: same cwd verification but for `-execdir ... \;`.
- Symbols/config: same fixture as previous with semicolon mode.
- Dependencies: per-match execdir behavior.
- Integration role: parity check between `+` and `;`.
- Risks: likewise output-less, relying on success/failure.
- Study notes: catches mode-specific cwd regressions.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-root-only.exp`
- Purpose: regression for root-only `-execdir ... +` spurious extra invocation.
- Symbols/config: `/ -mindepth 0 -maxdepth 0 -execdir echo == "{}" +`.
- Dependencies: safe path, root traversal edge handling.
- Integration role: bugfix guard for Bas van Gompel report.
- Risks: assumes access to `/` and stable root naming.
- Study notes: should produce one line only.

### `sources/base-system/findutils/find/testsuite/find.gnu/execdir-root-only.xo`
- Purpose: expected root-only output.
- Symbols/config: `== /`.
- Dependencies: normalized root argument representation.
- Integration role: ensures no empty pre-invocation.
- Risks: alternative root formatting in nonstandard environments.
- Study notes: directly encodes bug’s corrected behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/false.exp`
- Purpose: validates `-false` predicate in expression chain.
- Symbols/config: `-depth -print -false -print`.
- Dependencies: left-to-right evaluation and implicit AND.
- Integration role: confirms second `-print` suppressed by false.
- Risks: none major.
- Study notes: output should contain each node once.

### `sources/base-system/findutils/find/testsuite/find.gnu/false.xo`
- Purpose: oracle for `-false` behavior.
- Symbols/config: depth-ordered tree listing without duplicates.
- Dependencies: `-depth` ordering.
- Integration role: verifies short-circuit style in implicit AND chain.
- Risks: traversal ordering differences.
- Study notes: compare with `true.xo`/`gnu-or.xo`.

### `sources/base-system/findutils/find/testsuite/find.gnu/follow-arg-parent-symlink.exp`
- Purpose: checks command-line path containing parent symlink is followed correctly.
- Symbols/config: startpoint `tmp/link1/dir2`.
- Dependencies: path resolution through symlink in argument prefix.
- Integration role: argument-processing correctness for default follow mode.
- Risks: if implementation canonicalizes differently, output may change.
- Study notes: expected print preserves symlink component in displayed path.

### `sources/base-system/findutils/find/testsuite/find.gnu/follow-arg-parent-symlink.xo`
- Purpose: expected file found via symlinked parent.
- Symbols/config: `tmp/link1/dir2/foo`.
- Dependencies: traversal through `link1 -> dir1`.
- Integration role: oracle for startpoint symlink handling.
- Risks: path normalization could emit physical path instead.
- Study notes: logical-path preservation is central.

### `sources/base-system/findutils/find/testsuite/find.gnu/follow-basic.exp`
- Purpose: tests GNU `-follow` dereference behavior including broken links.
- Symbols/config: `-printf "%y %d %p"` over symlink args + directory.
- Dependencies: symlink semantics and depth reporting.
- Integration role: core follow-mode behavior check.
- Risks: depends on `/etc/passwd` existing and `/NOSUCHFILE` missing.
- Study notes: broken links remain `l`; valid links appear as `f`.

### `sources/base-system/findutils/find/testsuite/find.gnu/follow-basic.xo`
- Purpose: expected type/depth/path matrix for `-follow`.
- Symbols/config: includes both depth 0 arg entries and depth 1 traversal entries.
- Dependencies: dereference rules for args and discovered entries.
- Integration role: precise oracle for follow semantics.
- Risks: path ordering assumptions.
- Study notes: mirrors `posix-l.xo` closely.

### `sources/base-system/findutils/find/testsuite/find.gnu/fprint-unwritable.exp`
- Purpose: ensures `-fprint` fails when destination file is unwritable.
- Symbols/config: non-root gate, `chmod 444 tmp/unwritable`, `find_start f`.
- Dependencies: permission enforcement and harness failure mode.
- Integration role: output-action error-path coverage.
- Risks: root skip means privileged CI may miss regressions.
- Study notes: no `.xo`; status/diagnostic behavior is test target.

### `sources/base-system/findutils/find/testsuite/find.gnu/fprint0_stdout.exp`
- Purpose: validates `-fprint0` to `/dev/stdout`.
- Symbols/config: single file `tmp`, action `-fprint0 /dev/stdout`.
- Dependencies: `/dev/stdout` support.
- Integration role: null-delimited output behavior check.
- Risks: unusual platforms lacking `/dev/stdout`.
- Study notes: pairs with `print0.exp`.

### `sources/base-system/findutils/find/testsuite/find.gnu/fprint0_stdout.xo`
- Purpose: expected null-terminated output.
- Symbols/config: `tmp\0`.
- Dependencies: exact binary output handling in harness.
- Integration role: oracle for delimiter correctness.
- Risks: text viewers may hide NUL; test harness must compare raw bytes.
- Study notes: equivalent content to `print0.xo`.

### `sources/base-system/findutils/find/testsuite/find.gnu/fprintf-samefile.exp`
- Purpose: regression for shared destination detection when two `-fprintf` paths point to same inode.
- Symbols/config: symlink `tmp/same -> file`, manual read/compare `tmp/file`.
- Dependencies: internal shared-file open logic, Tcl file I/O.
- Integration role: verifies no truncation/corruption across repeated runs/options.
- Risks: race mentioned in comment not fully exercised.
- Study notes: explicit post-check makes this more than simple `.xo` compare.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnu-or.exp`
- Purpose: tests GNU `-or` synonym and boolean flow.
- Symbols/config: `-print -false -or -print`.
- Dependencies: operator precedence and short-circuit behavior.
- Integration role: parser and evaluator compatibility for GNU spelling.
- Risks: misunderstanding implicit `-a` around terms.
- Study notes: expects duplicated prints per entry.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnu-or.xo`
- Purpose: expected doubled output from OR expression.
- Symbols/config: each path appears twice.
- Dependencies: left `-print` always fires before `-false -or ...`.
- Integration role: oracle for boolean sequencing.
- Risks: ordering tied to traversal + expression order.
- Study notes: good contrast with `false.xo`.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnuand.exp`
- Purpose: tests explicit GNU `-and` operator.
- Symbols/config: `-name fred -and -print`.
- Dependencies: parser support for GNU alias.
- Integration role: syntax compatibility coverage.
- Risks: trivial test, narrow semantic depth.
- Study notes: only matching directory should print.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnuand.xo`
- Purpose: expected output for `-and` test.
- Symbols/config: `tmp/fred`.
- Dependencies: exact name match.
- Integration role: baseline oracle.
- Risks: none notable.
- Study notes: simple parser smoke test.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnunot.exp`
- Purpose: tests GNU `-not` operator alias.
- Symbols/config: `tmp -not -name fred -print`.
- Dependencies: unary negation handling.
- Integration role: syntax and predicate inversion correctness.
- Risks: root path `tmp` also matches due to name mismatch.
- Study notes: expected includes `tmp` and `tmp/jim`.

### `sources/base-system/findutils/find/testsuite/find.gnu/gnunot.xo`
- Purpose: oracle for `-not` behavior.
- Symbols/config: `tmp`, `tmp/jim`.
- Dependencies: name-filter logic.
- Integration role: confirms negation of `-name`.
- Risks: traversal ordering assumptions.
- Study notes: excludes `tmp/fred` only.

### `sources/base-system/findutils/find/testsuite/find.gnu/ilname.exp`
- Purpose: tests case-insensitive symlink target match `-ilname`.
- Symbols/config: symlink `tmp/two -> one`, query `One`.
- Dependencies: symlink target reading and case-folding.
- Integration role: GNU extension behavior coverage.
- Risks: locale-dependent case mapping generally avoided by ASCII sample.
- Study notes: match applies to link text, not file content.

### `sources/base-system/findutils/find/testsuite/find.gnu/ilname.xo`
- Purpose: expected match for `-ilname`.
- Symbols/config: `tmp/two`.
- Dependencies: symlink exists and points to `one`.
- Integration role: oracle for case-insensitive link-name predicate.
- Risks: none major.
- Study notes: counterpart to `lname.exp`.

### `sources/base-system/findutils/find/testsuite/find.gnu/iname.exp`
- Purpose: validates case-insensitive basename match `-iname`.
- Symbols/config: query `frED`.
- Dependencies: case-fold match implementation.
- Integration role: common GNU extension test.
- Risks: locale subtleties not explored.
- Study notes: straightforward positive match case.

### `sources/base-system/findutils/find/testsuite/find.gnu/iname.xo`
- Purpose: expected `-iname` output.
- Symbols/config: `tmp/fred`.
- Dependencies: ASCII case-insensitive compare.
- Integration role: oracle for `-iname`.
- Risks: none significant.
- Study notes: minimal fixture.

### `sources/base-system/findutils/find/testsuite/find.gnu/inum.exp`
- Purpose: tests inode-number predicate `-inum`.
- Symbols/config: `ls -1i` extracts inode of `tmp`; find on `tmp tmp2`.
- Dependencies: `ls` output format and inode support.
- Integration role: numeric-attribute predicate coverage.
- Risks: parsing `ls` can be brittle; assumes first token inode.
- Study notes: only `tmp` should share extracted inode.

### `sources/base-system/findutils/find/testsuite/find.gnu/inum.xo`
- Purpose: expected inode match output.
- Symbols/config: `tmp`.
- Dependencies: distinct inodes between `tmp` and `tmp2`.
- Integration role: oracle for `-inum`.
- Risks: exotic FS could reuse inode unexpectedly (unlikely immediately).
- Study notes: concise positive/negative split.

### `sources/base-system/findutils/find/testsuite/find.gnu/ipath.exp`
- Purpose: case-insensitive full-path match `-ipath`.
- Symbols/config: mixed-case query `Tmp/TOP/one`, stderr redirected.
- Dependencies: path matching and case-folding.
- Integration role: GNU path-predicate extension coverage.
- Risks: stderr redirection may mask diagnostics.
- Study notes: expects match on actual `tmp/top/ONE`.

### `sources/base-system/findutils/find/testsuite/find.gnu/ipath.xo`
- Purpose: expected match for `-ipath`.
- Symbols/config: `tmp/top/ONE`.
- Dependencies: case-insensitive whole-path compare.
- Integration role: oracle for `-ipath`.
- Risks: path canonicalization differences.
- Study notes: equivalent family with `iwholename`.

### `sources/base-system/findutils/find/testsuite/find.gnu/iregex1.exp`
- Purpose: tests case-insensitive regex predicate `-iregex`.
- Symbols/config: pattern `{tmp\(/d\)*}` over mixed-case path components.
- Dependencies: default regex engine and case folding.
- Integration role: regex predicate behavior guard.
- Risks: regex dialect assumptions; escaping must remain exact.
- Study notes: path `.../e` excluded as pattern stops at repeated `/d`.

### `sources/base-system/findutils/find/testsuite/find.gnu/iregex1.xo`
- Purpose: expected matches for `-iregex`.
- Symbols/config: `tmp`, `tmp/d`, `tmp/d/D`, `tmp/d/D/d`.
- Dependencies: case-insensitive matching.
- Integration role: oracle for recursive regex acceptance.
- Risks: regex engine edge differences.
- Study notes: confirms full-path match semantics, not basename.

### `sources/base-system/findutils/find/testsuite/find.gnu/iwholename.exp`
- Purpose: tests case-insensitive `-iwholename` alias behavior.
- Symbols/config: query `tmP/TOP/One`.
- Dependencies: whole-path predicate implementation.
- Integration role: alias/extension compatibility.
- Risks: alias deprecation differences across versions.
- Study notes: functionally similar to `-ipath`.

### `sources/base-system/findutils/find/testsuite/find.gnu/iwholename.xo`
- Purpose: expected `-iwholename` output.
- Symbols/config: `tmp/top/one`.
- Dependencies: case-insensitive comparison.
- Integration role: oracle for alias behavior.
- Risks: none notable.
- Study notes: easy cross-check with `wholename`/`ipath` tests.

### `sources/base-system/findutils/find/testsuite/find.gnu/lname.exp`
- Purpose: tests symlink target predicate `-lname` (case-sensitive).
- Symbols/config: link `tmp/two -> one`, query `one`.
- Dependencies: symlink readlink behavior.
- Integration role: GNU symlink predicate coverage.
- Risks: only simple target; no slash/relative complexity.
- Study notes: complements `ilname`.

### `sources/base-system/findutils/find/testsuite/find.gnu/lname.xo`
- Purpose: expected output for `-lname`.
- Symbols/config: `tmp/two`.
- Dependencies: exact target text match.
- Integration role: oracle for case-sensitive link-name test.
- Risks: none major.
- Study notes: one-line positive case.

### `sources/base-system/findutils/find/testsuite/find.gnu/mindepth-arg.exp`
- Purpose: validates legal argument `0` for `-mindepth` and `-maxdepth`.
- Symbols/config: setup proc `prepare`, loop over predicates.
- Dependencies: numeric argument parsing.
- Integration role: argument-validation acceptance test.
- Risks: relies on callback resetting tree each iteration.
- Study notes: ensures no false rejection of boundary value.

### `sources/base-system/findutils/find/testsuite/find.gnu/mindepth-arg.xo`
- Purpose: expected output for valid depth-arg tests.
- Symbols/config: `tmp/top`.
- Dependencies: `-quit` behavior and root inclusion.
- Integration role: oracle for accepted argument semantics.
- Risks: output reused across both predicate runs.
- Study notes: confirms root is visible at depth 0.

### `sources/base-system/findutils/find/testsuite/find.gnu/mindepth-badarg.exp`
- Purpose: rejects invalid args for `-mindepth`/`-maxdepth`.
- Symbols/config: bad arg set `{x 0x01 Fnord "" +1 1.2 -3 3e1}`, `find_start f`.
- Dependencies: strict integer parser.
- Integration role: negative argument-validation suite.
- Risks: interpretation of `+1` or scientific notation may vary if parser changes.
- Study notes: wide invalid sample prevents permissive regressions.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-opt.exp`
- Purpose: ensures optimizer does not reorder `-name` ahead of `-prune`.
- Symbols/config: `tmp/top -prune -name foo`.
- Dependencies: optimizer correctness and side-effect ordering.
- Integration role: guards semantic-preserving optimization.
- Risks: no output expected, so false positives possible if harness ignores stderr/status.
- Study notes: critical for expression rewriter logic.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-opt.xo`
- Purpose: empty expected output for `name-opt`.
- Symbols/config: blank oracle.
- Dependencies: prune should prevent descending to `foo`.
- Integration role: asserts no unintended match due to reordering.
- Risks: any incidental output causes failure.
- Study notes: absence is the signal.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-period.exp`
- Purpose: verifies wildcard `-name` matches leading-dot basenames per POSIX interpretation.
- Symbols/config: query `*ne`, dirs `.one` and `bane`.
- Dependencies: glob matching rules in `find`.
- Integration role: standards-interpretation regression coverage.
- Risks: historical ambiguity around dotfile matching.
- Study notes: references standards interpretation and Savannah bug.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-period.xo`
- Purpose: expected matches for `*ne`.
- Symbols/config: `tmp/top/bane`, `tmp/top/.one`.
- Dependencies: leading-dot inclusion.
- Integration role: oracle for resolved interpretation.
- Risks: order might vary if traversal changes.
- Study notes: confirms dot is not special for `-name` here.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-slash.exp`
- Purpose: tests `-name /` with root-like startpoints.
- Symbols/config: startpoints `/ ///`, `-maxdepth 0`.
- Dependencies: basename extraction for slash-only paths.
- Integration role: edge-case parsing/normalization test.
- Risks: nonstandard path normalization could collapse `///`.
- Study notes: checks both canonical and repeated slash forms.

### `sources/base-system/findutils/find/testsuite/find.gnu/name-slash.xo`
- Purpose: expected root-path outputs.
- Symbols/config: `/` and `///`.
- Dependencies: preservation of original startpoint text in output.
- Integration role: oracle for slash basename handling.
- Risks: implementations may normalize to `/` only.
- Study notes: tied to GNU behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/no-fdleak-test.exp`
- Purpose: runs test scenario with `GNU_FINDUTILS_FD_LEAK_CHECK` disabled.
- Symbols/config: env save/unset/restore, `safe_path`, `-execdir`.
- Dependencies: harness env mutation and leak-check feature flag.
- Integration role: detects bugs that appear only when instrumentation is off.
- Risks: assumes env var exists; if unset initially, `set oldval` may be fragile in strict Tcl contexts.
- Study notes: essentially duplicates `execdir-one` path under different runtime mode.

### `sources/base-system/findutils/find/testsuite/find.gnu/no-fdleak-test.xo`
- Purpose: expected output for no-fd-leak-check run.
- Symbols/config: `./fred`.
- Dependencies: same as execdir baseline.
- Integration role: oracle for behavior equivalence across flag modes.
- Risks: none beyond execdir behavior.
- Study notes: should match `execdir-one.xo`.

### `sources/base-system/findutils/find/testsuite/find.gnu/path.exp`
- Purpose: tests `-path` full-path matching (case-sensitive).
- Symbols/config: target `tmp/top/one`.
- Dependencies: full-path string comparison.
- Integration role: core path predicate verification.
- Risks: straightforward; limited to positive case.
- Study notes: compare with `wholename` and `ipath`.

### `sources/base-system/findutils/find/testsuite/find.gnu/path.xo`
- Purpose: expected `-path` match.
- Symbols/config: `tmp/top/one`.
- Dependencies: exact case/path.
- Integration role: oracle for path predicate.
- Risks: none notable.
- Study notes: baseline for case-insensitive variants.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm-slash.exp`
- Purpose: validates GNU extension `-perm /mode` (any bits).
- Symbols/config: file set with varied modes; query `-perm /555`.
- Dependencies: mode parsing and bitmask semantics.
- Integration role: non-POSIX permission predicate regression test.
- Risks: comment mentions short-circuit nuance but expression no longer uses it; potential stale comment confusion.
- Study notes: expected matches include any file with at least one of 555 bits.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm-slash.xo`
- Purpose: expected matches for `/555` semantics.
- Symbols/config: `050`, `555`, `400`, `700`.
- Dependencies: any-of-bit test.
- Integration role: oracle for extension behavior.
- Risks: output order from traversal of filenames.
- Study notes: excludes `200` and `000` as expected.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm.exp`
- Purpose: tests `-perm -0100` (all bits set form) behavior.
- Symbols/config: only file `tmp/fred` with 444, startpoint `tmp`.
- Dependencies: predicate applies to each visited node including directories.
- Integration role: guards against misunderstanding of directory execute bit.
- Risks: expected output is `tmp` (directory), which may surprise readers.
- Study notes: test intentionally demonstrates startpoint directory can match.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm.xo`
- Purpose: expected output for `-perm -0100`.
- Symbols/config: `tmp`.
- Dependencies: directory mode includes execute bit.
- Integration role: oracle clarifying match target.
- Risks: if tmp directory perms differ due umask/environment, could fail.
- Study notes: fixture doesn’t chmod `tmp`, so default mkdir mode matters.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm000.exp`
- Purpose: regression for `-perm /000` semantics (Savannah #14748).
- Symbols/config: files with `000` and default perms, query redirects stderr.
- Dependencies: GNU special-case handling for `/000`.
- Integration role: ensures `/000` matches everything (historical bug area).
- Risks: behavior is GNU-specific and non-intuitive.
- Study notes: includes directory and both files in expected output.

### `sources/base-system/findutils/find/testsuite/find.gnu/perm000.xo`
- Purpose: expected output for `/000` test.
- Symbols/config: `tmp`, `tmp/fred`, `tmp/wilma`.
- Dependencies: defined GNU semantics.
- Integration role: oracle for bugfix.
- Risks: portability mismatch with non-GNU implementations.
- Study notes: confirms “match all” interpretation.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-dflt.exp`
- Purpose: verifies default POSIX dereference mode (`-P`) behavior.
- Symbols/config: explicit `-P`, symlink and broken symlink, `%y %d %p`.
- Dependencies: symlink type reporting at arg and traversal levels.
- Integration role: baseline for comparing `-H` and `-L`.
- Risks: depends on target path existence/missing.
- Study notes: links remain `l` under `-P`.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-dflt.xo`
- Purpose: expected matrix for default/`-P`.
- Symbols/config: both links shown as `l` at depths 0 and 1.
- Dependencies: no dereference except logical traversal entries.
- Integration role: oracle for POSIX default mode.
- Risks: ordering across startpoints.
- Study notes: pairs with `posix-h` and `posix-l`.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-h.exp`
- Purpose: validates POSIX `-H` behavior (dereference command-line symlinks only).
- Symbols/config: `find_start p { -H ... -printf "H1: %y %d %p\n" }`.
- Dependencies: distinction between CLI args and encountered links.
- Integration role: mode-specific symlink semantics coverage.
- Risks: subtle depth/type expectations can be misread.
- Study notes: `tmp/LINK` at depth 0 becomes `f`; at depth 1 remains `l`.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-h.xo`
- Purpose: expected output for `-H` mode.
- Symbols/config: prefixed `H1:` lines distinguish this case.
- Dependencies: correct mixed dereference rules.
- Integration role: oracle for command-line-only following.
- Risks: path order sensitivity.
- Study notes: broken link never dereferenced.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-l.exp`
- Purpose: validates POSIX `-L` full dereference mode.
- Symbols/config: `-L ... -printf`.
- Dependencies: symlink following during traversal.
- Integration role: mode comparison and correctness.
- Risks: relies on live `/etc/passwd`.
- Study notes: only broken link remains type `l`.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-l.xo`
- Purpose: expected matrix for `-L`.
- Symbols/config: valid link appears as `f` at depths 0 and 1.
- Dependencies: dereference behavior.
- Integration role: oracle for full-follow mode.
- Risks: same as follow tests.
- Study notes: effectively mirrors `follow-basic.xo`.

### `sources/base-system/findutils/find/testsuite/find.gnu/posix-perminvalid.exp`
- Purpose: ensures invalid `-perm +a+x` is rejected under `POSIXLY_CORRECT=1`.
- Symbols/config: env save/set/restore around `find_start f`.
- Dependencies: POSIX-compat parsing branch.
- Integration role: standards compliance guard.
- Risks: environment restoration logic must handle unset case (it does).
- Study notes: negative test; no `.xo`, status is key.

### `sources/base-system/findutils/find/testsuite/find.gnu/print0.exp`
- Purpose: tests direct `-print0` behavior.
- Symbols/config: single tmp file.
- Dependencies: null-delimited writer.
- Integration role: baseline for NUL output action.
- Risks: binary comparison requirement.
- Study notes: same expected payload as `fprint0_stdout`.

### `sources/base-system/findutils/find/testsuite/find.gnu/print0.xo`
- Purpose: expected null-terminated output.
- Symbols/config: `tmp\0`.
- Dependencies: exact byte emission.
- Integration role: oracle for `-print0`.
- Risks: text tooling may hide NUL.
- Study notes: simple byte-level check.

### `sources/base-system/findutils/find/testsuite/find.gnu/print_stdout.exp`
- Purpose: tests `-fprint /dev/stdout` equivalence to print.
- Symbols/config: action writes to stdout pseudo-file.
- Dependencies: `/dev/stdout`.
- Integration role: output action interoperability check.
- Risks: platform/device-node availability.
- Study notes: should behave like regular `-print`.

### `sources/base-system/findutils/find/testsuite/find.gnu/print_stdout.xo`
- Purpose: expected output for `-fprint /dev/stdout`.
- Symbols/config: `tmp`.
- Dependencies: line-delimited text output.
- Integration role: oracle for action routing.
- Risks: newline handling differences.
- Study notes: one-line baseline.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-h.exp`
- Purpose: stress test `%p,%h,%f` formatting across many slash/path variants.
- Symbols/config: huge argument matrix, `-maxdepth 0`, format `"%p,%h,%f\n"`.
- Dependencies: path parser normalization and printf field extraction.
- Integration role: high-value edge-case regression for pathname decomposition.
- Risks: very sensitive to normalization rules; large oracle brittle but intentional.
- Study notes: originated from Savannah #12085 investigation.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-h.xo`
- Purpose: detailed oracle for `%p/%h/%f` under slash-heavy inputs.
- Symbols/config: many lines capturing exact decomposition.
- Dependencies: deterministic handling of redundant slashes/dots.
- Integration role: canonical behavior lock for path formatting internals.
- Risks: implementation changes in normalization will cause broad diffs.
- Study notes: use as reference when modifying path-splitting logic.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-nonlocal-symlink.exp`
- Purpose: tests `%Y` (referent type) vs `%y` (file type) on symlink.
- Symbols/config: symlink `LINK -> file`, format `"%p: %Y %y\n"`.
- Dependencies: link target stat/lstat dual behavior.
- Integration role: printf directive correctness for symlink metadata.
- Risks: requires referent present to show `f`.
- Study notes: demonstrates `%Y` and `%y` intentionally differ.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-nonlocal-symlink.xo`
- Purpose: expected `%Y/%y` output.
- Symbols/config: `tmp/foo/LINK: f l`.
- Dependencies: successful referent resolution.
- Integration role: oracle for directive semantics.
- Risks: broken link would alter `%Y`.
- Study notes: compact proof of dual-type reporting.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-reserved.exp`
- Purpose: checks graceful failure on reserved/invalid `%` directives.
- Symbols/config: three `find_start f` calls with `%(`, `%\{`, `%\[`.
- Dependencies: format parser error handling.
- Integration role: robustness and diagnostic-path coverage.
- Risks: no `.xo`; relies on failure status rather than text.
- Study notes: prevents crashes or undefined parsing behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-slash.exp`
- Purpose: tests `%f` basename for slash-only paths.
- Symbols/config: startpoints `/` and `///`, format `"%p %f\n"`.
- Dependencies: basename logic on root variants.
- Integration role: edge-case formatter correctness.
- Risks: normalization differences may collapse `///`.
- Study notes: similar scope as `name-slash`.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-slash.xo`
- Purpose: expected `%p %f` output for root variants.
- Symbols/config: `/ /` and `/// /`.
- Dependencies: `%f` should be `/` for root.
- Integration role: oracle for root basename formatting.
- Risks: platform/path normalization variance.
- Study notes: confirms `%p` preserves original token.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-symlink.exp`
- Purpose: extensive symlink `%y/%Y` matrix: valid, dangling, ENOTDIR, self-loop.
- Symbols/config: two format lines (`RESULT`, `RESULT2`) swapping `%y`/`%Y`.
- Dependencies: lstat/stat error classification (`N`, `L`).
- Integration role: strong regression guard for symlink status directives.
- Risks: environment-specific errno mapping could affect `%Y` codes.
- Study notes: includes `exec ls -ls tmp` diagnostic side output in test run context.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf-symlink.xo`
- Purpose: expected symlink directive outcomes.
- Symbols/config: `l f`, `l N`, `l L` pairs and reversed versions.
- Dependencies: correct `%Y` code mapping.
- Integration role: oracle for nuanced link-target states.
- Risks: self-loop detection must map to `L` consistently.
- Study notes: very useful when touching stat/printf code paths.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf.exp`
- Purpose: broad coverage of `-printf` directives, flags, widths, time formats.
- Symbols/config: fixed file mode/time, `TZ=UTC`, many `%` directives.
- Dependencies: locale/timezone stability and formatter implementation.
- Integration role: comprehensive functional baseline for printf subsystem.
- Risks: any locale/TZ leakage causes nondeterminism.
- Study notes: central reference test for formatting behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/printf.xo`
- Purpose: full oracle for `printf.exp`.
- Symbols/config: expected formatted values (depth, names, perms, timestamps, padding).
- Dependencies: fixed timestamp `1990-06-22T12:00Z` and UTC.
- Integration role: regression lock for formatting, alignment, numeric/time rendering.
- Risks: portability of sub-second precision formatting.
- Study notes: prioritize this file when reviewing formatter regressions.

### `sources/base-system/findutils/find/testsuite/find.gnu/printfHdfl.exp`
- Purpose: verifies `%H` default start-point when none specified is `"."`.
- Symbols/config: `find_start p { -maxdepth 0 -printf "%H" }`.
- Dependencies: startpoint defaulting logic.
- Integration role: edge behavior for `%H`.
- Risks: whitespace/newline handling minimal.
- Study notes: tiny but semantically important default case.

### `sources/base-system/findutils/find/testsuite/find.gnu/printfHdfl.xo`
- Purpose: expected `%H` default output.
- Symbols/config: `.`
- Dependencies: implicit search path.
- Integration role: oracle for `%H` fallback.
- Risks: none notable.
- Study notes: confirms documented default.

### `sources/base-system/findutils/find/testsuite/find.gnu/prune-default-print.exp`
- Purpose: checks that default `-print` still occurs when only `-prune` given.
- Symbols/config: command `tmp -prune`.
- Dependencies: default action insertion rules.
- Integration role: expression/action default semantics.
- Risks: optimizer or parser changes may suppress output.
- Study notes: canonical `-prune` behavior check.

### `sources/base-system/findutils/find/testsuite/find.gnu/prune-default-print.xo`
- Purpose: expected output for prune-default case.
- Symbols/config: `tmp`.
- Dependencies: default print enabled.
- Integration role: oracle for implicit print semantics.
- Risks: none major.
- Study notes: no descent needed; root printed.

### `sources/base-system/findutils/find/testsuite/find.gnu/quit.exp`
- Purpose: tests early termination with `-quit` in multi-startpoint traversal.
- Symbols/config: startpoints `tmp/top/one tmp/top/two`, expression includes `-name one -quit`.
- Dependencies: traversal order + quit semantics.
- Integration role: control-flow action correctness.
- Risks: ordering-sensitive; changes in traversal strategy alter results.
- Study notes: output stops immediately after matching `one`.

### `sources/base-system/findutils/find/testsuite/find.gnu/quit.xo`
- Purpose: expected partial output before quit.
- Symbols/config: `tmp/top/one/foo`, `tmp/top/one`.
- Dependencies: depth-first processing of first startpoint.
- Integration role: oracle for immediate termination.
- Risks: if order changes, expected lines differ.
- Study notes: second startpoint should be untouched.

### `sources/base-system/findutils/find/testsuite/find.gnu/regex1.exp`
- Purpose: tests default-regex-engine `-regex`.
- Symbols/config: pattern `{tmp\(/d\)*}`.
- Dependencies: default regex dialect and full-path matching.
- Integration role: regex predicate baseline.
- Risks: dialect assumptions if default engine changes.
- Study notes: excludes deeper `/e` unmatched suffix.

### `sources/base-system/findutils/find/testsuite/find.gnu/regex1.xo`
- Purpose: expected matches for `regex1`.
- Symbols/config: `tmp` through `tmp/d/d/d`.
- Dependencies: repeated `/d` path pattern.
- Integration role: oracle for default regex behavior.
- Risks: traversal order sensitivity.
- Study notes: compare with case-insensitive and posix-extended variants.

### `sources/base-system/findutils/find/testsuite/find.gnu/regex2.exp`
- Purpose: validates `-regextype posix-extended` with equivalent pattern.
- Symbols/config: pattern `{tmp(/d)*}` under explicit regex type.
- Dependencies: regextype switch mechanism.
- Integration role: ensures engine selection affects parsing as intended.
- Risks: unsupported regextype would break test.
- Study notes: expected same matches as `regex1`.

### `sources/base-system/findutils/find/testsuite/find.gnu/regex2.xo`
- Purpose: expected output for `regex2`.
- Symbols/config: same 4 paths as `regex1`.
- Dependencies: semantic equivalence of transformed pattern.
- Integration role: oracle for posix-extended mode.
- Risks: none notable.
- Study notes: good A/B for regex backend changes.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-copy.exp`
- Purpose: tests `-samefile` should not match mere copies.
- Symbols/config: `cp` creates duplicate-content files, query against `tmp/file1`.
- Dependencies: inode identity semantics.
- Integration role: distinguishes content equality vs inode sameness.
- Risks: cleanup commented out can leave temp state.
- Study notes: expected empty output is key.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-copy.xo`
- Purpose: empty oracle for copy non-match.
- Symbols/config: blank expected output.
- Dependencies: `cp` creates different inodes.
- Integration role: negative oracle for `-samefile`.
- Risks: hardlink-preserving copy tools would violate assumption, but `cp` default should not.
- Study notes: absence indicates correct inode comparison.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-link.exp`
- Purpose: tests `-samefile` positive on hardlink, negative on symlink under default mode.
- Symbols/config: hardlink `tmp/one/link`, symlink `tmp/one/symlink`.
- Dependencies: default `-P` style reference handling.
- Integration role: identity predicate semantics.
- Risks: cleanup commented out.
- Study notes: only hardlink should match in this mode.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-link.xo`
- Purpose: expected hardlink-only match.
- Symbols/config: `tmp/one/link`.
- Dependencies: inode equality.
- Integration role: oracle for `-samefile` with default dereference.
- Risks: if symlink dereference mode changes globally, output may expand.
- Study notes: baseline before `-L` variant test.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-missing.exp`
- Purpose: validates missing argument error for `-samefile`.
- Symbols/config: `find_start f ". -samefile"`.
- Dependencies: argument parser diagnostics.
- Integration role: negative CLI validation.
- Risks: no `.xo`; status-driven.
- Study notes: ensures graceful failure, not crash.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-p-brokenlink.exp`
- Purpose: tests `-P -samefile` behavior with broken symlink and hardlink-to-symlink.
- Symbols/config: `tmp/broken` symlink, `tmp/blink` hardlink to symlink inode.
- Dependencies: lstat-based identity under `-P`.
- Integration role: nuanced inode identity on symlink objects.
- Risks: symlink hardlink support can vary by filesystem.
- Study notes: both symlink inode aliases should match.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-p-brokenlink.xo`
- Purpose: expected matches for broken-link samefile under `-P`.
- Symbols/config: `tmp/blink`, `tmp/broken`.
- Dependencies: shared inode identity.
- Integration role: oracle for symlink-object comparison.
- Risks: ordering may vary slightly.
- Study notes: verifies not dereferencing broken target.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-same.exp`
- Purpose: tests matching file against itself as startpoint and child.
- Symbols/config: startpoints `tmp tmp/file`, predicate `-samefile tmp/file`.
- Dependencies: duplicate discovery from multiple roots.
- Integration role: verifies behavior with repeated logical object.
- Risks: duplicate output expected; dedup not applied.
- Study notes: confirms per-visit semantics.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-same.xo`
- Purpose: expected duplicate matches.
- Symbols/config: `tmp/file` appears twice.
- Dependencies: two traversal encounters.
- Integration role: oracle for no deduplication policy.
- Risks: optimizations that coalesce visited nodes would fail this.
- Study notes: intentional duplication.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-symlink.exp`
- Purpose: tests `-L` mode where symlink to same inode should match `-samefile`.
- Symbols/config: `-L tmp/one tmp/two -samefile tmp/file1`.
- Dependencies: dereference mode and inode comparison of referents.
- Integration role: mode-sensitive samefile behavior.
- Risks: cleanup commented out.
- Study notes: expects both hardlink and symlink in `one`.

### `sources/base-system/findutils/find/testsuite/find.gnu/samefile-symlink.xo`
- Purpose: expected matches under `-L`.
- Symbols/config: `tmp/one/link`, `tmp/one/symlink`.
- Dependencies: referent identity resolution.
- Integration role: oracle for dereferenced samefile semantics.
- Risks: relative symlink resolution must be correct.
- Study notes: `two/*` excluded as different referent.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-12230.exp`
- Purpose: regression ensuring `-false -execdir ... +` does not invoke command.
- Symbols/config: safe path gate, command with placeholder `"{}"`.
- Dependencies: boolean gating before action execution.
- Integration role: protects against unintended side-effect execution.
- Risks: no `.xo`; expects no output.
- Study notes: key for side-effect safety.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-17477.exp`
- Purpose: verifies lone `%` in `-printf` fails cleanly.
- Symbols/config: `find_start f { -maxdepth 0 -printf "test: %" }`.
- Dependencies: format parser end-of-string handling.
- Integration role: crash/error-path regression test.
- Risks: no explicit expected diagnostics.
- Study notes: should return failure, not undefined behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-17490.exp`
- Purpose: regression for coredump when `-regex` final argument.
- Symbols/config: `. -maxdepth 0 -regex x`.
- Dependencies: parser/evaluator stability.
- Integration role: crash-prevention guard.
- Risks: minimal semantic assertion beyond non-crash.
- Study notes: small but high-value stability test.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-17782.exp`
- Purpose: bugfix test for brace substitution inside quoted `-execdir` argument.
- Symbols/config: `-execdir echo "saw {}" \;`.
- Dependencies: placeholder substitution implementation.
- Integration role: ensures `./` prefix applies to substituted path, not surrounding literal.
- Risks: safe_path-gated.
- Study notes: exact output string is bug signal.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-17782.xo`
- Purpose: expected corrected expansion output.
- Symbols/config: `saw ./foo`.
- Dependencies: proper placeholder replacement.
- Integration role: oracle for quoted-brace bugfix.
- Risks: whitespace/quoting differences.
- Study notes: distinguishes from incorrect `./saw foo`-like behavior.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-18222.exp`
- Purpose: regression for `%H` truncation across multiple startpoints of different lengths.
- Symbols/config: startpoints `tmp/short tmp/longer`, format `%H`.
- Dependencies: internal buffer sizing/state reset.
- Integration role: formatter memory-safety/correctness guard.
- Risks: no cleanup at end (in snippet), possible residue.
- Study notes: ensures second longer string prints fully.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-18222.xo`
- Purpose: expected untruncated `%H` outputs.
- Symbols/config: two full startpoint names.
- Dependencies: per-entry `%H` correctness.
- Integration role: oracle for truncation bugfix.
- Risks: ordering depends on startpoint order.
- Study notes: direct regression signature.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-24169.exp`
- Purpose: manual expect-script checks `find -neweraa` exits status 1 and not killed/segfaulted.
- Symbols/config: custom `spawn`, `wait`, status decoding, `FTSFIND` check.
- Dependencies: Expect runtime, binary availability.
- Integration role: crash/exit-status robustness for malformed option usage.
- Risks: more complex harness code can itself fail; not using `find_start`.
- Study notes: stronger process-level assertion than normal tests.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-27563-execdir.exp`
- Purpose: regression for `find -L ... -execdir ls {} \;` path prefix behavior.
- Symbols/config: safe path gate, single file `yyyy`.
- Dependencies: `-L`, `-execdir`, placeholder formatting.
- Integration role: validates corrected output path under dereference mode.
- Risks: requires `ls` command behavior consistency.
- Study notes: expects `./yyyy`.

### `sources/base-system/findutils/find/testsuite/find.gnu/sv-bug-27563-execdir.xo`
- Purpose: expected output for bug #27563 test.
- Symbols/config: `./yyyy`.
- Dependencies: execdir cwd and argument rewrite.
- Integration role: oracle for regression fix.
- Risks: trivial but specific.
- Study notes: same style as other execdir output tests.

### `sources/base-system/findutils/find/testsuite/find.gnu/true.exp`
- Purpose: validates `-true` predicate leaves expression true and allows both prints.
- Symbols/config: `-print -true -print`.
- Dependencies: boolean constant predicate.
- Integration role: complement to `-false` test.
- Risks: none notable.
- Study notes: each visited entry should print twice.

### `sources/base-system/findutils/find/testsuite/find.gnu/true.xo`
- Purpose: expected doubled output under `-true`.
- Symbols/config: each depth-ordered path repeated.
- Dependencies: expression evaluation order.
- Integration role: oracle for constant true predicate.
- Risks: traversal-order dependence.
- Study notes: compare with `gnu-or.xo` for similar duplication pattern.

### `sources/base-system/findutils/find/testsuite/find.gnu/used-invarg.exp`
- Purpose: rejects invalid `-used` argument.
- Symbols/config: `find_start f {. -used ZZ}`.
- Dependencies: numeric parser for day counts.
- Integration role: negative input validation.
- Risks: none significant.
- Study notes: status failure expected.

### `sources/base-system/findutils/find/testsuite/find.gnu/used-missing.exp`
- Purpose: rejects missing `-used` argument.
- Symbols/config: `find_start f {. -used }`.
- Dependencies: argument-count validation.
- Integration role: CLI parser robustness.
- Risks: none notable.
- Study notes: another pure failure-path test.

### `sources/base-system/findutils/find/testsuite/find.gnu/user-invalid.exp`
- Purpose: rejects invalid `-user` values across several malformed tokens.
- Symbols/config: loop over `:`, `""`, `14JJ`, `10.3`, `-4`.
- Dependencies: username/uid parser and lookup handling.
- Integration role: argument validation hardening.
- Risks: empty-string quoting behavior depends on Tcl expansion (here explicit list value).
- Study notes: broad negative sample set.

### `sources/base-system/findutils/find/testsuite/find.gnu/wholename.exp`
- Purpose: tests `-wholename` full-path match.
- Symbols/config: query `tmp/top/one`.
- Dependencies: GNU alias/predicate behavior.
- Integration role: compatibility with `-path` family.
- Risks: mostly duplicate coverage.
- Study notes: case-sensitive positive match baseline.

### `sources/base-system/findutils/find/testsuite/find.gnu/wholename.xo`
- Purpose: expected output for `-wholename`.
- Symbols/config: `tmp/top/one`.
- Dependencies: exact full-path comparison.
- Integration role: oracle for alias behavior.
- Risks: none major.
- Study notes: pairs with `iwholename`.

### `sources/base-system/findutils/find/testsuite/find.gnu/xtype-symlink.exp`
- Purpose: tests `-xtype f` on a symlink argument.
- Symbols/config: `tmp/LINK -> file`, predicate `-xtype f`.
- Dependencies: xtype semantics (tests referent type with default follow rules context).
- Integration role: type-predicate correctness around symlinks.
- Risks: semantics can be subtle across `-P/-L/-H` modes.
- Study notes: expected to match link path itself.

### `sources/base-system/findutils/find/testsuite/find.gnu/xtype-symlink.xo`
- Purpose: expected `-xtype f` match output.
- Symbols/config: `tmp/LINK`.
- Dependencies: referent is regular file.
- Integration role: oracle for xtype-on-link behavior.
- Risks: mode changes could alter result.
- Study notes: concise symlink-specific check.

### `sources/base-system/findutils/find/testsuite/find.gnu/xtype.exp`
- Purpose: broader `-xtype l` vs `! -xtype l` behavior with `-H` and mixed links.
- Symbols/config: comma operator with two print branches.
- Dependencies: `-H` dereference rules, xtype logic.
- Integration role: nuanced type classification regression test.
- Risks: output includes repeated entries due to multiple startpoints and expression arms.
- Study notes: demonstrates that same pathname can appear in different contexts/types.

### `sources/base-system/findutils/find/testsuite/find.gnu/xtype.xo`
- Purpose: expected composite output for `xtype.exp`.
- Symbols/config: prefixed lines indicate branch (`is l` / `is not l`).
- Dependencies: combined effects of startpoint handling and traversal.
- Integration role: oracle for complex xtype semantics.
- Risks: ordering and duplication are intentional but fragile to traversal strategy.
- Study notes: use carefully when debugging symlink/type regressions across `-H` mode.

