# Research: sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-serial-autoassign-address.x86_64-latest.args

Source group: `group-029801-2f59c81c70db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-spicevmc.xml`
Purpose: Input fixture for a SPICE virtio channel domain config.  
Key symbols/config: `channel type='spicevmc'`, target `com.redhat.spice.0`, explicit virtio-serial controller/address, SPICE graphics with secure main channel.  
Dependencies/integration: Depends on virtio-serial controller and SPICE graphics stack.  
Risks/study notes: Good reference for required coupling between `spicevmc` channel naming and SPICE device presence.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-guestfwd.x86_64-latest.args`
Purpose: Expected QEMU CLI for guestfwd channels over user networking.  
Key symbols/config: `-netdev user,guestfwd=...-chardev:...`, one listen (`fd` server) and one connect (`path`) socket chardev.  
Dependencies/integration: Bridges libvirt `<channel target type='guestfwd'>` into QEMU user-net forwarding.  
Risks/study notes: Guestfwd semantics are network-layer, not virtio-serial; easy to confuse with normal virtio channels.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-guestfwd.x86_64-latest.xml`
Purpose: Canonical expanded XML output for guestfwd channels.  
Key symbols/config: Two `<channel type='unix'>` with `<target type='guestfwd' address='10.0.2.1' port='460x'>`, explicit connect/bind modes.  
Dependencies/integration: Used by XML normalization tests before CLI generation.  
Risks/study notes: Ensure `guestfwd` target mapping remains tied to user-mode networking backend.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-guestfwd.xml`
Purpose: Source XML input for guestfwd channel test.  
Key symbols/config: Minimal controller definitions; two guestfwd channels with bind/connect socket paths.  
Dependencies/integration: Feeds formatter/normalizer producing `latest.xml` and `.args`.  
Risks/study notes: Useful for checking default address insertion and device auto-add behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-source-path.x86_64-latest.args`
Purpose: CLI expectation for many virtio unix channels with path-generation behavior.  
Key symbols/config: Ten `virtserialport` devices (`org.qemu.guest_agent.N`), all backed by fd-based socket chardevs.  
Dependencies/integration: Tests path canonicalization in XML while CLI stays fd-driven in test harness.  
Risks/study notes: Confirms path normalization does not break port numbering or controller placement.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-source-path.x86_64-latest.xml`
Purpose: Normalized XML for mixed/default/custom unix channel source paths.  
Key symbols/config: Some channels omit `<source>` (auto path), others have bind paths across `/var/lib`, `/tmp`, absolute root.  
Dependencies/integration: Validates generated channel path policy and retention of explicit custom paths.  
Risks/study notes: Path rewriting rules are subtle; regression risk in migration/rename flows.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-unix-source-path.xml`
Purpose: Raw input with legacy/varied unix channel path styles.  
Key symbols/config: Paths include old `domain-` prefixes and multiple directory schemes; target `state='connected'` on some entries.  
Dependencies/integration: Drives compatibility rewrite tests to `latest.xml`.  
Risks/study notes: Excellent fixture for backward-compat path migration logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-auto.x86_64-latest.args`
Purpose: Expected CLI for automatic virtio-serial channel addressing across multiple controllers.  
Key symbols/config: Three `virtio-serial-pci` controllers, explicit `nr` assignments for six `virtserialport`s.  
Dependencies/integration: Tests allocator that resolves missing/partial `<address>` fields.  
Risks/study notes: Port collision logic and multi-controller packing are key failure points.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-auto.x86_64-latest.xml`
Purpose: Canonical XML after auto-address resolution.  
Key symbols/config: Fully materialized `<address type='virtio-serial' controller=... port=...>` for each channel.  
Dependencies/integration: Reference for stable deterministic assignment order.  
Risks/study notes: Determinism matters for migration compatibility and diff stability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-auto.xml`
Purpose: Input fixture with partial/implicit channel addresses.  
Key symbols/config: Controller 2 referenced by a channel without predeclared controller in input.  
Dependencies/integration: Ensures formatter auto-adds missing virtio-serial controller(s).  
Risks/study notes: Good case for testing implicit resource creation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoadd.x86_64-latest.args`
Purpose: CLI expectation when channels exceed declared ports and require extra controller.  
Key symbols/config: `virtio-serial0 max_ports=4` plus auto-added `virtio-serial1`; six channel endpoints split 3/3.  
Dependencies/integration: Validates controller auto-add trigger based on port capacity.  
Risks/study notes: Off-by-one on port limits is a common bug vector.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoadd.x86_64-latest.xml`
Purpose: Canonical XML showing auto-added controller and reassigned channels.  
Key symbols/config: Controller indices `0` and `1`; channel ports explicitly distributed.  
Dependencies/integration: Used to verify topology expansion correctness.  
Risks/study notes: Ensures auto-added controller gets deterministic PCI slot/address.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoadd.xml`
Purpose: Source XML where all six channels start without explicit addresses.  
Key symbols/config: Single declared virtio-serial controller with `ports='4'`.  
Dependencies/integration: Exercises automatic address allocation and controller growth.  
Risks/study notes: Good stress case for minimal-input UX vs deterministic output.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoassign.x86_64-latest.args`
Purpose: CLI expectation for sanitizing invalid/incomplete address hints.  
Key symbols/config: Input hints normalize into valid `nr` assignments across two controllers.  
Dependencies/integration: Verifies allocator ignores impossible fields (e.g., bad bus) and reassigns safely.  
Risks/study notes: Prevents invalid XML hints from causing malformed QEMU args.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoassign.x86_64-latest.xml`
Purpose: Normalized XML after autoassign conflict resolution.  
Key symbols/config: Final channel ports `1..3` on each controller with corrected bus/controller refs.  
Dependencies/integration: Reference for normalization of inconsistent address snippets.  
Risks/study notes: Tests trust boundary between user-provided addresses and validator.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-autoassign.xml`
Purpose: Input fixture containing incomplete/invalid address fragments.  
Key symbols/config: Example anomalies: `bus='2'` on virtio-serial address, partial `port='1'`.  
Dependencies/integration: Triggers address repair and reassignment path.  
Risks/study notes: Documents how libvirt degrades invalid hints to safe defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-default.x86_64-latest.args`
Purpose: CLI for default virtio channel plus SPICE vdagent channel.  
Key symbols/config: One unnamed `virtserialport` and one `spicevmc` (`name=vdagent`), SPICE graphics/audio enabled.  
Dependencies/integration: Couples channel translation with graphics backend setup.  
Risks/study notes: `spicevmc` requires strict target semantics (`com.redhat.spice.0`).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-default.x86_64-latest.xml`
Purpose: Expanded XML with explicit serial controllers and channel addresses.  
Key symbols/config: `<channel type='pty'><target type='virtio'/>` and `<channel type='spicevmc'>`.  
Dependencies/integration: Verifies default naming/address generation for unnamed virtio channels.  
Risks/study notes: Missing SPICE graphics should break spicevmc use; this fixture includes it.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-default.xml`
Purpose: Minimal input for default virtio + spicevmc channels.  
Key symbols/config: Only one explicit virtio-serial controller index `1`; SPICE graphics present without details.  
Dependencies/integration: Tests auto insertion of additional controller/indexing during normalization.  
Risks/study notes: Useful to verify legacy compact XML remains valid.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-state.x86_64-latest.args`
Purpose: CLI expectation for channel state metadata handling.  
Key symbols/config: Three `virtserialport` devices created regardless of connected/disconnected state metadata.  
Dependencies/integration: Confirms runtime `state` does not alter static device creation in args.  
Risks/study notes: Prevents accidental omission of disconnected channels from domain definition.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-state.x86_64-latest.xml`
Purpose: Canonical XML with explicit channel addresses and names.  
Key symbols/config: Ports `3/4/5` on controller `1`; no `state` attributes retained in normalized output.  
Dependencies/integration: Tests normalization behavior for transient channel status flags.  
Risks/study notes: Distinguishes config intent from runtime connection state.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-state.xml`
Purpose: Input fixture including `target state='connected|disconnected'`.  
Key symbols/config: Same channel set as latest output but with state annotations.  
Dependencies/integration: Exercises parser tolerance for state fields.  
Risks/study notes: Confirms state is advisory and not a device-creation switch.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-unix.x86_64-latest.args`
Purpose: CLI for unix-backed virtio channels with mixed target naming.  
Key symbols/config: Four socket chardevs via FD, one named guest agent, one unnamed target, two custom names.  
Dependencies/integration: Tests unix channel translation to virtserial ports with stable numbering.  
Risks/study notes: Unnamed target handling must still produce valid port and chardev mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-unix.x86_64-latest.xml`
Purpose: Normalized XML for unix virtio channels.  
Key symbols/config: Added virtio-serial controller `0`; four channels with explicit addresses ports `1..4`.  
Dependencies/integration: Ensures old source path/name data is normalized while preserving semantic names.  
Risks/study notes: Includes `memballoon model='none'`, so unrelated defaults are also validated.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio-unix.xml`
Purpose: Source XML for unix virtio channel expansion.  
Key symbols/config: One channel references stale path `domain-oldname/fdsa`; several omit source/address.  
Dependencies/integration: Feeds path regeneration and address autoassignment checks.  
Risks/study notes: Rename-safe path regeneration is central here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio.x86_64-latest.args`
Purpose: Baseline CLI for a single virtio channel over PTY.  
Key symbols/config: `virtio-serial1` + one `virtserialport nr=3 name=org.linux-kvm.port.foo`.  
Dependencies/integration: Simple sanity fixture for channel→device conversion.  
Risks/study notes: Useful control case for more complex autoassign tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio.x86_64-latest.xml`
Purpose: Canonical XML for one explicit virtio channel.  
Key symbols/config: Explicit address controller `1`, bus `0`, port `3`.  
Dependencies/integration: Verifies no unexpected autoconfiguration in straightforward case.  
Risks/study notes: Good baseline diff target.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/channel-virtio.xml`
Purpose: Source XML for single virtio channel baseline.  
Key symbols/config: Channel fully specified, minimal extra devices.  
Dependencies/integration: Input for canonicalization and args generation.  
Risks/study notes: Minimal fixture; regressions here indicate broad parser breakage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends-json.x86_64-9.1.0.args`
Purpose: QEMU 9.1 JSON `-chardev` syntax coverage for many backend types.  
Key symbols/config: Tests null/vc/pty/stdio/file/pipe/serial/unix/tcp/udp/spicevmc/qemu-vdagent/dbus/spiceport; uses `reconnect` seconds style.  
Dependencies/integration: Validates libvirt backend mapping to machine-versioned CLI dialect.  
Risks/study notes: High combinatorial risk; version-specific reconnect key is critical.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends-json.x86_64-9.1.0.xml`
Purpose: Canonical XML counterpart for JSON backend CLI matrix (pc-i440fx-9.1).  
Key symbols/config: Includes reconnect subelements, TLS-enabled tcp sources, qemu-vdagent options, spice-dependent channels.  
Dependencies/integration: Golden config for backend parser and formatter parity.  
Risks/study notes: Cross-feature coupling (SPICE graphics + spicevmc/spiceport) is deliberate.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends-json.x86_64-latest.args`
Purpose: Latest-machine JSON backend matrix CLI.  
Key symbols/config: Same matrix but reconnect expressed as `reconnect-ms` in JSON data.  
Dependencies/integration: Validates migration from timeout-seconds representation to ms for newer QEMU APIs.  
Risks/study notes: Easy to regress by mixing `reconnect` and `reconnect-ms`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends-json.x86_64-latest.xml`
Purpose: Canonical XML for latest JSON-backend test.  
Key symbols/config: XML remains stable with `<reconnect timeout='2'/>` while args backend field changes by QEMU version.  
Dependencies/integration: Confirms XML abstraction hides CLI dialect differences.  
Risks/study notes: Strong fixture for version-gated serializer logic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends-json.xml`
Purpose: Source XML for all JSON backend types and constraints.  
Key symbols/config: Comments encode requirements (e.g., `spicevmc` target must be `com.redhat.spice.0`, SPICE graphics required).  
Dependencies/integration: Master input for both 9.1 and latest expected outputs.  
Risks/study notes: Keep comments in mind; they document non-obvious formatter invariants.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends.x86_64-9.1.0.args`
Purpose: Non-JSON legacy `-chardev` syntax matrix for QEMU 9.1.  
Key symbols/config: Uses key-value `-chardev` forms and `reconnect=` seconds; includes TLS, dbus, vdagent, spiceport.  
Dependencies/integration: Cross-checks legacy serializer path against same XML semantics.  
Risks/study notes: Must stay behaviorally equivalent to JSON backend variant.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends.x86_64-9.1.0.xml`
Purpose: Canonical XML for legacy chardev backend matrix (9.1 machine).  
Key symbols/config: Same channel diversity plus parallel device and SPICE stack.  
Dependencies/integration: Shared golden output with JSON suite.  
Risks/study notes: Any XML drift between JSON and legacy suites likely indicates serializer inconsistency.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends.x86_64-latest.args`
Purpose: Latest legacy `-chardev` matrix CLI.  
Key symbols/config: Uses `reconnect-ms=` in socket backends on newer QEMU.  
Dependencies/integration: Version-gated expected args for non-JSON serializer.  
Risks/study notes: Reconnect unit mismatch is primary regression risk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends.x86_64-latest.xml`
Purpose: Canonical XML for latest non-JSON matrix.  
Key symbols/config: Same normalized XML as other backend suites.  
Dependencies/integration: Confirms CLI dialect changes do not alter XML model.  
Risks/study notes: Stable XML + divergent args is intentional.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-backends.xml`
Purpose: Source XML for broad chardev backend coverage (legacy serializer path).  
Key symbols/config: Full backend set, reconnect rules, spice prerequisites, parallel special-case.  
Dependencies/integration: Input baseline for both versioned expected outputs.  
Risks/study notes: Best single fixture for studying libvirt chardev capability mapping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-label.x86_64-latest.args`
Purpose: CLI expectation for char devices carrying explicit security label behavior.  
Key symbols/config: Serial file/unix channels, plus RNG EGD pipe; file path materialized via fdset.  
Dependencies/integration: Tests that source seclabel metadata does not break device emission.  
Risks/study notes: Security relabel flags are XML-side policy, not direct CLI flags here.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-label.x86_64-latest.xml`
Purpose: Canonical XML preserving `<seclabel model='dac' relabel='no'/>` on serial/console sources.  
Key symbols/config: Serial and console share same file source; unix serial connect path retained.  
Dependencies/integration: Validates label propagation through normalization.  
Risks/study notes: Shared source nodes can cause duplicated/omitted labels if buggy.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-label.xml`
Purpose: Source XML for chardev seclabel handling.  
Key symbols/config: Explicit `seclabel` under serial/console source elements.  
Dependencies/integration: Input for label-preservation test path.  
Risks/study notes: Important for SELinux/DAC policy correctness in real deployments.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect-generated-path.x86_64-latest.err`
Purpose: Negative test expected error string for invalid reconnect usage.  
Key symbols/config: Error: reconnect allowed only in `connect` mode.  
Dependencies/integration: Validation layer assertion fixture.  
Risks/study notes: Guards against silently accepting nonsensical reconnect settings.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect-generated-path.xml`
Purpose: Input causing reconnect/path-mode validation failure.  
Key symbols/config: Unix channel in connect mode but generated-path pattern triggers mode/path constraints in validator.  
Dependencies/integration: Paired with `.err` to assert strict error reporting.  
Risks/study notes: Indicates special handling around generated libvirt channel paths.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect-invalid-timeout.x86_64-latest.err`
Purpose: Negative test for invalid reconnect timeout value.  
Key symbols/config: Error forbids timeout `0`.  
Dependencies/integration: Parser/validator boundary test.  
Risks/study notes: Prevents ambiguous “enabled with zero timeout” semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect-invalid-timeout.xml`
Purpose: Input fixture with reconnect timeout `0`.  
Key symbols/config: TCP channel with `<reconnect enabled='yes' timeout='0'/>`.  
Dependencies/integration: Must fail before args generation.  
Risks/study notes: Clarifies allowed reconnect domain (`timeout > 0` when enabled).

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect.x86_64-9.1.0.args`
Purpose: Reconnect behavior matrix across smartcard/channel/redirdev/rng for QEMU 9.1.  
Key symbols/config: Uses `reconnect=` seconds; includes explicit `reconnect=0` for disabled case.  
Dependencies/integration: Tests reconnect propagation across multiple device classes, not just channels.  
Risks/study notes: Multi-device consistency is key; one class often drifts.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect.x86_64-9.1.0.xml`
Purpose: Canonical XML showing reconnect policy semantics.  
Key symbols/config: Enabled reconnect with timeout values; disabled reconnect represented as `<reconnect enabled='no'/>`.  
Dependencies/integration: Golden model for reconnect abstraction.  
Risks/study notes: Distinguishes absent reconnect from explicit disable.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect.x86_64-latest.args`
Purpose: Latest reconnect matrix CLI using millisecond fields.  
Key symbols/config: `reconnect-ms=...` across smartcard/channel/redir/rng; `0` for disabled unix channel.  
Dependencies/integration: Versioned serializer behavior check.  
Risks/study notes: Unit conversion (sec↔ms) must be exact.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect.x86_64-latest.xml`
Purpose: Canonical latest XML for reconnect matrix.  
Key symbols/config: Same semantic reconnect XML as 9.1 case.  
Dependencies/integration: Ensures version-specific args still map back to identical XML model.  
Risks/study notes: Good fixture for round-trip stability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/chardev-reconnect.xml`
Purpose: Source XML for reconnect semantics across diverse devices.  
Key symbols/config: Reconnect under `redirdev`, `smartcard`, `channel`, `rng` backend.  
Dependencies/integration: Drives both versioned expected args suites.  
Risks/study notes: Broad coverage catches class-specific reconnect regressions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-absolute.x86_64-latest.args`
Purpose: CLI mapping for absolute epoch-based clock start.  
Key symbols/config: `-rtc base=9999-12-31T23:59:59` from absolute start timestamp.  
Dependencies/integration: Tests clock offset conversion logic.  
Risks/study notes: Extreme timestamp checks overflow/format edge cases.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-absolute.x86_64-latest.xml`
Purpose: Canonical XML for absolute clock offset.  
Key symbols/config: `<clock offset='absolute' start='253402300799'/>`.  
Dependencies/integration: Reference for timestamp ↔ ISO datetime conversion.  
Risks/study notes: Confirms epoch interpretation (seconds) is consistent.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-absolute.xml`
Purpose: Source XML for absolute clock test.  
Key symbols/config: Same absolute start value.  
Dependencies/integration: Baseline for args formatting test.  
Risks/study notes: Minimal, but high value for date conversion correctness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-catchup.x86_64-latest.args`
Purpose: CLI mapping of timer catchup policies.  
Key symbols/config: `-rtc base=utc,driftfix=slew`; PIT delay via global; HPET settings inferred.  
Dependencies/integration: Tests timer policy projection into limited QEMU switches.  
Risks/study notes: Not all per-timer XML knobs map 1:1 to CLI.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-catchup.x86_64-latest.xml`
Purpose: Canonical XML with detailed catchup subfields.  
Key symbols/config: `rtc/pit/hpet` all `tickpolicy='catchup'` with `slew/threshold/limit`.  
Dependencies/integration: Exercises parser support for nested timer tuning.  
Risks/study notes: Verify which knobs are informational vs actively emitted.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-catchup.xml`
Purpose: Source XML for catchup timer policies.  
Key symbols/config: Same timer structure as normalized output.  
Dependencies/integration: Input for serialization behavior checks.  
Risks/study notes: Good fixture for clock/timer schema coverage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-france.x86_64-latest.args`
Purpose: CLI for timezone-based guest RTC.  
Key symbols/config: Environment `TZ=Europe/Paris` + `-rtc base=localtime`.  
Dependencies/integration: Tests timezone offset mode requiring host TZ env injection.  
Risks/study notes: Host environment dependency can make tests brittle outside harness.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-france.x86_64-latest.xml`
Purpose: Canonical XML for timezone clock offset.  
Key symbols/config: `<clock offset='timezone' timezone='Europe/Paris'/>`.  
Dependencies/integration: Validates conversion from named timezone to runtime behavior.  
Risks/study notes: DST behavior is external; fixture only validates mapping mechanics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-france.xml`
Purpose: Source XML for timezone test.  
Key symbols/config: Minimal timezone offset declaration.  
Dependencies/integration: Baseline for TZ env + localtime CLI emission.  
Risks/study notes: Good example of non-UTC clock configuration.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-hpet-off.x86_64-7.2.0.args`
Purpose: QEMU 7.2-specific clock/timer CLI expectation.  
Key symbols/config: `-no-hpet`, `-global kvm-pit.lost_tick_policy=delay`, old blockdev layering format.  
Dependencies/integration: Versioned behavior for legacy machine type.  
Risks/study notes: Important for compatibility with older machine/QEMU feature flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-hpet-off.x86_64-7.2.0.xml`
Purpose: Canonical XML with HPET disabled and catchup/delay policies.  
Key symbols/config: `<timer name='hpet' present='no'/>`.  
Dependencies/integration: Maps timer presence to machine-level QEMU switches.  
Risks/study notes: Machine-version differences can alter whether `hpet=off` appears in `-machine` vs separate flags.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-hpet-off.x86_64-latest.args`
Purpose: Latest QEMU expected CLI for HPET-off case.  
Key symbols/config: `-machine ... hpet=off,acpi=off` plus driftfix/delay options.  
Dependencies/integration: Newer emission packs HPET into machine properties.  
Risks/study notes: Regression risk when backporting between versioned serializers.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-hpet-off.x86_64-latest.xml`
Purpose: Canonical latest XML for HPET-off.  
Key symbols/config: Same timer semantics as 7.2 fixture.  
Dependencies/integration: Shared XML model across divergent CLI syntaxes.  
Risks/study notes: Confirms abstraction stability across QEMU versions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-hpet-off.xml`
Purpose: Source XML for HPET disabled timer test.  
Key symbols/config: `rtc catchup`, `pit delay`, `hpet present='no'`.  
Dependencies/integration: Input for version-dependent CLI generation checks.  
Risks/study notes: Core timer-policy regression sentinel.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime-basis-localtime.x86_64-latest.args`
Purpose: CLI mapping for variable clock adjustment based on localtime basis.  
Key symbols/config: `-rtc base=2009-02-14T00:01:30` derived from adjustment/basis.  
Dependencies/integration: Tests arithmetic conversion from `adjustment + basis`.  
Risks/study notes: Time math correctness is the main risk.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime-basis-localtime.x86_64-latest.xml`
Purpose: Canonical XML for variable/localtime basis clock.  
Key symbols/config: `<clock offset='variable' adjustment='3600' basis='localtime'/>`.  
Dependencies/integration: Validates support for non-UTC variable basis.  
Risks/study notes: Basis-specific conversions can differ from `basis='utc'`.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime-basis-localtime.xml`
Purpose: Source XML for variable localtime-basis clock test.  
Key symbols/config: Same adjustment/basis fields.  
Dependencies/integration: Input for deterministic datetime serialization.  
Risks/study notes: Useful for verifying timezone-independent reproducibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime.x86_64-latest.args`
Purpose: CLI expectation for plain localtime offset.  
Key symbols/config: `-rtc base=localtime`.  
Dependencies/integration: Basic clock mode mapping test.  
Risks/study notes: Simple but foundational for Windows-like guest defaults.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime.x86_64-latest.xml`
Purpose: Canonical XML for localtime offset.  
Key symbols/config: `<clock offset='localtime'/>`.  
Dependencies/integration: Baseline clock conversion fixture.  
Risks/study notes: Confirms no extra timer modifications are required.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-localtime.xml`
Purpose: Source XML for localtime test.  
Key symbols/config: localtime clock with minimal devices.  
Dependencies/integration: Input to latest XML and args outputs.  
Risks/study notes: Acts as canonical localtime reference.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-realtime.x86_64-latest.args`
Purpose: CLI mapping for RTC track realtime mode.  
Key symbols/config: `-rtc base=utc,clock=rt`.  
Dependencies/integration: Tests timer `track='realtime'` mapping.  
Risks/study notes: Distinct from localtime/utc base semantics.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-realtime.x86_64-latest.xml`
Purpose: Canonical XML with realtime-tracked RTC timer.  
Key symbols/config: `<timer name='rtc' track='realtime'/>`.  
Dependencies/integration: Confirms timer-level track option handling.  
Risks/study notes: Track mode may interact with migration/time sync expectations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-realtime.xml`
Purpose: Source XML for realtime clock tracking.  
Key symbols/config: Same timer track attribute.  
Dependencies/integration: Input baseline for args emission.  
Risks/study notes: Useful when debugging unexpected guest clock drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-armvtimer.aarch64-latest.args`
Purpose: AArch64-specific timer behavior CLI expectation.  
Key symbols/config: `-cpu host,kvm-no-adjvtime=on` under KVM; no explicit x86 timer flags.  
Dependencies/integration: Maps `armvtimer tickpolicy='discard'` into ARM CPU/KVM property.  
Risks/study notes: Architecture-specific timer mappings differ substantially from x86.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-armvtimer.aarch64-latest.xml`
Purpose: Canonical XML for ARM virtual timer policy.  
Key symbols/config: `<timer name='armvtimer' tickpolicy='discard'/>`, GICv3, host-passthrough CPU.  
Dependencies/integration: Tests ARM timer config parsing and serializer behavior.  
Risks/study notes: Strong cross-arch coverage fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-armvtimer.xml`
Purpose: Source XML for ARM vtimer test.  
Key symbols/config: Same timer and arch-specific platform config.  
Dependencies/integration: Input for aarch64 args generation.  
Risks/study notes: Good study case for non-PCI-heavy ARM domains.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-hyperv-rtc.x86_64-latest.args`
Purpose: CLI for Hyper-V clock timer enablement.  
Key symbols/config: CPU feature `hv-time=on`; RTC base remains UTC.  
Dependencies/integration: Tests mapping from `hypervclock` timer presence to CPU flag.  
Risks/study notes: Feature is KVM/Hyper-V specific; portability differs.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-hyperv-rtc.x86_64-latest.xml`
Purpose: Canonical XML enabling Hyper-V clock timer.  
Key symbols/config: `<timer name='hypervclock' present='yes'/>`, kvm domain, `qemu64` model.  
Dependencies/integration: Ensures timer config influences CPU feature string.  
Risks/study notes: Mis-sync between timer and CPU flags can break guest timekeeping.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-timer-hyperv-rtc.xml`
Purpose: Source XML for Hyper-V clock timer test.  
Key symbols/config: Minimal timer presence declaration.  
Dependencies/integration: Input for normalization adding CPU/model details.  
Risks/study notes: Good for validating legacy XML still triggers hv-time.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-utc.x86_64-latest.args`
Purpose: Baseline UTC clock CLI mapping.  
Key symbols/config: `-rtc base=utc`.  
Dependencies/integration: Control fixture for clock serialization.  
Risks/study notes: Baseline useful for comparing all other clock modes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-utc.x86_64-latest.xml`
Purpose: Canonical XML for UTC offset.  
Key symbols/config: `<clock offset='utc'/>`.  
Dependencies/integration: Reference output for default-ish clock behavior.  
Risks/study notes: Keeps default clock handling explicit.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-utc.xml`
Purpose: Source XML for UTC clock baseline.  
Key symbols/config: same offset and minimal devices.  
Dependencies/integration: Input for canonicalization and CLI test.  
Risks/study notes: Sentinel for accidental default changes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-variable.x86_64-latest.args`
Purpose: CLI for variable UTC-based adjustment.  
Key symbols/config: `-rtc base=2009-02-15T09:49:06` corresponding to adjustment value.  
Dependencies/integration: Tests variable adjustment conversion to absolute base time.  
Risks/study notes: Arithmetic drift bugs can silently alter expected start time.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-variable.x86_64-latest.xml`
Purpose: Canonical XML with variable clock (`basis='utc'`).  
Key symbols/config: adjustment `123456`.  
Dependencies/integration: Input model for datetime conversion path.  
Risks/study notes: Distinguish basis UTC vs localtime behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/clock-variable.xml`
Purpose: Source XML for variable clock test.  
Key symbols/config: Same adjustment semantics without expanded defaults.  
Dependencies/integration: Feeds latest XML/args references.  
Risks/study notes: Complements `clock-localtime-basis-localtime` case.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-auto.x86_64-latest.args`
Purpose: CLI for auto-generated serial/console compatibility pairing.  
Key symbols/config: single ISA serial chardev; console implied from serial.  
Dependencies/integration: Tests libvirt auto-add of matching `<console>` for legacy compatibility.  
Risks/study notes: Missing pairing can break guest login console expectations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-auto.x86_64-latest.xml`
Purpose: Canonical XML showing auto-added serial+console pair.  
Key symbols/config: `<serial type='pty'>` plus `<console type='pty' target type='serial' port='0'/>`.  
Dependencies/integration: Confirms implicit compatibility behavior.  
Risks/study notes: Important when input only declares console.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-auto.xml`
Purpose: Source XML with only console declaration.  
Key symbols/config: `<console type='pty'><target port='0'/></console>`.  
Dependencies/integration: Triggers serial auto-creation path.  
Risks/study notes: Legacy user XML support fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-chardev.x86_64-latest.args`
Purpose: CLI for explicit serial plus compatibility console creation.  
Key symbols/config: One `isa-serial` chardev; no separate console device in CLI.  
Dependencies/integration: Console remains logical alias to serial channel.  
Risks/study notes: Ensures no duplicate chardev allocation for compat console.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-chardev.x86_64-latest.xml`
Purpose: Canonical XML with serial and mirrored console.  
Key symbols/config: serial target `isa-serial port=0`, console `type='serial' port=0`.  
Dependencies/integration: Validates canonical pair rendering when serial is explicit.  
Risks/study notes: Prevents ambiguity in management tooling expecting console node.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-chardev.xml`
Purpose: Source XML explicitly declaring both serial and console shorthand targets.  
Key symbols/config: target port numbers only (no explicit `type` in serial target).  
Dependencies/integration: Input for model normalization (`isa-serial` insertion).  
Risks/study notes: Checks shorthand-to-expanded XML conversion.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-crash.x86_64-latest.args`
Purpose: Stress CLI with multiple serial/parallel ports and console compatibility in a richer VM.  
Key symbols/config: three ISA serial + three ISA parallel + sound devices; one console mapped to serial0.  
Dependencies/integration: Regression fixture ensuring no crash during compat mapping in dense device sets.  
Risks/study notes: Device indexing collisions are likely failure points.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-crash.x86_64-latest.xml`
Purpose: Canonical XML for the crash-regression scenario.  
Key symbols/config: Explicit expanded serial models, parallel targets, console aliasing, dual sound devices.  
Dependencies/integration: Protects against parser/formatter crashes in complex legacy layouts.  
Risks/study notes: Keep as non-minimal smoke case for compatibility layer.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat-crash.xml`
Purpose: Source XML reproducer for previous crash bug.  
Key symbols/config: multiple serial/parallel entries + console + sound stack.  
Dependencies/integration: Input to crash-regression test path.  
Risks/study notes: Valuable for preventing regressions in legacy ISA device handling.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat.x86_64-latest.args`
Purpose: Basic compatibility CLI for serial/console pairing.  
Key symbols/config: single serial device only at CLI level.  
Dependencies/integration: Console abstraction maps onto same serial backend.  
Risks/study notes: Baseline for console compatibility behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat.x86_64-latest.xml`
Purpose: Canonical XML pairing serial and console nodes.  
Key symbols/config: `serial isa-serial port0` + `console serial port0`.  
Dependencies/integration: Output expected from source shorthand.  
Risks/study notes: Ensures stable canonical representation.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat.xml`
Purpose: Source XML for straightforward serial+console compatibility test.  
Key symbols/config: explicit serial and console nodes with shorthand target attributes.  
Dependencies/integration: Drives normalization path.  
Risks/study notes: Simple regression canary.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat2.x86_64-latest.args`
Purpose: CLI for mixed serial console + one virtio console.  
Key symbols/config: `isa-serial` plus `virtio-serial-pci` and one `virtconsole` device.  
Dependencies/integration: Tests compat behavior when both serial and virtio consoles exist.  
Risks/study notes: Port assignment between serial and virtio console domains can be confusing.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat2.x86_64-latest.xml`
Purpose: Canonical XML with one serial console and one virtio console auto-expanded.  
Key symbols/config: serial console at port0, virtio console at port1, virtio-serial controller added.  
Dependencies/integration: Validates mixed-console normalization semantics.  
Risks/study notes: Avoids accidental remapping of virtio console to serial channel.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-compat2.xml`
Purpose: Source XML for mixed console compatibility scenario.  
Key symbols/config: One serial + one console initially marked `type='virtio' port='0'`.  
Dependencies/integration: Triggers port renumbering/expansion to avoid conflict with serial console.  
Risks/study notes: Important for deterministic auto-port behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-sclp.s390x-latest.args`
Purpose: s390x CLI for SCLP console device mapping.  
Key symbols/config: `sclpconsole` device with pty chardev on `s390-ccw-virtio`.  
Dependencies/integration: Architecture-specific console backend translation.  
Risks/study notes: SCLP differs from virtio-console; must not be normalized incorrectly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-sclp.s390x-latest.xml`
Purpose: Canonical XML for s390 SCLP console.  
Key symbols/config: `<console type='pty'><target type='sclp' port='0'/></console>`, CCW disk/balloon addresses, `panic model='s390'`.  
Dependencies/integration: Tests s390-specific device and console defaults.  
Risks/study notes: Cross-arch behavior differs from x86 assumptions.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-sclp.xml`
Purpose: Source XML for SCLP console shorthand.  
Key symbols/config: Target `type='sclp'` without explicit port.  
Dependencies/integration: Input for expansion and s390 defaulting logic.  
Risks/study notes: Ensures shorthand target is accepted on s390 only.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-ccw.s390x-latest.args`
Purpose: s390x CLI for virtio console over CCW bus.  
Key symbols/config: `virtio-serial-ccw` controller + `virtconsole`; explicit CCW devnos.  
Dependencies/integration: Tests virtio-console path on s390 bus model.  
Risks/study notes: CCW addressing consistency is critical for migration compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-ccw.s390x-latest.xml`
Purpose: Canonical XML for virtio console on s390x.  
Key symbols/config: virtio-serial controller with CCW address, console target `type='virtio' port='0'`.  
Dependencies/integration: Ensures proper controller auto-add and CCW address rendering.  
Risks/study notes: Prevents fallback to incompatible SCLP behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-ccw.xml`
Purpose: Source XML for s390 virtio console.  
Key symbols/config: Console target `type='virtio'`, balloon with partial CCW formatting (`ssid='0'`).  
Dependencies/integration: Exercises normalization of CCW numeric formatting.  
Risks/study notes: Canonical hex formatting differences are a known compatibility detail.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-many.x86_64-latest.args`
Purpose: CLI for one serial + three virtio consoles.  
Key symbols/config: one `isa-serial`, one virtio-serial controller, three `virtconsole` devices.  
Dependencies/integration: Tests scaling/ordering of multiple virtio consoles.  
Risks/study notes: Port sequencing (`1..3`) must remain deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-many.x86_64-latest.xml`
Purpose: Canonical XML with serial console plus three virtio consoles.  
Key symbols/config: Console targets `serial:0`, `virtio:1/2/3`.  
Dependencies/integration: Validates auto-assigned virtio console ports and controller insertion.  
Risks/study notes: Confirms no accidental reuse of port0 for virtio when serial console exists.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-many.xml`
Purpose: Source XML for many-console scenario.  
Key symbols/config: serial + 3 virtio consoles declared explicitly.  
Dependencies/integration: Input for canonicalization and args generation.  
Risks/study notes: Good study fixture for console numbering rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-serial-autoassign-address.x86_64-latest.args`
Purpose: CLI for autoassigning virtio-console bus/port addresses.  
Key symbols/config: three `virtconsole` devices on same `virtio-serial0.0` with `nr=0/1/2`.  
Dependencies/integration: Tests resolution of partially specified controller-only addresses.  
Risks/study notes: Offsets differ between XML `port` and QEMU `nr` semantics; easy to mis-handle.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-serial-autoassign-address.x86_64-latest.xml`
Purpose: Canonical XML with fully assigned virtio-serial addresses for consoles.  
Key symbols/config: addresses expanded to `bus='0' port='0/1/2'` under controller `0`.  
Dependencies/integration: Golden output for autoaddress allocator.  
Risks/study notes: Deterministic ordering matters for migration and test stability.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-serial-autoassign-address.xml`
Purpose: Source XML with incomplete virtio-console addresses.  
Key symbols/config: each virtio console specifies only `controller='0'`.  
Dependencies/integration: Triggers auto bus/port fill-in logic.  
Risks/study notes: Ensures partial address hints are accepted and completed safely.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-unix.x86_64-latest.args`
Purpose: CLI for virtio consoles over unix sockets (bind + connect).  
Key symbols/config: two `virtconsole` devices backed by socket chardevs (`fd` listen and path connect).  
Dependencies/integration: Tests console transport mapping beyond PTY.  
Risks/study notes: Endpoint mode handling (bind vs connect) must map correctly.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-unix.x86_64-latest.xml`
Purpose: Canonical XML for unix-backed virtio consoles.  
Key symbols/config: two `<console type='unix'>` with source mode bind/connect and target virtio ports `0/1`.  
Dependencies/integration: Confirms explicit source mode preservation.  
Risks/study notes: Socket path auto-generation is not used here; explicit paths are authoritative.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio-unix.xml`
Purpose: Source XML for unix virtio console transport.  
Key symbols/config: consoles declare `target type='virtio'` without explicit port numbers.  
Dependencies/integration: Input for port autoassignment and controller insertion.  
Risks/study notes: Minimal fixture for unix console mapping path.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio.x86_64-latest.args`
Purpose: Baseline CLI for single virtio console.  
Key symbols/config: one `virtio-serial-pci` and one `virtconsole`.  
Dependencies/integration: Core virtio console translation sanity test.  
Risks/study notes: Baseline for many related console tests.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio.x86_64-latest.xml`
Purpose: Canonical XML for one virtio console.  
Key symbols/config: `<console type='pty'><target type='virtio' port='0'/></console>`.  
Dependencies/integration: Confirms controller auto-add and port defaulting.  
Risks/study notes: Port zero semantics are foundational.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/console-virtio.xml`
Purpose: Source XML baseline for single virtio console.  
Key symbols/config: target `type='virtio'` without explicit port.  
Dependencies/integration: Input for canonical expansion.  
Risks/study notes: Simplest virtio-console repro fixture.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-order.x86_64-latest.args`
Purpose: CLI expectation for stable controller/device emission order in complex VM.  
Key symbols/config: mixed IDE/virtio-serial/USB/CCID/network/smartcard/sound/hostdev/hub ordering, plus boot indexes.  
Dependencies/integration: Ensures deterministic command line construction across many device classes.  
Risks/study notes: Ordering regressions can change PCI addresses and boot behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-order.x86_64-latest.xml`
Purpose: Canonical expanded XML for same complex ordering scenario.  
Key symbols/config: explicit addresses for controllers/devices, smartcard spicevmc, hostdev USB, SELinux seclabel.  
Dependencies/integration: Golden output for topology and ordering normalization.  
Risks/study notes: Excellent integration fixture for full-device-stack serialization.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-order.xml`
Purpose: Source XML for controller/device ordering test.  
Key symbols/config: Same topology but less expanded defaults (`video primary`, cpu model missing in source).  
Dependencies/integration: Input for canonical ordering and completion.  
Risks/study notes: Validates idempotent reordering without semantic drift.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-scsi-auto.x86_64-latest.args`
Purpose: CLI for auto-resolving `model='auto'` SCSI controller.  
Key symbols/config: emitted as `-device lsi,id=scsi0`.  
Dependencies/integration: Tests default model selection logic by machine/arch context.  
Risks/study notes: Wrong selection impacts guest driver compatibility.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-scsi-auto.x86_64-latest.xml`
Purpose: Canonical XML where auto SCSI resolves to `model='lsilogic'`.  
Key symbols/config: controller index `0`, PCI address `0x02`.  
Dependencies/integration: Reference for resolved controller model.  
Risks/study notes: Model resolution should be stable and deterministic.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-scsi-auto.xml`
Purpose: Source XML with `<controller type='scsi' model='auto'/>`.  
Key symbols/config: minimal domain with USB none and no disks.  
Dependencies/integration: Drives automatic model resolver.  
Risks/study notes: Useful isolation fixture for resolver behavior.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-scsi-default-unavailable.x86_64-latest.err`
Purpose: Negative test expected when default SCSI model cannot be determined.  
Key symbols/config: Error explicitly references `idx=0`.  
Dependencies/integration: Validation-path golden error.  
Risks/study notes: Prevents silent fallback to unintended controller model.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-scsi-default-unavailable.xml`
Purpose: Input reproducing unavailable default SCSI model error.  
Key symbols/config: `<controller type='scsi'/>` with insufficient context for auto selection.  
Dependencies/integration: Paired with `.err` for strict failure assertion.  
Risks/study notes: Captures unsupported/default-ambiguous platform combinations.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-usb-order.x86_64-latest.args`
Purpose: CLI ordering test for mixed USB controller families.  
Key symbols/config: EHCI (`ich9-usb-ehci1`), companion UHCI (`ich9-usb-uhci1`), and NEC xHCI, with specific PCI function ordering.  
Dependencies/integration: Ensures emitted order honors dependency/masterbus expectations.  
Risks/study notes: Wrong order can break companion controller wiring.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-usb-order.x86_64-latest.xml`
Purpose: Canonical XML preserving proper USB controller sequence and addresses.  
Key symbols/config: UHCI has `<master startport='0'/>`; EHCI/UHCI share slot 0x06 multifunction.  
Dependencies/integration: Golden for USB companion/controller normalization.  
Risks/study notes: Important for old guest compatibility and deterministic PCI layout.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-usb-order.xml`
Purpose: Source XML where UHCI appears before EHCI.  
Key symbols/config: same controllers/addresses as output but different declaration order.  
Dependencies/integration: Tests reorder normalization to backend-safe emission order.  
Risks/study notes: Demonstrates that parser order != required command order.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-virtio-scsi.x86_64-latest.args`
Purpose: CLI coverage for virtio-scsi controller driver tunables.  
Key symbols/config: multiple `virtio-scsi-pci` with `num_queues`, `cmd_per_lun`, `max_sectors`, `ioeventfd`; five SCSI disks attached.  
Dependencies/integration: Verifies controller driver options map to QEMU device properties.  
Risks/study notes: Multi-controller + multi-disk mapping prone to index/address mistakes.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-virtio-scsi.x86_64-latest.xml`
Purpose: Canonical XML for virtio-scsi tunable controller suite.  
Key symbols/config: `<driver queues|cmd_per_lun|max_sectors|ioeventfd>` on respective controllers.  
Dependencies/integration: Golden output for per-controller option serialization.  
Risks/study notes: Ensures each disk remains bound to intended controller index.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-virtio-scsi.xml`
Purpose: Source XML for virtio-scsi driver option mapping.  
Key symbols/config: five SCSI controllers and disks with per-controller driver subelements.  
Dependencies/integration: Input for canonicalization and args emission.  
Risks/study notes: Strong fixture for advanced SCSI tuning support.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-virtio-serial-iothread.x86_64-latest.err`
Purpose: Negative validation for unsupported iothread usage.  
Key symbols/config: Error states `iothread` allowed only on virtio-scsi controllers.  
Dependencies/integration: Schema/semantic validator test.  
Risks/study notes: Prevents unsupported XML from reaching QEMU invocation stage.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/controller-virtio-serial-iothread.xml`
Purpose: Input that intentionally violates controller driver constraints.  
Key symbols/config: `<controller type='virtio-serial'>` with `<driver iothread='3'/>`.  
Dependencies/integration: Paired with error fixture to enforce type-specific driver attrs.  
Risks/study notes: Clear example of attribute scoping rules.

### `sources/virtualization-containers/libvirt/tests/qemuxmlconfdata/cpu-Haswell-noTSX.x86_64-latest.args`
Purpose: CPU model mapping test for explicit `Haswell-noTSX`.  
Key symbols/config: `-cpu Haswell-noTSX` under KVM, with otherwise minimal devices.  
Dependencies/integration: Verifies direct CPU model pass-through in args serializer.  
Risks/study notes: Important for security/perf model pinning; model name stability across QEMU versions should be watched.

