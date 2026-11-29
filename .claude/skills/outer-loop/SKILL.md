---
name: outer-loop
description: Coordinate bounded tasks and integrate verified results.
disable-model-invocation: true
---
# outer-loop

1. Confirm scope, autonomy level, acceptance criteria and cost/time budget.
2. Split independent tasks; default to one worker. Use separate worktrees only when authorized and available.
3. Assign non-overlapping write scopes; serialize shared interfaces and migrations.
4. Collect inner-loop evidence; reject missing or failed checks. Integrate and rerun affected checks on the final diff.
5. Stop at budget or repeated failure; request human approval for external actions.
6. Use /reflect to propose reviewed improvements; never silently rewrite policy.
