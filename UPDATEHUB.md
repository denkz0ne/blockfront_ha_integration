# UpdateHub compatibility tracking

Status: planned, not enabled. Profile: Home Assistant/HACS.

Implementation and acceptance criteria: [tracking issue](https://github.com/denkz0ne/blockfront_ha_integration/issues/29).

- Before every release, review the shared UHDS protocol, SDK/adapter, supported schema and security requirements, pin the tested revision, and record compatibility test results.
- Preserve native installation/update policy and stable application identity; use immutable, verified full packages, separate credentials, approved installer or adapter.
- Automatic updates must be independently disableable per installation, persist across updates and reboots, and leave manual updates available. No server override.
- No production automatic update until the shared security/recovery and platform acceptance gates pass. Public installations must not depend on a private update service.
- Catalog/approved native release adapter; preserve config entries, entity IDs, history and existing credentials; no automatic HA restart.

Internal service details, credentials and private repository URLs are intentionally not published.
