# Research: sources/base-system/systemd/test/integration-tests/TEST-54-CREDS/systemd.unit-dropin.my-service.service~30-named.service

Source group: `group-008991-a2d720c50ac0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `TEST-54-CREDS/meson.build`

**Purpose**
Defines integration test `TEST-54-CREDS` by extending a shared `integration_test_template`, with a broad matrix of credential injection paths (kernel cmdline, initrd behavior, SMBIOS-like credentials, QEMU fw_cfg, and credential-delivered unit/drop-ins/config snippets).

**Important symbols / configuration**
- `integration_tests += [ integration_test_template + { ... } ]`: registers one test instance.
- `name: fs.name(meson.current_source_dir())`: test name derived from directory (`TEST-54-CREDS`).
- `cmdline` adds:
  - `systemd.set_credential=...` entries (`kernelcmdlinecred`, `sysctl.extra`, `login.motd`, `login.issue`)
  - `systemd.set_credential_binary=waldi:<base64>`
  - `rd.systemd.import_credentials=no` (explicitly disables initrd credential import)
  - `rd.systemd.wants=initrdcred.service` (forces an initrd unit)
- `credentials` adds mixed sources:
  - Inline key-values (`mynspawncredential`, `smbioscredential`, etc.)
  - Credential-backed files for extra unit/drop-ins:
    - `systemd.extra-unit.my-service.service`
    - `systemd.unit-dropin.my-service.service`
    - `systemd.unit-dropin.my-service.service~30-named.service`
  - Extra generated config payloads (`sysusers.extra`, `tmpfiles.extra`, `fstab.extra`, `getty.ttys.container`)
- `qemu-args` adds fw_cfg credential:
  - `-fw_cfg name=opt/io.systemd.credentials/myqemucredential,string=othervalue`
- `firmware: auto`

**Dependencies**
- Meson test harness variables: `integration_test_template`, `integration_tests`.
- QEMU support for `-fw_cfg`.
- systemd credential import/consumption mechanisms in kernel/initrd/userspace test image.
- The three local credential payload files listed above.

**Integration role**
Acts as the central orchestrator for credential-related end-to-end behavior in this test directory, combining multiple credential transports and consumers into one boot/test scenario.

**Risks**
- High coupling to shared template semantics (`cmdline`, `credentials`, `qemu-args` merge behavior).
- Potential flakiness if boot/initrd behavior changes around `rd.systemd.import_credentials` or `rd.systemd.wants`.
- Encoded binary credential value correctness is opaque; silent decode/content mismatch risk.
- Overloaded scenario may make failure attribution harder (many credential paths tested at once).

**Study notes**
- Verify how `systemd.extra-unit.*` and `systemd.unit-dropin.*` naming maps to destination paths at runtime.
- Trace precedence/order for drop-ins, especially with `~30-named` suffix.
- Confirm which assertions in the paired test script map to each injected credential.

---

## `TEST-54-CREDS/systemd.extra-unit.my-service.service`

**Purpose**
Credential-provided full unit fragment for `my-service`, likely testing “extra unit file” injection.

**Important symbols / configuration**
- `[Service]`
- `Type=oneshot`
- `ExecStart=touch /tmp/unit-cred`

**Dependencies**
- Service manager accepting this injected unit definition.
- Writable `/tmp` inside test VM/container.

**Integration role**
Provides a concrete side effect (`/tmp/unit-cred`) to prove that a full unit delivered via credential was materialized and executed.

**Risks**
- Minimal unit content: relies on external defaults/other unit sections.
- `touch`-based assertion can be brittle if `/tmp` lifecycle/isolation differs across environments.

**Study notes**
- Check whether this file is expected to become a standalone unit or to augment an existing one.
- Compare execution evidence with drop-in files to validate layering semantics.

---

## `TEST-54-CREDS/systemd.unit-dropin.my-service.service`

**Purpose**
Credential payload for a generic drop-in applied to `my-service`.

**Important symbols / configuration**
- `[Service]`
- `ExecStart=touch /tmp/unit-dropin`

**Dependencies**
- Drop-in merge logic for target unit `my-service.service`.

**Integration role**
Validates that unnamed/default drop-in content sourced from credential is installed and takes effect.

**Risks**
- `ExecStart` in drop-ins can reset/replace prior `ExecStart` depending on unit merge rules; may interact with other injected fragments.
- Ambiguity without explicit clear (`ExecStart=`) line may create version-sensitive behavior.

**Study notes**
- Inspect expected final unit merged state in test assertions.
- Determine whether this should append, replace, or coexist with other `ExecStart` definitions.

---

## `TEST-54-CREDS/systemd.unit-dropin.my-service.service~30-named.service`

**Purpose**
Credential payload for a specifically named drop-in (`30-named`) targeting `my-service.service`, likely to test ordered/named drop-in handling.

**Important symbols / configuration**
- `[Service]`
- `ExecStart=touch /tmp/unit-named-dropin`

**Dependencies**
- Filename parsing convention that maps `...~30-named.service` to a drop-in name/order.
- Drop-in ordering/precedence rules in systemd.

**Integration role**
Exercises deterministic ordering and naming behavior for credential-injected drop-ins, complementary to the unnamed drop-in above.

**Risks**
- Behavior tightly tied to naming-to-drop-in translation logic; regressions there may not be obvious.
- Multiple `ExecStart` sources increase chance of non-obvious override order.

**Study notes**
- Confirm expected precedence between this named drop-in and the generic drop-in.
- Map resulting `ExecStart` set/order to observed `/tmp/*` artifacts in the test outcome.

