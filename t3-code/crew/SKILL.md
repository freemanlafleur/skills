---
name: crew
description: "Coordinate work when the user invokes Crew, asks to bring in the crew, or asks to divide work across agents or threads based on provider usage. Crew check previews capacity and assignments. Ordinary builds and discussions about Crew don't dispatch anyone."
---

# Crew

Keep this conversation and its model in charge. Honor the user's assignments, exclusions, budget and team size. A worker does only its assigned job. Follow the host's delegation and permission rules.

## Decide what can run together

Name the outcome, the check that would expose a bad result, and the shared decisions. Keep a coupled change with one owner. A hard bug with no reproduction usually needs one investigation first. If the user requested help on a single change, an independent reproduction or review can be more useful than another editor.

Split work where each result can be checked independently. Check shared resources too. Separate branches can still overwrite the same fixtures, monopolize a simulator or race to deploy to one staging slot. Isolate them or give one owner at a time the shared slot, including fixture cleanup. Tell other workers which resources to leave alone. Size each batch to the useful work, available machines, review capacity and quota. A coordinator and one worker often suffice.

## Choose the team

1. In T3, reuse `orchestrator_capabilities` or get it once per thread, refreshing the catalog when supported. Verify the provider instance, model, options and delegation support. Follow T3's rules for refreshing after a change. Catalog availability and subscription capacity are separate.
2. Before each batch, run the read-only helper bundled beside this skill. Resolve `scripts/usage.py` relative to the loaded skill directory and run it with `python3 -I`. It ranks GPT 6.3 Astra, Claude Opus 5.5 and Gemini 4 Neon by their tightest applicable reported window. Never expose provider files.
3. Prefer the coordinator's family for tightly coordinated implementation when eligible. For independent deliverables, assign whole outcomes to suitable eligible providers with the most headroom. Break similar balances by upcoming reset or sparing the coordinator's provider. Diverse families are useful for independent discovery and review. Avoid permanent model specialties.
4. Reserve the final 10% of any reported window unless the user explicitly assigns that option. Skip unavailable and exhausted choices. Treat provider percentages as approximate headroom, not a price estimate. `unknown` includes readings older than 15 minutes or past reset. If all relevant readings are unknown or the helper fails, disclose that and use requested choices, or one supported worker on the current model if in the pool. Never substitute for a required choice or enable paid overages. Continue independent work when a required choice is blocked.

**Crew check, advice and dry runs end here.** Show cached percentages, reset times with time zone, gaps, proposed assignments and checks. No launches or edits.

## Deliver

- Prefer subagents for results needed here. Use host-native children or T3 `delegate_task` as appropriate for the requested model, settings and checkout. Use separate checkouts for independent edits that need their own branch. A new top-level T3 thread needs a request for one. When authorized, choose it for work that benefits from its own history or follow-up and return its link.
- Give each worker the goal, current revision, necessary context, file ownership or read-only scope, protected behavior, resources, limits and one concrete test. Exclude secrets and forbid further delegation. Ask for **what changed, what ran, actual result, evidence location and remaining uncertainty**. Keep independent reviews blind to the builder's verdict.
- Do local work while workers run. Follow the host's completion instructions. Track dependencies and blockers, inspect partial work before retrying and resolve conflicting findings using a reproduction. Don't silently count a missing result as a pass.
- Unless asked only to launch, inspect the integrated change and rerun the relevant checks together. Use PR Evidence for a PR handoff. Return assignments, meaningful quota tradeoffs, verified outcomes and gaps. Crew alone grants no extra publication or merge authority.
