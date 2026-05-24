# Research: sources/virtualization-containers/libvirt/tests/securityselinuxhelperdata/virtual_domain_context

Source group: `group-029824-7b23852a30c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/securityselinuxhelperdata/lxc_contexts`

**Purpose**
Defines expected SELinux context strings used by libvirt SELinux helper tests for LXC/sandbox labeling behavior.

**Important symbols / configuration**
- `process`: `system_u:system_r:svirt_lxc_net_t:s0`  
  Expected domain label for container process context.
- `content`: `system_u:object_r:virt_var_lib_t:s0`  
  Expected label for libvirt-managed content under var-lib-style storage.
- `file`: `system_u:object_r:svirt_sandbox_file_t:s0`  
  Expected label for sandbox file objects.
- `sandbox_kvm_process`: `system_u:system_r:svirt_qemu_net_t:s0`  
  KVM/QEMU sandbox process domain.
- `sandbox_lxc_process`: `system_u:system_r:svirt_lxc_net_t:s0`  
  LXC sandbox process domain.

**Dependencies**
- SELinux policy type names (`svirt_*`, `virt_*`) being present on test host/build environment.
- libvirt test code that parses key-value fixture files and compares computed labels.

**Integration role**
Acts as golden test data for verifying that SELinux helper logic maps virtualization mode (LXC vs KVM) to correct process/file/content labels.

**Risks**
- Policy type drift across distributions/policy versions can break tests without functional regressions.
- Hard-coded MLS/MCS level `s0` may not reflect environments using category sets.
- Overlap of `process` and `sandbox_lxc_process` could hide distinction bugs if tests are not specific.

**Study notes**
- This fixture is declarative only; behavior must be inferred from consuming test code.
- Compare with policy-dependent test skips to understand portability strategy.

---

## `sources/virtualization-containers/libvirt/tests/securityselinuxhelperdata/virtual_domain_context`

**Purpose**
Provides expected SELinux process-domain contexts for “virtual domain” test cases.

**Important symbols / configuration**
- `system_u:system_r:svirt_t:s0`
- `system_u:system_r:svirt_tcg_t:s0`  
These likely represent alternative valid domain labels (standard virt vs TCG/emulation-related domain).

**Dependencies**
- SELinux policy shipping both `svirt_t` and `svirt_tcg_t` types.
- Test logic that accepts one or both entries as expected outcomes.

**Integration role**
Used as baseline expected domain contexts when validating domain labeling decisions in SELinux helper paths.

**Risks**
- Multiple valid contexts can mask regressions if assertions are too permissive.
- Policy differences may remove/rename `svirt_tcg_t`, causing environment-specific failures.

**Study notes**
- The two-line format implies list semantics, not key-value mapping.
- Verify consumer interpretation (ordered match vs set membership).

---

## `sources/virtualization-containers/libvirt/tests/securityselinuxhelperdata/virtual_image_context`

**Purpose**
Specifies expected SELinux file-object contexts for virtual machine image files in tests.

**Important symbols / configuration**
- `system_u:object_r:svirt_image_t:s0`
- `system_u:object_r:virt_content_t:s0`  
Two acceptable/expected image labeling targets depending on policy/runtime path.

**Dependencies**
- SELinux object types for virt image/content in local policy.
- Test harness logic that reads line-based expected contexts.

**Integration role**
Golden data for image label verification, ensuring libvirt assigns/recognizes valid image file contexts.

**Risks**
- Policy variation between hosts may alter preferred image label type.
- If tests don’t distinguish when each type should apply, subtle mislabeling may pass.

**Study notes**
- This fixture complements `virtual_domain_context` (process label) by covering storage/object label side.
- Cross-check with any relabel workflow tests for end-to-end domain+image consistency.

