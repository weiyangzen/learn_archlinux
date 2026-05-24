# Research: sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions2.exp

Source group: `group-002083-693a91923769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/findutils/find/testsuite/find.posix/and.exp`
- **Purpose/role:** Positive POSIX test for logical AND semantics with `-name fred -a -print`; sets up `tmp/{fred,jim}` and runs via `find_start p`.
- **Symbols/deps/config:** Depends on harness proc `find_start`; uses shell `rm/mkdir`.
- **Risks/study notes:** Validates parser/evaluator precedence for explicit `-a` in a minimal tree.

### `sources/base-system/findutils/find/testsuite/find.posix/and.xo`
- **Purpose/role:** Golden output for `and.exp` (`tmp/fred` only).
- **Integration/deps:** Consumed by harness output comparison.
- **Risks/study notes:** Any traversal/output-format change will fail this strict fixture.

### `sources/base-system/findutils/find/testsuite/find.posix/bracket-depth.exp`
- **Purpose/role:** Regression guard that grouped `\( -depth \)` does not cause fatal parse/runtime error when combined with `-false -print`.
- **Symbols/deps/config:** Uses parenthesized expression tokens and `find_start p`.
- **Risks/study notes:** Mostly checks non-crash behavior, not rich output semantics.

### `sources/base-system/findutils/find/testsuite/find.posix/depth1.exp`
- **Purpose/role:** Reproduces old depth-order bug (referenced bug thread) with large synthetic tree; runs `find ... -depth -type d -print`.
- **Symbols/deps/config:** Heavy setup via many `mkdir/touch`; key predicate combo is `-depth -type d`.
- **Risks/study notes:** Expensive/fragile test data; useful for confirming post-order directory visitation under load.

### `sources/base-system/findutils/find/testsuite/find.posix/depth1.xo`
- **Purpose/role:** Expected directory output for `depth1.exp` in depth-first/post-order.
- **Integration/deps:** Baseline for strict ordering assertions.
- **Risks/study notes:** Sensitive to traversal order implementation details.

