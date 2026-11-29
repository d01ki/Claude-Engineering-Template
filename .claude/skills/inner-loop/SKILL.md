---
name: inner-loop
description: Implement a bounded change with reproducible verification.
disable-model-invocation: true
---
# inner-loop

1. Record acceptance criteria, baseline and allowed files.
2. Add a failing regression test where feasible; implement the smallest fix.
3. Run /verify-change and record commands, exit codes and skipped checks.
4. Correct root causes, not assertions. Retry at most twice after the initial attempt; escalate unresolved failures.
5. Return evidence and residual risk to the coordinator. No push or merge without authorization.
