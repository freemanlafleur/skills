---
name: second-opinion
description: Get one independent review from another model when the user asks for a "second opinion" or "2nd opinion", or asks another model to check, weigh in on, or sanity-check a task or answer.
---

# Second opinion

One read-only delegate, one round. Compare its independent take with your own. Keep advice read-only and never auto-merge.

1. **Choose the reviewer.** Honor the user's model and effort choices. Otherwise use a current flagship from a different model family at high reasoning effort when supported. Follow T3 Code's capability and delegation rules. If the model or delegation is unavailable, report the gap without substituting or simulating a reviewer. Label any assessment of your own as a solo take.
2. **Keep the review blind.** Give a fresh delegate the question, constraints, success criteria and relevant sources it may access. Withhold your answer and leaning. Preserve the user's concern as a neutral question. When the user wants a specific plan, patch or answer critiqued, include that exact artifact. Ask for evidence, no edits and no further delegation.
3. **Start asynchronously.** If you still need to form your view, launch the review first and work independently on the same material while it runs. Keep the reviewed version stable.
4. **Check the claims.** Verify consequential points against the code, tests or primary sources. Briefly name the reviewer, give your conclusion, note meaningful agreement and explain what settled any disagreement. Credit anything you missed and flag remaining uncertainty. Share the full response only on request.

For an implementation review, have both sides answer these questions independently.

- What improves for the user?
- What could go wrong if this exact patch shipped on its own today?
- Is the benefit worth the added complexity?
- Which important claim is still unproved, and what check would settle it?

End the review after synthesis. Only implement changes the user also requested. No second review round.
