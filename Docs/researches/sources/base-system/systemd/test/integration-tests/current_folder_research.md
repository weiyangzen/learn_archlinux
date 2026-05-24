# Folder Research: sources/base-system/systemd/test/integration-tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 214
- Direct child folders: 70

## Direct Child Folders

- `sources/base-system/systemd/test/integration-tests/TEST-01-BASIC`
- `sources/base-system/systemd/test/integration-tests/TEST-02-UNITTESTS`
- `sources/base-system/systemd/test/integration-tests/TEST-03-JOBS`
- `sources/base-system/systemd/test/integration-tests/TEST-04-JOURNAL`
- `sources/base-system/systemd/test/integration-tests/TEST-05-RLIMITS`
- `sources/base-system/systemd/test/integration-tests/TEST-06-SELINUX`
- `sources/base-system/systemd/test/integration-tests/TEST-07-PID1`
- `sources/base-system/systemd/test/integration-tests/TEST-08-INITRD`
- `sources/base-system/systemd/test/integration-tests/TEST-09-REBOOT`
- `sources/base-system/systemd/test/integration-tests/TEST-10-MOUNT`
- `sources/base-system/systemd/test/integration-tests/TEST-13-NSPAWN`
- `sources/base-system/systemd/test/integration-tests/TEST-15-DROPIN`
- `sources/base-system/systemd/test/integration-tests/TEST-16-EXTEND-TIMEOUT`
- `sources/base-system/systemd/test/integration-tests/TEST-17-UDEV`
- `sources/base-system/systemd/test/integration-tests/TEST-18-FAILUREACTION`
- `sources/base-system/systemd/test/integration-tests/TEST-19-CGROUP`
- `sources/base-system/systemd/test/integration-tests/TEST-21-DFUZZER`
- `sources/base-system/systemd/test/integration-tests/TEST-22-TMPFILES`
- `sources/base-system/systemd/test/integration-tests/TEST-23-UNIT-FILE`
- `sources/base-system/systemd/test/integration-tests/TEST-24-CRYPTSETUP`
- `sources/base-system/systemd/test/integration-tests/TEST-25-IMPORT`
- `sources/base-system/systemd/test/integration-tests/TEST-26-SYSTEMCTL`
- `sources/base-system/systemd/test/integration-tests/TEST-29-PORTABLE`
- `sources/base-system/systemd/test/integration-tests/TEST-30-ONCLOCKCHANGE`
- `sources/base-system/systemd/test/integration-tests/TEST-31-DEVICE-ENUMERATION`
- `sources/base-system/systemd/test/integration-tests/TEST-32-OOMPOLICY`
- `sources/base-system/systemd/test/integration-tests/TEST-34-DYNAMICUSERMIGRATE`
- `sources/base-system/systemd/test/integration-tests/TEST-35-LOGIN`
- `sources/base-system/systemd/test/integration-tests/TEST-36-NUMAPOLICY`
- `sources/base-system/systemd/test/integration-tests/TEST-38-FREEZER`
- `sources/base-system/systemd/test/integration-tests/TEST-43-PRIVATEUSER-UNPRIV`
- `sources/base-system/systemd/test/integration-tests/TEST-44-LOG-NAMESPACE`
- `sources/base-system/systemd/test/integration-tests/TEST-45-TIMEDATE`
- `sources/base-system/systemd/test/integration-tests/TEST-46-HOMED`
- `sources/base-system/systemd/test/integration-tests/TEST-50-DISSECT`
- `sources/base-system/systemd/test/integration-tests/TEST-52-HONORFIRSTSHUTDOWN`
- `sources/base-system/systemd/test/integration-tests/TEST-53-TIMER`
- `sources/base-system/systemd/test/integration-tests/TEST-54-CREDS`
- `sources/base-system/systemd/test/integration-tests/TEST-55-OOMD`
- `sources/base-system/systemd/test/integration-tests/TEST-58-REPART`
- `sources/base-system/systemd/test/integration-tests/TEST-59-RELOADING-RESTART`
- `sources/base-system/systemd/test/integration-tests/TEST-60-MOUNT-RATELIMIT`
- `sources/base-system/systemd/test/integration-tests/TEST-62-RESTRICT-IFACES`
- `sources/base-system/systemd/test/integration-tests/TEST-63-PATH`
- `sources/base-system/systemd/test/integration-tests/TEST-64-UDEV-STORAGE`
- `sources/base-system/systemd/test/integration-tests/TEST-65-ANALYZE`
- `sources/base-system/systemd/test/integration-tests/TEST-66-DEVICE-ISOLATION`
- `sources/base-system/systemd/test/integration-tests/TEST-67-INTEGRITY`
- `sources/base-system/systemd/test/integration-tests/TEST-68-PROPAGATE-EXIT-STATUS`
- `sources/base-system/systemd/test/integration-tests/TEST-69-SHUTDOWN`
- `sources/base-system/systemd/test/integration-tests/TEST-70-TPM2`
- `sources/base-system/systemd/test/integration-tests/TEST-71-HOSTNAME`
- `sources/base-system/systemd/test/integration-tests/TEST-72-SYSUPDATE`
- `sources/base-system/systemd/test/integration-tests/TEST-73-LOCALE`
- `sources/base-system/systemd/test/integration-tests/TEST-74-AUX-UTILS`
- `sources/base-system/systemd/test/integration-tests/TEST-75-RESOLVED`
- `sources/base-system/systemd/test/integration-tests/TEST-78-SIGQUEUE`
- `sources/base-system/systemd/test/integration-tests/TEST-79-PRESSURE`
- `sources/base-system/systemd/test/integration-tests/TEST-80-NOTIFYACCESS`
- `sources/base-system/systemd/test/integration-tests/TEST-81-GENERATORS`
- `sources/base-system/systemd/test/integration-tests/TEST-82-SOFTREBOOT`
- `sources/base-system/systemd/test/integration-tests/TEST-84-STORAGETM`
- `sources/base-system/systemd/test/integration-tests/TEST-85-NETWORK`
- `sources/base-system/systemd/test/integration-tests/TEST-86-MULTI-PROFILE-UKI`
- `sources/base-system/systemd/test/integration-tests/TEST-87-AUX-UTILS-VM`
- `sources/base-system/systemd/test/integration-tests/TEST-88-UPGRADE`
- `sources/base-system/systemd/test/integration-tests/TEST-89-RESOLVED-MDNS`
- `sources/base-system/systemd/test/integration-tests/TEST-90-RESTRICT-FSACCESS`
- `sources/base-system/systemd/test/integration-tests/TEST-91-LIVEUPDATE`
- `sources/base-system/systemd/test/integration-tests/standalone`

## Direct File Signals

### `sources/base-system/systemd/test/integration-tests/README.md`

- Status: `OK`
- Source group: `group-008943-80d2ed6c5cba`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/integration-test-wrapper.py`

- Status: `OK`
- Source group: `group-008943-80d2ed6c5cba`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/integration-tests/meson.build`

- Status: `OK`
- Source group: `group-008943-80d2ed6c5cba`
- This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