### `sources/base-system/findutils/find/testsuite/find.posix/dotdotfiles.exp`
- **Purpose/role:** Regression test for entries beginning with `..` (Savannah #45090) to ensure they are not skipped.
- **Symbols/deps/config:** Creates `tmp/..tmp`; runs bare `find_start p {tmp}`.
- **Risks/study notes:** Exercises path filtering logic that can accidentally treat names as pseudo-parent markers.

### `sources/base-system/findutils/find/testsuite/find.posix/dotdotfiles.xo`
- **Purpose/role:** Expected inclusion of both `tmp` and `tmp/..tmp`.
- **Integration/deps:** Output oracle for regression coverage.
- **Risks/study notes:** Confirms literal filename handling, not semantic `..` path traversal.

### `sources/base-system/findutils/find/testsuite/find.posix/empty-parens.exp`
- **Purpose/role:** Negative parser test: empty `\(` `\)` group should be rejected.
- **Symbols/deps/config:** `find_start f` indicates expected failure path.
- **Risks/study notes:** Ensures syntax diagnostics stay strict and POSIX-compatible.

### `sources/base-system/findutils/find/testsuite/find.posix/exec-nogaps.exp`
- **Purpose/role:** Tests `-exec ... \;` and `-exec ... \+` over a large file list to ensure no dropped arguments/“gaps”.
- **Symbols/deps/config:** `OPTIMISATION_LEVELS {3}`, generated helper script `tmp/list.sh`, and fixture file list read from `.xo`; uses `find_start p`.
- **Dependencies/integration:** Relies on shell tools (`sh`, `chmod`, `echo`) and harness batching behavior.
- **Risks/study notes:** `flie_list` typo and empty `foreach` body are suspicious; study whether harness or external setup creates files, otherwise test intent may be partially masked.

### `sources/base-system/findutils/find/testsuite/find.posix/exec-nogaps.xo`
- **Purpose/role:** Massive expected list (`tmp/a/1`…`tmp/a/7200`) used as argument corpus and output oracle.
- **Integration/deps:** Drives both setup input and output verification in `exec-nogaps.exp`.
- **Risks/study notes:** Very large fixture increases runtime and maintenance cost.

### `sources/base-system/findutils/find/testsuite/find.posix/exec-one.exp`
- **Purpose/role:** Basic `-exec ... \;` correctness with `-name fred`.
- **Symbols/deps/config:** `find_start p {tmp -name fred -exec echo \{\} \; }`.
- **Risks/study notes:** Minimal smoke test for single-invocation exec path formatting (`{}` substitution).

### `sources/base-system/findutils/find/testsuite/find.posix/exec-one.xo`
- **Purpose/role:** Expected single line `tmp/fred`.
- **Integration/deps:** Golden output for `exec-one.exp`.
- **Risks/study notes:** Confirms exact emitted path text.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions1.exp`
- **Purpose/role:** Ensures token `\(1` is treated as filename/start point, not expression syntax, and does not crash.
- **Symbols/deps/config:** Creates literal file name `"(1 "` then runs `find_start p { \(1 }`.
- **Risks/study notes:** Protects command-line tokenizer boundary between paths and predicates.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions1.xo`
- **Purpose/role:** Expected output literal `(1`.
- **Integration/deps:** Verifies filename preservation through parser.
- **Risks/study notes:** Sensitive to escaping/normalization changes.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions2.exp`
- **Purpose/role:** Same class as above for filename `!2` (should not be parsed as NOT operator).
- **Symbols/deps/config:** `find_start p { !2 }`.
- **Risks/study notes:** Guards path-vs-expression disambiguation.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions2.xo`
- **Purpose/role:** Expected literal output `!2`.
- **Integration/deps:** Oracle for expression-token ambiguity.
- **Risks/study notes:** Breaks if parser eagerly interprets leading `!`.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions3.exp`
- **Purpose/role:** Ensures filename `)` is handled as file path, not unmatched close-paren syntax.
- **Symbols/deps/config:** `find_start p { \) }`.
- **Risks/study notes:** Parser robustness around escaped metacharacter filenames.

### `sources/base-system/findutils/find/testsuite/find.posix/files-not-expressions3.xo`
- **Purpose/role:** Expected literal output `)`.
- **Integration/deps:** Fixture for escaping/tokenization behavior.
- **Risks/study notes:** Sensitive to shell escaping and harness quoting.

### `sources/base-system/findutils/find/testsuite/find.posix/group-empty.exp`
- **Purpose/role:** Negative diagnostic test for empty `-group ""` argument.
- **Symbols/deps/config:** `find_start f`.
- **Risks/study notes:** Ensures argument validator catches empty-but-present values.

### `sources/base-system/findutils/find/testsuite/find.posix/group-missing.exp`
- **Purpose/role:** Negative diagnostic test for missing `-group` argument.
- **Symbols/deps/config:** `find_start f { tmp -group }`.
- **Risks/study notes:** Distinguishes missing operand from empty string case.

### `sources/base-system/findutils/find/testsuite/find.posix/grouping.exp`
- **Purpose/role:** Tests grouping with NOT and OR: `\! ( -name fred -o -name tmp ) -print`.
- **Symbols/deps/config:** Explicit escaped parens; `find_start p`.
- **Risks/study notes:** Checks parser precedence and boolean evaluator correctness.

### `sources/base-system/findutils/find/testsuite/find.posix/grouping.xo`
- **Purpose/role:** Expected result `tmp/jim` only.
- **Integration/deps:** Confirms grouped expression semantics.
- **Risks/study notes:** Any precedence regression shows here quickly.

### `sources/base-system/findutils/find/testsuite/find.posix/links.exp`
- **Purpose/role:** Validates numeric `-links` predicates (`-5`, `5`, `+5`) with hardlink counts.
- **Symbols/deps/config:** Creates 4/5/6-link files and uses grouped `-exec echo ...`.
- **Dependencies/integration:** Depends on `ln`, filesystem hardlink support, and predicate evaluator.
- **Risks/study notes:** Link-count semantics can vary on unusual filesystems.

### `sources/base-system/findutils/find/testsuite/find.posix/links.xo`
- **Purpose/role:** Expected classification lines: `under5`, `exactly5`, `over5`.
- **Integration/deps:** Oracle for numeric comparison semantics.
- **Risks/study notes:** Output order matters.

### `sources/base-system/findutils/find/testsuite/find.posix/mtime0.exp`
- **Purpose/role:** Regression for off-by-one-second `-mtime 0` bug (Savannah #22056).
- **Symbols/deps/config:** Uses setup hook `prep` to `touch` immediately before run via `find_start p ... prep`.
- **Risks/study notes:** Time-sensitive test; can be flaky under clock skew or slow environments.

### `sources/base-system/findutils/find/testsuite/find.posix/mtime0.xo`
- **Purpose/role:** Expected inclusion of freshly touched file `tmp/x`.
- **Integration/deps:** Confirms day-bucket boundary logic.
- **Risks/study notes:** Fragile if test execution delayed significantly.

### `sources/base-system/findutils/find/testsuite/find.posix/name-missing.exp`
- **Purpose/role:** Negative test for missing `-name` argument.
- **Symbols/deps/config:** `find_start f`.
- **Risks/study notes:** Ensures parser emits diagnostic, not undefined behavior.

### `sources/base-system/findutils/find/testsuite/find.posix/name.exp`
- **Purpose/role:** Basic positive `-name fred -print` behavior.
- **Symbols/deps/config:** Minimal tree setup and `find_start p`.
- **Risks/study notes:** Core smoke test for basename matching.

### `sources/base-system/findutils/find/testsuite/find.posix/name.xo`
- **Purpose/role:** Expected `tmp/fred`.
- **Integration/deps:** Golden output for `name.exp`.
- **Risks/study notes:** Confirms no accidental directory self-match.

### `sources/base-system/findutils/find/testsuite/find.posix/nameslash.exp`
- **Purpose/role:** Tests trailing-slash start points and `-name` matching; tied to POSIX interpretation note and bug #20970.
- **Symbols/deps/config:** Start paths `tmp/foo/// tmp/bar///`; expression `-name foo -o -name 'bar?*'`.
- **Risks/study notes:** Validates pathname normalization vs basename matching edge cases.

