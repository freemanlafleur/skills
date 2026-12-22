---
name: council
description: Run independent cross-family reviews of the same question, plan, answer or patch. Use when the user asks for Council, Basic Council or a panel of models to review the whole task. Use second-opinion for a single outside take.
---

# Council

Council and Basic Council use the same process. Advice, critique and “should we ship?” are read-only. Only an explicit request to implement or fix authorizes edits. Never auto-merge.

## Get independent reviews

1. **Set the scope.** Identify the decision, constraints, success criteria and exact material under review. Review existing work as supplied, even when asked to fix findings. If the user asks to build something new and review it, the coordinator implements and tests it first.
2. **Choose the panel.** Honor the user's lineup and effort settings. Default to Opus 5.5, Gemini 4 Neon and GPT 6.3 Astra at high effort. Count the coordinator toward its own slot only if it can assess the whole scope independently, did not author the work and records its judgment before seeing other reviews. Otherwise use a fresh reviewer for that slot.
3. **Give everyone the same brief.** Include the entire scope and the same snapshot, including relevant uncommitted changes. Share only material authorized for each provider. Withhold preferred answers, suspicions and other reviews. No personas, divided assignments or further delegation. Ask each reviewer for a recommendation, the strongest objection and checkable evidence.
4. **Run in parallel where supported.** Follow T3 Code's current capability, delegation and completion rules. Use fresh read-only delegates. Report missing or failed reviews and label partial coverage. Never substitute or simulate a model.

For a patch, ask every reviewer what improves for users, what could go wrong shipping this exact change on its own, whether the benefit justifies the complexity and which important claim remains unproved. Ask for the smallest check that could resolve it.

## Resolve disagreements

Check that reviewers assessed the same version. Verify material claims against sources, code paths, tests or reproductions. When reviewers disagree, state what each predicts and run the smallest permitted check that distinguishes them. In a read-only review leave the checkout and external state untouched. For a trade-off, explain which user priority decides it. Preserve unresolved objections and say what evidence is missing. Never decide by majority vote or chase scores.

## Close the review

Only for authorized changes, the coordinator fixes verified, in-scope problems in one pass and reruns relevant checks. If those fixes changed the patch, use fresh read-only delegates for one recheck of the entire updated patch. Give them the original brief, findings and outstanding objections. Respect the same lineup and delegation limits. Stop after that recheck. Recommend holding if a new or unresolved blocker remains.

Lead with the recommendation and the evidence behind it. Briefly identify who reviewed what, meaningful disagreement, changes made, checks run and remaining risks.
