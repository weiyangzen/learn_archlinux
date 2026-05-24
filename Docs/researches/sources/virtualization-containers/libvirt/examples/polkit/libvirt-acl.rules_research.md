# Research: sources/virtualization-containers/libvirt/examples/polkit/libvirt-acl.rules

Source group: `group-029561-7172de17b5e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/examples/polkit/libvirt-acl.rules`

**Purpose**
- Example Polkit JavaScript rule for `libvirt` API authorization.
- Demonstrates role-based access control with:
  - One full-access `admin` role.
  - Several restricted roles (`operator`, `userA`, `userB`, `userC`) constrained by allowed API list + VM/domain name regex.

**Important symbols / configuration**
- `Role(name)` class-like constructor:
  - `users`, `groups`: explicit identity membership.
  - `domains`: regex constraint for domain name matching.
  - `check(subject, api, domain)`: grants if subject is member and role/domain conditions pass.
- Role instances:
  - `admin`: unrestricted API/domain.
  - `operator`: any domain (`/.*/`) but only APIs in `restrictedActions`.
  - `userA|B|C`: domains prefixed by `a|b|c` (`/^a/`, etc.).
- `restrictedActions`: allowlist of domain operations (start/stop/suspend/read/snapshot/etc.) for non-admin roles.
- `polkit.addRule(...)`:
  - Handles only `org.libvirt.api.*`.
  - Extracts `api` and `domain_name`.
  - Decision flow: admin allow -> non-restricted APIs not handled -> restricted roles allow -> explicit deny.

**Dependencies**
- Polkit JS rule engine (`polkit.addRule`, `polkit.Result`, `polkit.log`).
- Libvirt action naming convention (`org.libvirt.api.<api>`).
- Action metadata key `domain_name` from libvirt policy checks.

**Integration role**
- Drop-in example rule file for Polkit integration with libvirt.
- Shows how host admins can partition tenant control by domain naming conventions.

**Risks / caveats**
- Domain-prefix security model is naming-based; weak if naming policy is not strictly enforced.
- Hardcoded users/groups can drift from real IAM/LDAP state.
- `restrictedActions` must be maintained as libvirt APIs evolve; missing new actions could cause unintended behavior (`NOT_HANDLED` fallback to other policy layers).
- Logs include usernames/groups/domain names (audit value vs potential information exposure).

**Study notes**
- Key learning point: layered auth decision (`NOT_HANDLED` vs `YES/NO`) is crucial in Polkit composition.
- Good reference for combining user/group membership and object-scoped regex ACLs.
- Compare this with production policies that pull identities dynamically rather than static arrays.

---

## FILE: `sources/virtualization-containers/libvirt/examples/polkit/meson.build`

**Purpose**
- Installs the example ACL rule into the examples tree during build/install.

**Important symbols / configuration**
- `install_data('libvirt-acl.rules', install_dir: example_dir / 'polkit')`
  - Installs the rules file as data, not compiled output.
  - Uses Meson path join via `example_dir / 'polkit'`.

**Dependencies**
- Meson build system.
- `example_dir` must be defined in surrounding Meson context.

**Integration role**
- Ensures this Polkit example is packaged with libvirt examples for downstream users/distributions.

**Risks / caveats**
- This installs to an examples directory, not necessarily active Polkit rules location; operators must still deploy to the correct system policy path.
- If `example_dir` changes upstream, install location semantics change.

**Study notes**
- Minimal Meson pattern for shipping policy examples.
- Useful when tracing how documentation/examples end up in install artifacts.

