# Writing and checking Bearing guidance

Write for the person who must make a decision during a shift. Name that person, say what to check, describe when to stop and show what a colleague could inspect afterward.

## Give each rule a home

| If you are changing | Write the decision here | Check these other places |
| --- | --- | --- |
| Scope, permission, review, accountability or a prohibition | [AI Use Policy](policy/AI-Use-Policy.md) | Affected control, forms, glossary, examples, checklist and README |
| How to carry out a policy rule | The relevant [numbered control](README.md#the-seven-controls) | Matching check, records, exceptions and worked examples |
| What to record or inspect | [Record forms](policy/Implementation-Records.md) or [assessment checklist](appendices/appendix_b_assessment_checklist.md) | Control step and one completed fictional example |
| A term or a worked explanation | [Glossary](appendices/appendix_a_glossary.md), [white paper](Whitepaper.md) or [examples](examples/README.md) | Actual rule, use in the examples, reader understanding |
| An outside publication | [Source guide](appendices/appendix_d_resources.md) and [comparisons](examples/framework_mappings.md) | Exact passage, applicability, amendments, limits and link |

The policy sets the rules within this framework. Controls explain how to meet them. A form, example, checklist, old draft or diagram must never add a hidden exception. When two passages conflict, fix the rule at its source and follow it through the related documents. Hold any affected decision that remains unclear.

## Write in plain language

Use “must” for a requirement, “may” for a permitted choice and “for example” for one way to meet a rule. Explain specialized words where a reader first needs them. Keep names, time zones and role titles consistent. Describe what a person can observe.

| Wording to improve | Wording a reader can act on |
| --- | --- |
| Validate outputs for reliability. | Open each cited passage. Check that it supports the exact words in the brief, including the date and any expression of doubt. |
| Ensure human oversight. | A second qualified person reads the underlying evidence, tests another explanation and records a decision before the public assessment goes out. |
| Monitor for drift. | Repeat the same cases after a change and compare which facts the tool missed. Investigate any decline against the limits set before testing. |
| Preserve provenance. | Keep a reference to the version of the original that the analyst read. Record the passage and who checked it. |

Use Markdown with one top-level title per file. Use descriptive headings, relative links within the repository, meaningful image descriptions and tables only where the same questions apply across rows. No reader should need a color, icon, external badge or view counter to learn a rule or its status.

## Structure a control

Keep the existing file path and CTI-AI number. Use these section headings in this order.

| Heading | Required content |
| --- | --- |
| Rule | The actor, required outcome and scope. Check it against the policy. |
| Why it matters | A recognizable decision and what could go wrong. |
| How to apply it | Numbered steps such as **3.1** with an action, accountable person, decision point and response when the check fails. |
| What to keep | Protected evidence, owner and links to the relevant records. |
| How to check it | What a reviewer can inspect or repeat. Include a failure case. |
| Worked example | Fictional evidence, decision, reason, limits and next step. |
| Related guidance | Relative links to the controlling policy, supporting records and related procedures. |

Use consecutive step numbers within each control and give each step exactly one matching checklist row with an observable test, expected evidence and consequence of failure. Keep identifiers stable. If a step must move, document the old and new locations and update every dependent link.

## Check facts and examples

1. Open the primary source. Record the exact edition, section, date, scope and relevant exclusions. Check whether later instructions changed it. If the text is unavailable, state the limit and remove any reliance on the unsupported claim.
2. Identify who set each threshold or schedule. Do not turn an exercise's sample size, deadline or success rate into an outside requirement.
3. Use invented names, records and examples. Check each calculation, quotation and translation. Track event, publication, retrieval, information cutoff, approval and distribution times separately.
4. Verify both directions. Start at a judgment and find the supporting record. Start with a changed source and find the affected versions and audiences. Include material the system missed.
5. Explain the part played by AI and the limits of any review. Never label a live test, approval, certification or independent review complete without evidence.

## Check a revision

The [change history](CHANGELOG.md) identifies the working edition. A date on a historical source or fictional example is separate from the edition date. Give working drafts a visible draft label. Keep previous editions identifiable through the repository history. Do not relabel illustrative material as an adopted policy.

Run `python3 tools/check_framework.py` from the repository root with Python 3.9 or later. It checks the structure and internal references without contacting external sites. Review the rendered README and tables, open the outside references, try the examples and ask another person to follow the instructions. Record unresolved questions in [the decision log](issues.md).
