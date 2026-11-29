# Trust Engineering v3

## Design
Trust is earned through observable evidence. The main agent owns orchestration; optional read-only specialists provide independent analysis. Inner loops implement and verify bounded tasks; the outer loop integrates results and proposes improvements.

```mermaid
flowchart TD
 A[Goal and budget] --> B[Scope and risk]
 B --> C[Implement]
 C --> D{Verify}
 D -->|Fail within budget| C
 D -->|Fail or unknown| E[Escalate]
 D -->|Pass| F[Integrate and recheck]
 F --> G[Human approval when required]
 G --> H[Reflect and propose controls]
 H -.-> B
```

## Controls
Use existing L1–L4 autonomy policy. Default L2. No autonomous merge or scheduler is installed. High-risk changes require human review. CI structural checks are not application verification. Configure real stack-specific tests and protected branches before increasing autonomy.

## Metrics
Track PR throughput, revert rate, first-pass CI rate, human interventions, regression escapes and cost per PR. Compare against a baseline; never optimize throughput alone.

## Research references
- [Public pstack skills](https://github.com/cursor/plugins/tree/main/pstack/skills): public examples of verification, blast-radius and architecture skills.
- [Talk transcript](https://www.textpurr.com/transcript/how-i-shipped-2000-prs-last-month-trusting-ai-agentsgrok-botlauren-tan): self-reported throughput, not independently audited.
- [Loop analysis](https://thoughtfulbits.ai/how-to-be-like-poteto): secondary interpretation of inner and outer loops.

This is an original adaptation, not a reproduction of private Grok infrastructure.