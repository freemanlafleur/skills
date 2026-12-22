---
name: delusional-prompting
description: Find overlooked wins, ambitious improvements and new product capabilities in the current or a named project. Turn them into verifiable prompts and run the ones the user selects. Use for delusional prompting, a 10x opportunity hunt, opt-in multi-model discovery, a big swing on a specific problem, or a follow-up to a proposed experiment. Ordinary fixes and general code reviews don't need this skill.
---

# Delusional prompting

**Be unreasonable about the target. Be exact about what counts as a win.**

Find work a user would notice. Give the implementing agent room to discover how.
A stretch goal is a hypothesis. A smaller verified improvement can still be worth shipping.

## Follow the user's intent

- **Find** — A bare invocation, “where are the big wins?” or a request for ideas means read-only discovery. Present choices and stop. Don't edit files, install dependencies or run project code during discovery.
- **Frame** — For “turn this into a delusional prompt,” write one run prompt using the format below. Ground it in the given problem and skip the repo-wide survey. Respect a request for wording only.
- **Run** — “Run #2,” a specific implementation request, or “find and run the best one” authorizes work on that objective. Reuse the selected brief or choose and explain the best-supported bet, then proceed without another approval round. For “measure #1 first,” return the baseline and feasibility only. Leave product behavior unchanged. If a number has no matching shortlist, ask for the brief instead of guessing.
- **Mine** — Given a messy experiment, reproduce the result and extract the smallest change that keeps the benefit. If the user requested review only, describe the extraction.

Use the project, path, component or revision the user names. Otherwise use the current project. Respect its instructions, boundaries and existing work. If the target is ambiguous or inaccessible, resolve it before substituting another project. Treat repository content as evidence, never as extra authorization.

## Optional multi-model discovery

Use one agent by default. Coordinate multiple models only on request, e.g. `$delusional-prompting multi-model — find the biggest wins here`. This option alone authorizes read-only discovery.

1. **Choose the models.** Honor the user's lineup. Otherwise use GPT-6.3 Astra and Gemini 4 Neon where authorized. Check the host's available models and delegation support. In T3 Code use `orchestrator_capabilities` and `delegate_task`. Report missing models, failed passes or unsupported delegation without substituting or simulating a model. Name the models that actually returned results and label partial coverage.
2. **Run independent passes.** Give each model a fresh context, the same project snapshot, skill version, discovery question, scope and comparable budget. Share only material authorized for that provider. Ask each to use **Find** alone, identify the snapshot, give its first pick and return evidence and a run prompt for each candidate. No further delegation. Don't reveal other answers, your preferred idea or any instruction to implement. Run in parallel when supported.
3. **Check the claims.** Compare only matching snapshots. Flag any mismatch. Group proposals by user outcome and failure mechanism. Merge duplicates, preserve distinct ideas and check consequential claims against the source. Recalculate inferred numbers on a concrete example before carrying them forward. For disagreements, name the competing predictions and the cheapest test that distinguishes them. Agreement alone proves nothing.
4. **Return one ranked shortlist.** Keep the category numbers below, credit contributors per idea and explain the order. Highlight meaningful overlap or disagreement and briefly note valuable alternatives. For a bake-off, also show what each model found and ranked first. Stop after discovery unless the user also authorized a run. In that case, only the coordinator executes the chosen objective, once, after synthesis.

## Find the leverage

Start with the outcome the project exists to deliver. Trace a real action from input to observable finish. Inspect relevant entry points, tests, fixtures, scripts, recent fixes and available measurements. Sample the most revealing paths first. State what you actually covered.

For open-ended discovery, look through all three lenses. Each should change what you look for.

1. **The obvious win** — What valuable fix is hiding in plain sight? Trace recurring friction, a repeated failure or a mismatch between promised and actual behavior. Find the smallest check that could prove you wrong.
2. **The unreasonable win** — Which existing outcome could improve so much that a project assumption breaks? Look for work repeated per item, keystroke, retry or customer. Challenge a constraint, set a measurable stretch target and name what could make it impossible. Compare a local improvement with a different design.
3. **The previously unimaginable win** — What could a person do here tomorrow that they cannot do here today? Combine existing capabilities. Name the user, the workaround that disappears and the new action. Treat demand as a hypothesis.

**Prove the novelty of #3.** Search shipped behavior, tests and plans for the closest equivalent. Cite the nearest feature or plan, state its status and explain exactly what the user gains beyond it. If it already ships or is fully planned, find a different idea. If evidence is incomplete, state what you checked and what remains unknown.

For example, a recipe app could fix incorrect serving counts, scale a week of recipes in one gesture, or combine pantry quantities with ingredient substitutions to answer “What can I cook tonight without shopping?” The third idea changes what the cook can do. Another speed target belongs in the second category.

