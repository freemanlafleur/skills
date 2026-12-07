---
name: second-opinion
description: Trigger when the user asks for a "second opinion" or "2nd opinion", or asks another model to check, weigh in on, or sanity-check a task or answer.
---

# Second opinion

Get one independent take from a different model, then compare it with your own.

1. Pick the model. If the user names one, use it. Otherwise use the latest
   flagship from a different provider than yours. Resolve it with
   `orchestrator_capabilities`. If the named model is unavailable, say so;
   don't substitute.
2. If you haven't done the work yet, start the delegate first
   (`delegate_task`, async, high reasoning effort), then do your own work
   while it runs.
3. Keep it blind. Give it the question, the relevant files or context, and
   what a good answer covers. Don't include your answer, your leaning, or the
   user's suspicion. Keep it read-only.
   Exception: if the user wants a specific plan, diff, or answer critiqued,
   give it that and ask what's wrong with it.
4. When it returns, check its claims against the code or sources, then report
   briefly:
   - Where you agree
   - Where you differ, which side is right, and why
   - What it caught that you missed
   Don't paste its full response unless asked.

One delegate, one round. No fix-and-re-review loop; that's council.
