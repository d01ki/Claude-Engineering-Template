# Trust engineering

- Prefer deterministic tests and architecture constraints over prose assertions.
- Missing evidence is UNKNOWN, not PASS. Never weaken tests to pass.
- Apply existing autonomy rules; default L2 remains unchanged.
- High-risk or unknown changes require human review before merge.
- Stop after two correction attempts or the approved budget, whichever comes first.
- Treat agent output as untrusted until independently checked. No self-approval.
- Reflection proposes changes; it cannot relax guardrails automatically.