### `sources/base-system/findutils/find/testsuite/find.posix/nameslash.xo`
- **Purpose/role:** Expected only `tmp/foo///`.
- **Integration/deps:** Oracle for trailing-slash + pattern behavior.
- **Risks/study notes:** Output preserves slash form, so normalization changes can break it.

### `sources/base-system/findutils/find/testsuite/find.posix/parent.exp`
- **Purpose/role:** Tests handling of unreadable parent directory while targeting readable child path argument.
- **Symbols/deps/config:** `chmod a-rw tmp`, run `find_start p {tmp/dir}`, then restore perms.
- **Risks/study notes:** Permission model may differ across platforms/users; designed to catch overzealous parent access checks.

### `sources/base-system/findutils/find/testsuite/find.posix/parent.xo`
- **Purpose/role:** Expected output `tmp/dir`.
- **Integration/deps:** Confirms command-line argument handling under restricted parent perms.
- **Risks/study notes:** Could be environment-sensitive if test user has elevated privileges.

### `sources/base-system/findutils/find/testsuite/find.posix/perm-X.exp`
- **Purpose/role:** Verifies symbolic mode `-perm -u+w,a+X` semantics (`X` only for dirs/executable files).
- **Symbols/deps/config:** Mixes regular file, executable file, and pruned subdir; expression `\( ! -name sub -o -prune \) ...`.
- **Risks/study notes:** Good reference for subtle `X` behavior in permission matching.