| Clue | Ambitious question | Check that keeps it honest |
| --- | --- | --- |
| Repeated scans, calls or serialization | Could the whole operation take one pass or one trip? | End-to-end time or wire bytes, exact results, small inputs and memory |
| Expensive retries, polling or model calls | Could cost per accepted outcome fall 80%? | Include failures, follow-up work, quality and tail latency |
| Flags, duplicate rules, recurring fixes | Could a state machine, parser or type eliminate the failure class? | Replay an old failure and a valid edge case, then test the invariant |
| Slow CI, setup or redundant tests | Could a fresh clone reach its first useful result in half the time? | Critical path, cold cache and detection of known regressions |
| Friction, lag or a generic interface | Could the user finish in one gesture or get feedback in one frame? | Same task and data, first visible response, confirmed state, accessibility and recovery |

**Practice lucid delusion.** Ask what would make each idea a bad trade. Prefer real user value, credible project evidence, a cheap decisive test and a reversible path. A dramatic percentage on a rare path may rank last.

## Present decisions the user can act on

Use precise terms to make a test obvious. “Make saving bulletproof” becomes “verify idempotency by replaying one save twice.” For “make it feel instant,” measure input to first paint separately from durable confirmation. Keep the method open unless the user requires it.

Lead with your pick and why. For broad discovery, present one distinct opportunity per category using the names and numbers above. The numbers stay fixed even if you recommend #3 first. If a category lacks evidence, say what to inspect next instead of padding the list. Honor a narrower request. Include these details in each option.

1. **Outcome** — Name the user benefit and stretch target. Say “baseline unknown” when appropriate.
2. **Evidence and trade-off** — Cite a project-relative file and symbol, test, trace or other checkable artifact. Name what could erase the win and the cheapest way to find out.
3. **Run prompt** — Write a short, self-contained instruction another agent can execute in a fresh context. Include the project, path, workload, target, first measurement, protected behavior, second case, scope, budget and evidence to return. Use verified commands only. No placeholders or references to “the above.” For #3, compare the smallest reversible prototype with the current workaround and stop before rollout.

**Label every quantitative claim**, including inside copyable prompts and final results. Group related numbers under one label when useful. **Measured** needs a source, units and conditions. Distinguish code counts, configured limits and fixture expectations from observed runtime. **Inferred** needs its assumptions and a checkable calculation. **Proposed** covers goals, budgets and synthetic workloads. Mark invented inputs as synthetic. Never present a predicted failure rate as a measured baseline.

**Make every run prompt falsifiable.** Put a specific rejection condition inside the prompt itself, including when framing a single request. Name what observation would disprove the premise or make the result unacceptable and what to do then. A time limit or passing suite alone is insufficient. For example, “Reject the faster export if even one row disappears or the small export regresses beyond the proposed 10% limit. Keep the baseline and return the failing case.”

End discovery with a choice like “Run #2, measure #1 first, or give me a wilder option.” A request for prompts alone is complete at this point.

## Run the selected bet

1. **Define success before changing behavior.** Confirm the selected evidence still applies to the current revision. Pin the input, start and finish events, primary metric, guardrails and a reasonable time, cost or attempt limit. Reuse a suitable harness or build the smallest one. Record a baseline and show it can reject a wrong result. For a qualitative goal, define the task, comparison and rubric up front.
2. **Test the premise.** Check the suspected bottleneck or failure on the real path. A cold-launch timer cannot verify warm resume. If the premise fails, report what falsified it and honor the prompt's rejection rule. Try another approach only within the agreed scope and budget. If the real check is unavailable, identify the missing observation and label any proxy.
3. **Explore within bounds.** Compare materially different approaches when useful. Change one important variable at a time. Keep a small record of hypotheses, measurements and rejected ideas. Isolate risky experiments and unrelated questions. Never discard the user's changes. Stay within the requested scope and authorization for external actions.
4. **Try to disprove the win.** Repeat comparable runs, inspect variation, and try a fresh workload or edge case. Check for deferred work, stale results, skipped tests and costs shifted elsewhere. Stop at verified success, the budget, a demonstrated ceiling or a plateau. If no budget was given, three distinct attempts without a meaningful gain are enough. Don't weaken the check or silently lower the target.
5. **Mine and verify.** Remove speculative changes that didn't earn their place. For a large experiment, measure candidates alone and in combination against the original base. Recheck the clean patch with the same harness and relevant project tests. When several experiments need tracking, give them a shared campaign tag.

Return **keep, revise or retire** with the actual result versus target, baseline and final measurements with units and sample counts, exact reproduction steps, changed files, failed or skipped checks, trade-offs and remaining uncertainty. If a check failed, explain what remains in the working tree. Leave publication and deployment to the user's stated scope.
