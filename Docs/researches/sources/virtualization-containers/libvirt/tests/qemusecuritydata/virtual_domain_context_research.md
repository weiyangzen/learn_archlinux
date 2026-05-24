# Research: sources/virtualization-containers/libvirt/tests/qemusecuritydata/virtual_domain_context

Source group: `group-029792-ba63017aa2de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemusecuritydata/virtual_domain_context`

**Purpose**
- Test fixture listing expected SELinux security contexts for a virtual domain process in libvirt QEMU security tests.

**Important symbols/configuration**
- `system_u:system_r:svirt_t:s0`
- `system_u:system_r:svirt_tcg_t:s0`
- These are SELinux context strings (`user:role:type:level`) and represent allowed/expected domain process labels under different execution modes.

**Dependencies**
- SELinux-enabled test environment and policy definitions containing `svirt_t` / `svirt_tcg_t`.
- libvirt test logic that reads this fixture and compares actual computed/applied labels.

**Integration role**
- Acts as canonical expected data for `qemusecuritydata` tests.
- Helps validate that libvirt assigns/handles domain process labels correctly for QEMU-related security paths.

**Risks**
- Policy/type naming differences across distros or SELinux policy versions can cause brittle tests.
- If SELinux policy evolves but fixture is not updated, false negatives can appear.

**Study notes**
- Trace which test case consumes this file and whether order of lines matters.
- Confirm when `svirt_t` vs `svirt_tcg_t` is expected (e.g., accelerator/config-dependent paths).

---

### FILE: `sources/virtualization-containers/libvirt/tests/qemusecuritydata/virtual_image_context`

**Purpose**
- Test fixture listing expected SELinux file/object contexts for virtual disk/image content.

**Important symbols/configuration**
- `system_u:object_r:svirt_image_t:s0`
- `system_u:object_r:virt_content_t:s0`
- These represent expected SELinux object labels for VM storage/content files.

**Dependencies**
- SELinux policy with `svirt_image_t` and `virt_content_t` types.
- libvirt/QEMU security-label test code that validates image labeling behavior against this fixture.

**Integration role**
- Provides expected image/file label outputs in qemu security data tests.
- Complements domain context fixture to validate both process and storage labeling paths.

**Risks**
- Label expectations may vary by policy packaging or host defaults, leading to environment-sensitive failures.
- Missing updates when policy semantics change can invalidate test assumptions.

**Study notes**
- Check if tests treat both labels as alternatives or scenario-specific outputs.
- Cross-read with related fixtures to map which VM/image configuration triggers each label.