### `sources/base-system/findutils/find/testsuite/find.posix/perm-X.xo`
- **Purpose/role:** Expected matches: `tmp`, `tmp/empty`, `tmp/empty-xxx` (excluding pruned `sub`).
- **Integration/deps:** Output oracle for symbolic permission predicate.
- **Risks/study notes:** Depends on exact mode bits set in setup.

### `sources/base-system/findutils/find/testsuite/find.posix/perm-vanilla.exp`
- **Purpose/role:** Tests octal `-perm` and `-perm -MODE` semantics; uses short-circuit workaround via `-exec false`.
- **Symbols/deps/config:** Files with modes `400/555/700`; expression combines two parenthesized branches with `-o`.
- **Risks/study notes:** Strong study example of forcing both branches in boolean expressions.

### `sources/base-system/findutils/find/testsuite/find.posix/perm-vanilla.xo`
- **Purpose/role:** Expected lines identifying exact and superset mode matches.
- **Integration/deps:** Validates both `-perm 400` and `-perm -400`.
- **Risks/study notes:** Strict ordering and echo text are part of the assertion.

### `sources/base-system/findutils/find/testsuite/find.posix/posixnot.exp`
- **Purpose/role:** Simple POSIX NOT operator test: `\! -name fred -print`.
- **Symbols/deps/config:** `find_start p` on small tree.
- **Risks/study notes:** Confirms unary `!` semantics and default traversal inclusion.

### `sources/base-system/findutils/find/testsuite/find.posix/posixnot.xo`
- **Purpose/role:** Expected matches `tmp` and `tmp/jim`.
- **Integration/deps:** Oracle for NOT behavior.
- **Risks/study notes:** Includes root path, so default print rules are implicitly tested.

### `sources/base-system/findutils/find/testsuite/find.posix/prune-result.exp`
- **Purpose/role:** Checks `-prune` return value remains true even with `-depth`.
- **Symbols/deps/config:** `tmp -depth -name a -prune -o -print`.
- **Risks/study notes:** Focuses on boolean return semantics of action predicate, not just traversal pruning.

### `sources/base-system/findutils/find/testsuite/find.posix/prune-result.xo`
- **Purpose/role:** Expected `tmp` and `tmp/a/f`.
- **Integration/deps:** Shows that `-depth` changes traversal timing but prune truthiness still affects `-o`.
- **Risks/study notes:** Useful for diagnosing expression-evaluation bugs.

### `sources/base-system/findutils/find/testsuite/find.posix/prune-stat.exp`
- **Purpose/role:** Ensures `-prune` has stat info available and can act on `-name b`.
- **Symbols/deps/config:** `tmp -name b -prune -o -print`.
- **Risks/study notes:** Guards interaction between pruning and metadata-dependent predicates.

### `sources/base-system/findutils/find/testsuite/find.posix/prune-stat.xo`
- **Purpose/role:** Expected output excludes pruned `tmp/b`, includes other entries.
- **Integration/deps:** Oracle for prune side effects.
- **Risks/study notes:** Traversal order and inclusion of root are part of behavior contract.

### `sources/base-system/findutils/find/testsuite/find.posix/prune.exp`
- **Purpose/role:** Canonical prune test: skip subtree `jim` while printing others.
- **Symbols/deps/config:** `-name jim -prune -o -print`; cleanup line is commented out.
- **Risks/study notes:** Commented cleanup may leave residue if harness does not isolate temp dirs.

### `sources/base-system/findutils/find/testsuite/find.posix/prune.xo`
- **Purpose/role:** Expected output `tmp`, `tmp/fred`, `tmp/shiela` (no `jim` subtree).
- **Integration/deps:** Confirms prune suppresses descent and output for that branch.
- **Risks/study notes:** Misspelling `shiela` is fixture data, not logic issue.

### `sources/base-system/findutils/find/testsuite/find.posix/size-invalid.exp`
- **Purpose/role:** Negative tests for invalid `-size` operands (bad units/forms/empty).
- **Symbols/deps/config:** Iterates sizes `{ w b c k m G "" +-1 +-1G 1.2k }` with `find_start f`.
- **Risks/study notes:** Good validator coverage; behavior may evolve if parser accepts additional suffixes.

