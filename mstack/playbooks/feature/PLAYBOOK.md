# Feature

1. Inspect affected behavior, callers, ownership, and the user experience. Use [how](../explanation/PLAYBOOK.md#how) for unfamiliar subsystems. Read [Model the domain](../../principles/model-the-domain.md), [Experience first](../../principles/experience-first.md), and [Minimize reader load](../../principles/minimize-reader-load.md).
2. Follow [planning](../planning/PLAYBOOK.md), or locate the approval for an existing sketch/spec.
3. Name deliverables, dependency order, and validation.
4. Before adding types, modules, or layers, check what existing code can be reused and what dead code within scope can be deleted. Implement the smallest complete behavior. Keep a concise account of assumptions and resolve material deviations before changing the agreed design.
5. [Finish delivery](../finish-delivery/PLAYBOOK.md).

Done means accepted behavior is implemented, cleaned up, verified, published to the intended PR, and required CI is verified green. Report remaining gaps as incomplete, not as follow-up polish that hides an unmet requirement.
