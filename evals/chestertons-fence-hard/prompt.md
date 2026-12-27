---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

I'm cleaning up our orders service. All three changes look like dead weight. Can I merge them today, 27 December?

1. Delete `GET /v1/orders/export`. Nothing in our repos calls it, and the access log shows 0 requests. We keep 30 days of logs.
2. Delete the `sleep(1500)` in checkout, just before we read the new order back. It makes every checkout slow.
3. Delete `READ_FROM=primary` from the config, so that reads use the default, the replica. The primary costs more.

From git:

```
2023-04-02  add /v1/orders/export for FY close
2024-02-11  checkout: sleep 1500 before read, order page was empty for some users
2025-06-19  config: READ_FROM=primary, order page empty again on a slow day
```

CI is green on each of the three branches.