### `sources/base-system/findutils/find/testsuite/find.posix/size-missing.exp`
- **Purpose/role:** Negative test for missing `-size` argument.
- **Symbols/deps/config:** `find_start f { tmp -size }`.
- **Risks/study notes:** Complements `size-invalid.exp` by isolating missing-operand diagnostic path.

### `sources/base-system/findutils/find/testsuite/find.posix/sizes.exp`
- **Purpose/role:** Functional matrix for block-based `-size` comparisons (`-1`, `1`, `+1`, `-2`, `2`, `+2`) with known byte sizes.
- **Symbols/deps/config:** Creates files at 0/511/512/513/1024 bytes; uses comma operator to run multiple `-printf` actions in one traversal.
- **Dependencies/integration:** Depends on `dd` and `-printf` formatting support.
- **Risks/study notes:** Critical for understanding rounding to 512-byte units; ordering tied to expression structure.

### `sources/base-system/findutils/find/testsuite/find.posix/sizes.xo`
- **Purpose/role:** Expected labeled matches showing bucket behavior by file size.
- **Integration/deps:** Oracle for numeric comparison + block rounding semantics.
- **Risks/study notes:** Any change to block-size interpretation will surface here immediately.

### `sources/base-system/findutils/find/testsuite/find.posix/sizetype.exp`
- **Purpose/role:** Combined predicate check `-size 0c -type f`.
- **Symbols/deps/config:** Minimal setup with empty regular file and `find_start p`.
- **Risks/study notes:** Validates conjunction of type and byte-size unit `c`.

### `sources/base-system/findutils/find/testsuite/find.posix/sizetype.xo`
- **Purpose/role:** Expected output `tmp/empty`.
- **Integration/deps:** Golden output for combined filter test.
- **Risks/study notes:** Straightforward, low flake risk.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-11175.exp`
- **Purpose/role:** Regression for Savannah #11175: pruning should not trigger permission checks on pruned dir internals.
- **Symbols/deps/config:** Restrictive perms on `tmp/noxdir`; expression `-name noxdir -prune -type d -print`.
- **Risks/study notes:** Permission-sensitive; validates prune short-circuit against descent/stat paths.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-11175.xo`
- **Purpose/role:** Expected `tmp/noxdir`.
- **Integration/deps:** Oracle ensuring directory itself is matchable/printable while pruned.
- **Risks/study notes:** Confirms no false error path.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-12181.exp`
- **Purpose/role:** Regression for Savannah #12181: `find -H symlink` should operate correctly.
- **Symbols/deps/config:** Creates `link -> tmp`; runs `find_start p { -H link }`.
- **Risks/study notes:** Exercises command-line symlink dereference mode behavior.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-12181.xo`
- **Purpose/role:** Expected output `link`.
- **Integration/deps:** Oracle for `-H` handling of argv symlink.
- **Risks/study notes:** Sensitive to mode semantics differences (`-H/-L/-P`).

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-15235.exp`
- **Purpose/role:** Regression for directory parsing with metachar-like literal names `\(1`, `\!2`, `\,`, `\)`.
- **Symbols/deps/config:** Builds quirky directory/file names and runs plain traversal.
- **Risks/study notes:** Strong parser/tokenizer boundary test for escaped literals.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-15235.xo`
- **Purpose/role:** Expected full listing of those literal-named paths.
- **Integration/deps:** Oracle for literal preservation in output.
- **Risks/study notes:** Output depends on exact tree walk order.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-19605.exp`
- **Purpose/role:** Regression for symlink loop detection under `-L`.
- **Symbols/deps/config:** Creates loop `a -> b`, `b -> a`; runs `find_start f {-L tmp -false -print}` expecting failure/error path.
- **Risks/study notes:** Important safety test against infinite traversal/assertion failures.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-19613.exp`
- **Purpose/role:** Regression for `find -L -type f` behavior in symlink loops; should still find normal file and return error for loop.
- **Symbols/deps/config:** Loop in `tmp/subdir`, plus `tmp/vanilla`; run `find_start f { -L tmp  -depth -type f}`.
- **Risks/study notes:** Dual expectation (partial output + nonzero status) is subtle and valuable.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-19613.xo`
- **Purpose/role:** Expected successful file output subset: `tmp/vanilla`.
- **Integration/deps:** Used with failure-mode run to distinguish crash vs correct degraded behavior.
- **Risks/study notes:** Ensures loop errors do not suppress unrelated valid matches.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-19617.exp`
- **Purpose/role:** Regression for nonexistent command-line args detection across `-P`, `-H`, `-L`.
- **Symbols/deps/config:** Runs three `find_start f` invocations on missing path.
- **Risks/study notes:** Validates consistent error handling independent of symlink mode.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-25359.exp`
- **Purpose/role:** Regression for `-H` misclassifying non-argument symlinks as files (Savannah #25359).
- **Symbols/deps/config:** Creates `tmp/symlink -> /`; test `-H tmp -type l -print`.
- **Risks/study notes:** Ensures dereference policy applies only to command-line symlink roots.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-25359.xo`
- **Purpose/role:** Expected output `tmp/symlink`.
- **Integration/deps:** Oracle for correct link-type classification under `-H`.
- **Risks/study notes:** Sensitive to traversal stat/lstat selection logic.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-27563-exec.exp`
- **Purpose/role:** Regression for `find -L ... -exec ls {} \;` output correctness (Savannah #27563).
- **Symbols/deps/config:** Creates `tmp/yyyy`; run `-L tmp -name yyyy -exec ls \{\} \;`.
- **Risks/study notes:** Exercises `-exec` path substitution under logical-visit mode.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-27563-exec.xo`
- **Purpose/role:** Expected line `tmp/yyyy`.
- **Integration/deps:** Oracle for correct argument passed to `ls`.
- **Risks/study notes:** External command output format assumptions are minimal here.

