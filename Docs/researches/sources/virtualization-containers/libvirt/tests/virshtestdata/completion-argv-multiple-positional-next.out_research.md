# Research: sources/virtualization-containers/libvirt/tests/virshtestdata/completion-argv-multiple-positional-next.out

Source group: `group-032240-fdbf83111c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/argument-assignment.in`
- **Purpose & integration:** Input corpus for virsh CLI parser tests around `setvcpus`, validating equivalent argument-placement forms.
- **Key symbols/config:** Positional `<domain> <count>`, long options `--domain`, `--count`, and `--opt=value` vs split tokens.
- **Risks & study notes:** Any parser refactor can break normalization of mixed positional/optional forms; this file is the canonical permutation set.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/argument-assignment.out`
- **Purpose & integration:** Golden output proving all input variants resolve to the same parsed option data.
- **Key symbols/config:** Repeated `domain(optdata): test`, `count(optdata): 2`, and domain-lookup tracing (`trying as domain NAME`).
- **Risks & study notes:** Ordering of debug lines is asserted; parser logging or option-processing order changes can cause false regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/attach-disk.in`
- **Purpose & integration:** Large matrix test for `attach-disk --print-xml` argument handling, including valid/invalid source types, device types, modes, addresses, and network-source fields.
- **Key symbols/config:** `--sourcetype`, `--type`, `--driver`, `--subdriver`, `--cache`, `--mode`, `--alias`, `--rawio`, `--multifunction`, `--address`, `--source-protocol/host-*`.
- **Risks & study notes:** High combinatorial surface; parser/validator behavior is tightly coupled to target bus (`hda/sda/vda`) and address grammar.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/attach-disk.out`
- **Purpose & integration:** Expected XML/error stream for the attach-disk matrix; documents accepted coercions and rejection messages.
- **Key symbols/config:** XML emission for `<disk>`, `<driver>`, `<address>` (drive/usb/pci/ccw), and explicit diagnostics (unknown source type, invalid address, missing dependent option).
- **Risks & study notes:** Error text is part of compatibility contract in tests; even benign wording updates can fail suites.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/blkiotune.in`
- **Purpose & integration:** Exercises reading and then updating block I/O tunables for domain `fv0`.
- **Key symbols/config:** `--weight`, `--device-weights`, `--device-read/write-{iops,bytes}-sec`.
- **Risks & study notes:** Confirms write then readback consistency; depends on test driver’s deterministic initial values.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/blkiotune.out`
- **Purpose & integration:** Golden before/after values for blkiotune configuration.
- **Key symbols/config:** Baseline `800/700` values then updated `500/1000` set.
- **Risks & study notes:** Format stability matters for script consumers and regression tests.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/checkpoint-c2.xml`
- **Purpose & integration:** Checkpoint definition fixture with parent relationship (`c2` -> `c3`) for redefine/import tests.
- **Key symbols/config:** `<domaincheckpoint>`, `<parent>`, disk bitmap metadata, embedded domain config snapshot.
- **Risks & study notes:** Parent linkage and embedded domain XML must stay structurally valid for topology reconstruction tests.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/checkpoint-c3.xml`
- **Purpose & integration:** Root checkpoint fixture (`c3`) used as prerequisite parent for `c2`.
- **Key symbols/config:** Same schema as `c2` without `<parent>`, bitmap `c3`.
- **Risks & study notes:** Serves as topological base node; wrong naming/timestamps can mask reorder bugs.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/checkpoint-redefine.out`
- **Purpose & integration:** Verifies redefine ordering rules: child-before-parent fails; parent-before-child succeeds.
- **Key symbols/config:** Diagnostic for missing parent, then successful create messages and checkpoint-info summary.
- **Risks & study notes:** Encodes topological constraint enforcement for “moments” metadata import.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/checkpoint.in`
- **Purpose & integration:** Scenario test for checkpoint lifecycle: create/list/filter/dump/delete behaviors.
- **Key symbols/config:** `checkpoint-create-as`, `checkpoint-list` flags (`--tree`, `--roots`, `--leaves`, `--from`, `--descendants`, `--topological`), delete modes.
- **Risks & study notes:** Also asserts mutual exclusion with snapshots; multi-step statefulness means brittle if default current-checkpoint semantics change.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/checkpoint.out`
- **Purpose & integration:** Expected trace for checkpoint lifecycle scenario including errors, tree rendering, filtered lists, XML dumps.
- **Key symbols/config:** Duplicate-name failure, snapshot-blocked-by-checkpoint failure, topological vs lexical ordering outputs.
- **Risks & study notes:** Tree ASCII formatting and blank-line placement are part of assertions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-argv-next.out`
- **Purpose & integration:** Completion expectation after consuming an argv-valued option; next suggestion is domain candidate.
- **Key symbols/config:** Output `test`.
- **Risks & study notes:** Depends on completion state machine tracking “value expected now”.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-argv.out`
- **Purpose & integration:** Completion result when full arg name match exists.
- **Key symbols/config:** Suggests `--domain`.
- **Risks & study notes:** Verifies exact-option completion precedence over unrelated suggestions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-bool-next.out`
- **Purpose & integration:** After a boolean option is fully typed, completion should move to remaining options.
- **Key symbols/config:** Full echo option set minus already consumed one.
- **Risks & study notes:** Guards duplicate/offered-again behavior for flags.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-bool.out`
- **Purpose & integration:** Completion for exact boolean option prefix.
- **Key symbols/config:** `--xml`.
- **Risks & study notes:** Ensures exact-prefix disambiguation remains stable.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-string-next.out`
- **Purpose & integration:** Post-string-option-value completion list.
- **Key symbols/config:** Returns available options set.
- **Risks & study notes:** Confirms parser returns to option context after value capture.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-full-string.out`
- **Purpose & integration:** Exact completion for string-taking option.
- **Key symbols/config:** `--prefix`.
- **Risks & study notes:** Protects alias/partial matching for valued options.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-partial.out`
- **Purpose & integration:** Partial token completion across multiple candidate options.
- **Key symbols/config:** `--shell`, `--split`, `--string`.
- **Risks & study notes:** Validates consistent alphabetical/filter behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-positional-empty.out`
- **Purpose & integration:** Completion for command requiring positional/optional mix with empty positional token.
- **Key symbols/config:** `domstate` options `--domain`, `--reason`.
- **Risks & study notes:** Confirms options remain suggestible when positional value absent.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-positional-partial-next.out`
- **Purpose & integration:** Completion after positional partially satisfied and another flag context requested.
- **Key symbols/config:** `--reason`.
- **Risks & study notes:** Tests token-position aware suggestion pruning.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-arg-positional-partial.out`
- **Purpose & integration:** Domain name completion for partial positional input.
- **Key symbols/config:** Suggestion `fv0`.
- **Risks & study notes:** Depends on domain list fixture contents.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-args.out`
- **Purpose & integration:** Baseline option list for `echo` command completion.
- **Key symbols/config:** `--shell --xml --split --err --prefix --string`.
- **Risks & study notes:** Acts as reference for several derived completion tests.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-argv-multiple-next.out`
- **Purpose & integration:** Expected options after multiple `--domain` uses in `domstats`.
- **Key symbols/config:** Long domstats metrics/filter option list.
- **Risks & study notes:** Validates support for repeated argv options without losing global options.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-argv-multiple-positional-next.out`
- **Purpose & integration:** Same as above but in mixed positional scenario.
- **Key symbols/config:** Identical domstats option set.
- **Risks & study notes:** Ensures consistency between positional and explicit `--domain` flows.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-argv-multiple-positional.out`
- **Purpose & integration:** Positional domain completion output in multi-arg context.
- **Key symbols/config:** `fv0`.
- **Risks & study notes:** Confirms correct target namespace for suggestions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-argv-multiple.out`
- **Purpose & integration:** Domain completion for multiple `--domain` command variants.
- **Key symbols/config:** `fv0`.
- **Risks & study notes:** Detects regressions in repeated-argv bookkeeping.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-command-complete.out`
- **Purpose & integration:** Command-level completion when token fully identifies command.
- **Key symbols/config:** `echo`.
- **Risks & study notes:** Ensures no extra noise on exact command hit.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion-command.out`
- **Purpose & integration:** Command-name completion for partial token.
- **Key symbols/config:** `echo`.
- **Risks & study notes:** Baseline command trie/prefix matching check.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion.in`
- **Purpose & integration:** End-to-end completion script covering command, option, option-value, invalid option, repeated options, and positional behavior.
- **Key symbols/config:** `complete -- ...` invocations for `echo`, `domstats`, `domstate`.
- **Risks & study notes:** Rich scenario capturing many parser states; subtle tokenizer changes can cascade failures.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/completion.out`
- **Purpose & integration:** Golden output for full completion scenario, including intentional blanks and final nonzero exit.
- **Key symbols/config:** Option lists, domain candidates (`test`, `fv0`), domstats flag set, and `Exit code: 1`.
- **Risks & study notes:** Spacing/blank-lines matter; nonzero exit likely expected from one failing completion path.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-1.out`
- **Purpose & integration:** Parser test artifact for `--` delimiter semantics.
- **Key symbols/config:** Output `a`.
- **Risks & study notes:** Confirms argument termination behavior in one minimal case.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-2.out`
- **Purpose & integration:** Additional `--` handling variant.
- **Key symbols/config:** Output `a`.
- **Risks & study notes:** Likely validates equivalent tokenization path.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-3.out`
- **Purpose & integration:** Confirms literal retention of would-be option after delimiter/quoting context.
- **Key symbols/config:** `a --shell`.
- **Risks & study notes:** Guards against accidental option re-parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-4.out`
- **Purpose & integration:** Extreme delimiter literalization case.
- **Key symbols/config:** `-- --shell a`.
- **Risks & study notes:** Sensitive to shell-like token stripping differences.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-5.out`
- **Purpose & integration:** Another delimiter variant baseline.
- **Key symbols/config:** `a`.
- **Risks & study notes:** Helps isolate corner-case parser branch outcomes.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/dash-dash-argument-6.out`
- **Purpose & integration:** Ensures `--shell` can be preserved as data.
- **Key symbols/config:** `--shell a`.
- **Risks & study notes:** Useful regression check for option scanner stop conditions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/domain-id-overflow.out`
- **Purpose & integration:** Validates overflow-safe domain ID parsing.
- **Key symbols/config:** Failure on ID `4294967298`.
- **Risks & study notes:** Security/stability critical: prevents integer wraparound lookup.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/domain-id.in`
- **Purpose & integration:** Cross-identifier resolution tests among domain name, UUID, and numeric ID across multiple commands.
- **Key symbols/config:** `dominfo`, `domid`, `domuuid`, `domname`, `domstate`, `domcontrol`.
- **Risks & study notes:** Captures identity canonicalization contract in virsh CLI.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/domain-id.out`
- **Purpose & integration:** Expected resolutions and domain metadata outputs for identity mapping tests.
- **Key symbols/config:** IDs (`2`,`3`), UUIDs, state values, taint/deprecated messages, final `ok` from `domcontrol`.
- **Risks & study notes:** Output verbosity makes this brittle to informational text changes.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-alias-argv.out`
- **Purpose & integration:** Confirms alias expansion for argument-bearing echo invocation.
- **Key symbols/config:** `hello`.
- **Risks & study notes:** Minimal but important for alias-to-canonical option mapping.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-alias.in`
- **Purpose & integration:** Exercises option aliases (`--str`, `--hi`) and normal long form.
- **Key symbols/config:** `echo --string`, `echo --str`, `echo --hi`.
- **Risks & study notes:** Ensures alias table remains backward compatible.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-alias.out`
- **Purpose & integration:** Golden identical output across alias forms.
- **Key symbols/config:** Three `hello` lines.
- **Risks & study notes:** Detects alias drift immediately.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-escaping-1.out`
- **Purpose & integration:** Raw/plain echo escaping expectation (no XML/shell mode).
- **Key symbols/config:** Special characters preserved with plain spacing/newline behavior.
- **Risks & study notes:** Whitespace is semantically asserted.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-escaping-2.out`
- **Purpose & integration:** Shell-escaped output expectation.
- **Key symbols/config:** Quoted metacharacters and escaped quotes/newline representation.
- **Risks & study notes:** Critical for safe shell-copy output regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-escaping-3.out`
- **Purpose & integration:** XML-escaped output expectation.
- **Key symbols/config:** `&apos;`, `&quot;`, `&lt;`, `&gt;`, `&amp;`.
- **Risks & study notes:** Validates XML entity encoding correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-escaping.in`
- **Purpose & integration:** Input scenarios for plain/shell/xml escaping plus empty-string behaviors.
- **Key symbols/config:** `--shell`, `--xml`, quoted empty args (`""`, `''`, mixed).
- **Risks & study notes:** Tests tokenizer + formatter interactions, not just formatter.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-escaping.out`
- **Purpose & integration:** Golden outputs for escaping.in sequence, including empty output blocks.
- **Key symbols/config:** Distinct escaped forms and explicit `''` lines for empty string.
- **Risks & study notes:** Blank line count is part of behavioral contract.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-1.out`
- **Purpose & integration:** Quote-removal behavior baseline.
- **Key symbols/config:** `a b`.
- **Risks & study notes:** Verifies shell-like quote collapse.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-2.out`
- **Purpose & integration:** Quote-removal with preserved tab/spacing.
- **Key symbols/config:** `a \t b` style output.
- **Risks & study notes:** Whitespace normalization differences are regression-prone.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-3.out`
- **Purpose & integration:** Another equivalent quoting/tab variant.
- **Key symbols/config:** Same effective text as case 2.
- **Risks & study notes:** Helps ensure parser consistency across quote styles.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-4.out`
- **Purpose & integration:** Additional quote-removal permutation.
- **Key symbols/config:** Same `a \t b` form.
- **Risks & study notes:** Confirms stable handling of mixed escaping paths.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-5.out`
- **Purpose & integration:** Stress case with quotes/backslash/semicolon literalization.
- **Key symbols/config:** `' " \;echo	a`.
- **Risks & study notes:** Prevents command-injection style mis-tokenization.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-6.out`
- **Purpose & integration:** Variant where semicolon is no longer escaped in output.
- **Key symbols/config:** `' " ;echo a`.
- **Risks & study notes:** Distinguishes escaped vs literal semicolon parsing.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-7.out`
- **Purpose & integration:** Backslash and newline literal behavior test.
- **Key symbols/config:** `' " \` followed by `a` next line.
- **Risks & study notes:** Line continuation semantics are fragile.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-quote-removal-8.out`
- **Purpose & integration:** Double-backslash terminal case.
- **Key symbols/config:** `' " \\`.
- **Risks & study notes:** Guards escape-collapsing boundary conditions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-split.in`
- **Purpose & integration:** Tests `echo --split` comma-splitting with escaped delimiters (`,,`) and edge commas.
- **Key symbols/config:** Increasing leading/trailing comma patterns.
- **Risks & study notes:** Stateful splitter logic can easily regress on consecutive delimiters.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/echo-split.out`
- **Purpose & integration:** Expected line-wise split results for split input permutations.
- **Key symbols/config:** Demonstrates escaped commas surviving while true separators split lines.
- **Risks & study notes:** Leading/trailing comma treatment is explicitly encoded.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/help-option.in`
- **Purpose & integration:** Validates help retrieval through multiple syntaxes.
- **Key symbols/config:** `help echo`, `echo --help`, `--help=data`, `--help data`.
- **Risks & study notes:** Ensures parser treats help as orthogonal meta-option.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/help-option.out`
- **Purpose & integration:** Golden help text repeated for all invocation forms.
- **Key symbols/config:** `NAME/SYNOPSIS/DESCRIPTION/OPTIONS` block for `echo`.
- **Risks & study notes:** Text formatting is version-sensitive; changes require deliberate fixture update.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/info-custom.in`
- **Purpose & integration:** Runs `list` and `nodeinfo` against custom test-driver environment.
- **Key symbols/config:** Command pair only; behavior driven by test URI/config.
- **Risks & study notes:** Serves as baseline for custom host/domain fixture selection.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/info-custom.out`
- **Purpose & integration:** Expected domain table and host CPU/memory info for custom fixture.
- **Key symbols/config:** Domains `fv0/fc4/fc5`, host model `i986`, 50 CPUs, 8,192,000 KiB.
- **Risks & study notes:** Detects accidental drift in test driver custom capabilities.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/info-default.in`
- **Purpose & integration:** Same commands as custom case, but default fixture.
- **Key symbols/config:** `list`, `nodeinfo`.
- **Risks & study notes:** Paired with `info-custom` to assert environment-dependent outputs.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/info-default.out`
- **Purpose & integration:** Expected default test-driver topology.
- **Key symbols/config:** Single domain `test`, host model `i686`, 16 CPUs, 3,145,728 KiB.
- **Risks & study notes:** Useful quick sanity signal that default test URI loaded.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/iothreads.in`
- **Purpose & integration:** Lifecycle and tuning tests for IOThreads (list/add/delete/pin/set poll params + domstats reflection).
- **Key symbols/config:** `iothreadinfo/add/del/pin/set`, `domstats`, options `--poll-max-ns`, `--poll-shrink`, `--poll-grow`.
- **Risks & study notes:** Mixes two domains with different defaults, validating both config mutation and stats exposure.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/iothreads.out`
- **Purpose & integration:** Expected IOThread table/state transitions and domstats fields.
- **Key symbols/config:** IDs 2/4/6 on `fc4`, poll defaults vs updated values, `fc5` affinity change `0-3` to `0`.
- **Risks & study notes:** Output column alignment and exact stat keys are asserted.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/lifecycle.in`
- **Purpose & integration:** Domain lifecycle scenario emphasizing start failure, undefine while running, shutdown, and post-removal lookup errors.
- **Key symbols/config:** `list --all`, `start`, `dominfo`, `undefine`, `shutdown` by name and id.
- **Risks & study notes:** Exercises distinction between active runtime object and persistent definition.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/lifecycle.out`
- **Purpose & integration:** Golden lifecycle trace with expected errors and persistence flag transitions.
- **Key symbols/config:** `Persistent: yes -> no`, then lookup failure after shutdown of undefined domain.
- **Risks & study notes:** Multi-step stateful assertions; nonzero exit is expected final condition.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-1.out`
- **Purpose & integration:** Parser/script engine test for multi-command separation.
- **Key symbols/config:** Two-line output `a`, `b`.
- **Risks & study notes:** Baseline semicolon/newline split behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-10.out`
- **Purpose & integration:** Comment parsing variant in multi-command handling.
- **Key symbols/config:** `a # b`.
- **Risks & study notes:** Confirms `#` treated as literal in this context.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-11.out`
- **Purpose & integration:** Another multi-command/comment/escape edge case result.
- **Key symbols/config:** `a`.
- **Risks & study notes:** Useful to catch accidental execution of suppressed trailing tokens.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-12.out`
- **Purpose & integration:** Companion edge-case output.
- **Key symbols/config:** `a`.
- **Risks & study notes:** Likely differs only in quoting context from case 11.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-2.out`
- **Purpose & integration:** Multi-command separation baseline variant.
- **Key symbols/config:** `a`, `b`.
- **Risks & study notes:** Detects parser branch regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-3.out`
- **Purpose & integration:** Another equivalent multi-command scenario.
- **Key symbols/config:** `a`, `b`.
- **Risks & study notes:** Adds coverage across alternative separators/escaping.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-4.out`
- **Purpose & integration:** Whitespace-preservation case.
- **Key symbols/config:** `a` then ` b`.
- **Risks & study notes:** Leading-space retention is deliberate and fragile.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-5.out`
- **Purpose & integration:** Backslash literal + command split case.
- **Key symbols/config:** `a`, `\`, ` b`.
- **Risks & study notes:** Ensures backslash not always treated as continuation.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-6.out`
- **Purpose & integration:** Early termination/suppression behavior check.
- **Key symbols/config:** `a`.
- **Risks & study notes:** Guards unintended execution after syntax constructs.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-7.out`
- **Purpose & integration:** Non-adjacent command execution case.
- **Key symbols/config:** `a`, `c`.
- **Risks & study notes:** Middle token likely comment/ignored branch.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-8.out`
- **Purpose & integration:** Variant yielding same `a`,`c`.
- **Key symbols/config:** `a`, `c`.
- **Risks & study notes:** Confirms consistent semantics across alternate quoting.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/multiple-commands-9.out`
- **Purpose & integration:** Literal hash preservation scenario.
- **Key symbols/config:** `a # b`.
- **Risks & study notes:** Distinguishes literal `#` from comment introducer contexts.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/numeric-parsing-event.in`
- **Purpose & integration:** Validates numeric parsing for `event --timeout` (ms conversion constraints).
- **Key symbols/config:** malformed/non-numeric, overflow-ish `2147484`, invalid/valid suffixes, negative/zero/one.
- **Risks & study notes:** Explicitly documents timeout disallowing suffixes and requiring positive range.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/numeric-parsing-event.out`
- **Purpose & integration:** Expected diagnostics for timeout parsing cases and final timeout behavior.
- **Key symbols/config:** Uniform malformed/out-of-range errors, successful parse for `1` leading to timed-out event loop.
- **Risks & study notes:** Separates parse-validity from semantic-validity (e.g., `1` parses but no events received).

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/numeric-parsing.in`
- **Purpose & integration:** Broader numeric parsing tests for regular numeric option (`cpu-stats --start`) and scaled numeric option (`setmaxmem`).
- **Key symbols/config:** Non-numeric, suffix handling, INT_MAX boundary, negative/zero, scaled suffix acceptance (`42MB`).
- **Risks & study notes:** Contrasts parser behavior by option type (plain int vs scaled ULL).

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/numeric-parsing.out`
- **Purpose & integration:** Golden diagnostics/responses for numeric parsing matrix.
- **Key symbols/config:** “Numeric value … malformed” vs “Scaled numeric … malformed”, plus downstream command-specific errors.
- **Risks & study notes:** Includes multi-error output for invalid suffix in scaled mode (`unknown suffix 'WB'`), so exact error stacking matters.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/pool-define-as.out`
- **Purpose & integration:** Expected XML produced by `pool-define-as` style parsing/printing.
- **Key symbols/config:** `<pool type='dir'>` with source host/dir/device/name and target path.
- **Risks & study notes:** Acts as schema-serialization baseline for storage pool builder CLI.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/read-big-pipe.out`
- **Purpose & integration:** Regression artifact for reading command/script input via large pipe payload.
- **Key symbols/config:** Domain define success followed by `list` showing `test` and new `t2`.
- **Risks & study notes:** Suggests prior bug around truncated pipe reads; output asserts robustness.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/schedinfo-invalid-argument.out`
- **Purpose & integration:** Validates scheduler option validation failure path.
- **Key symbols/config:** Scheduler reported as `fair`, then invalid option error for `j`.
- **Risks & study notes:** Confirms parser catches unknown scheduler sub-options cleanly.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/script-friendly-options.in`
- **Purpose & integration:** Contract test for script-stable outputs across list/dom* commands.
- **Key symbols/config:** `list --uuid/--name`, combined flags, `domstate --reason`, `domstats`.
- **Risks & study notes:** Intended as non-human formatting compatibility suite; output stability is high priority.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/script-friendly-options.out`
- **Purpose & integration:** Golden script-friendly machine-readable style outputs.
- **Key symbols/config:** UUID-only lines, name-only lines, two-column UUID+name, concise state/reason and stats key-value pairs.
- **Risks & study notes:** Any whitespace/column change can break external scripts and this regression guard.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot-create-args.in`
- **Purpose & integration:** Argument-assignment/permutation tests for `snapshot-create-as --print-xml`, including diskspec/memspec escaping.
- **Key symbols/config:** Positional vs named `--name/--description/--domain`, repeated `--diskspec`, escaped comma encoding `,,`.
- **Risks & study notes:** Demonstrates ambiguous positional mapping when fields omitted; great reference for parser precedence.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot-create-args.out`
- **Purpose & integration:** Expected snapshot XML for each argument permutation.
- **Key symbols/config:** Mostly identical `<domainsnapshot>` results, one shifted positional case (`description` becomes `vda`), XML escaping (`1&lt;2`, `a&amp;b,c`), `<memory file='d,e'/>`.
- **Risks & study notes:** Encodes subtle positional fallback rules and diskspec parsing contract.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot-redefine.out`
- **Purpose & integration:** Snapshot counterpart of checkpoint redefine ordering test.
- **Key symbols/config:** Child-before-parent failure (`s2` parent `s3` missing), then successful topological redefine with summary.
- **Risks & study notes:** Validates moment graph import semantics for snapshots.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot-s2.xml`
- **Purpose & integration:** Snapshot fixture with parent relation (`s2` child of `s3`) and embedded domain state.
- **Key symbols/config:** `<state>running</state>`, `<memory snapshot='internal'/>`, disk internal snapshot metadata.
- **Risks & study notes:** Parent chain correctness is essential for redefine and list-topology tests.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot-s3.xml`
- **Purpose & integration:** Root snapshot fixture for redefine tests.
- **Key symbols/config:** Same shape as `s2` but no parent.
- **Risks & study notes:** Must be loaded first in topological import.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot.in`
- **Purpose & integration:** Full snapshot lifecycle scenario: branching via revert, list filters, current-pointer behavior, delete modes, dumpxml/topological ordering.
- **Key symbols/config:** `snapshot-create-as/revert/list/current/delete/dumpxml`, flags mirroring checkpoint tests plus snapshot-specific flows.
- **Risks & study notes:** Complex state graph test; catches regressions in DAG traversal and “current snapshot” semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/snapshot.out`
- **Purpose & integration:** Golden output for snapshot lifecycle scenario including tree rendering and mutual exclusion with checkpoints.
- **Key symbols/config:** Duplicate-name failure, fanout tree, current reset/loss, roots/leaves filtering, delete side effects, lexical vs topological order.
- **Risks & study notes:** Output spacing/tree glyphs and exact sequence are brittle but high-value regression signals.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-LIBVIRT_DEFAULT_URI.out`
- **Purpose & integration:** Verifies effective connection URI when `LIBVIRT_DEFAULT_URI` precedence path is tested.
- **Key symbols/config:** `test:///default?good_uri` repeated.
- **Risks & study notes:** Part of environment precedence matrix; assumes stable URI normalization.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-VIRSH_DEFAULT_CONNECT_URI.out`
- **Purpose & integration:** Verifies precedence branch for `VIRSH_DEFAULT_CONNECT_URI`.
- **Key symbols/config:** Same effective URI output.
- **Risks & study notes:** Confirms env var handling parity in tested scenarios.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-param.out`
- **Purpose & integration:** Verifies command-line parameter precedence branch.
- **Key symbols/config:** Same `good_uri` resolution.
- **Risks & study notes:** Ensures explicit param is honored over lower-precedence defaults.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-xdg-config.out`
- **Purpose & integration:** Verifies XDG config-based default URI resolution path.
- **Key symbols/config:** Same expected URI.
- **Risks & study notes:** Together with other files, encodes precedence equivalence under controlled setup.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/vcpupin.in`
- **Purpose & integration:** Negative tests for `vcpupin` syntax, numeric parsing, missing args, and out-of-range lookup across `--live/--config/--current`.
- **Key symbols/config:** invalid vCPU tokens (`a`, `-100`, `100`), missing positional in pin mode.
- **Risks & study notes:** Distinguishes parse-time numeric errors from semantic range errors.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/vcpupin.out`
- **Purpose & integration:** Expected error diagnostics for each invalid `vcpupin` scenario.
- **Key symbols/config:** malformed/out-of-range numeric messages, mode-specific range wording (`live` vs `persistent` cpu count).
- **Risks & study notes:** Error-message specificity is intentional and useful for debugging parser vs runtime validation paths.