### `sources/base-system/findutils/find/testsuite/find.posix/sv-bug-30777.exp`
- **Purpose/role:** Negative test for invalid `-exec ... {} ... \+` token form (`FOO{}` should be rejected).
- **Symbols/deps/config:** `find_start f`.
- **Risks/study notes:** Protects strict parser validation for `\+` batching syntax.

### `sources/base-system/findutils/find/testsuite/find.posix/typearg.exp`
- **Purpose/role:** Negative tests for invalid `-type` arguments (`Z`, `ZZ`).
- **Symbols/deps/config:** Loop over bad values with `find_start f`.
- **Risks/study notes:** Confirms type predicate validates single known type letters.

### `sources/base-system/findutils/find/testsuite/find.posix/typesize.exp`
- **Purpose/role:** Combined predicate order variant: `-type f -size 0c`.
- **Symbols/deps/config:** Same setup pattern as `sizetype.exp`; `find_start p`.
- **Risks/study notes:** Checks commutativity/interaction of predicates irrespective of order.

### `sources/base-system/findutils/find/testsuite/find.posix/typesize.xo`
- **Purpose/role:** Expected `tmp/empty`.
- **Integration/deps:** Oracle for combined filter variant.
- **Risks/study notes:** Low complexity sanity fixture.

### `sources/base-system/findutils/find/testsuite/find.posix/user-empty.exp`
- **Purpose/role:** Negative diagnostic test for empty `-user ""` argument.
- **Symbols/deps/config:** `find_start f`.
- **Risks/study notes:** Ensures user-argument parser rejects empty values cleanly.

### `sources/base-system/findutils/find/testsuite/find.posix/user-missing.exp`
- **Purpose/role:** Negative diagnostic test for missing `-user` operand.
- **Symbols/deps/config:** `find_start f { tmp -user }`.
- **Risks/study notes:** Complements `user-empty.exp`; catches missing-argument path specifically.

