# How to improve Bearing

A useful correction shows where two careful readers could reach different decisions. You can report a problem without writing code or publishing an example from your organization.

## Report a problem

Check the [open questions](issues.md) first. If the concern is new, describe it in a [GitHub issue](https://github.com/ClearMountainDigital/bearing/issues). Include four things.

1. **Where you found it.** Link the file and heading or give the step number, such as CTI-AI-3, step 3.6.
2. **The decision.** Describe who is trying to do what and who could be affected. Use invented details.
3. **The problem.** Show the conflicting instructions, unsupported claim, missing check or wording you could not follow.
4. **A way to check the fix.** Say what a reader should do in that situation. For a factual correction include the issuing body, edition, passage and public link.

### Example of a useful report

> A summary says “the office is closed.” The notice says “the office may close.” The reviewer plans to keep the sentence because two newsletters repeat it. The exercise should ask the reviewer to find the original wording, trace both newsletters to their source and correct the claim before release.

## Keep the discussion public and safe

Assume everything on GitHub is public. Leave out actual intelligence, source identities, internal rules, account details, customer information, private communications, sensitive prompts and incident records. Removing a name may still leave a person recognizable. Recreate the problem using fictional material.

If you suspect an exposure at work, stop the affected activity and use your organization's protected reporting channel immediately. A public issue cannot serve as an incident report. For permissions, use the contact in the [license notice](LICENSE.md).

## Propose a change

An issue describing a problem is enough. If you have the necessary rights to submit a change, work on a separate branch and open a draft pull request. A pull request gives reviewers a chance to examine the change before it becomes part of the main project.

- Identify what a reader would do before and after the change. Link the issue if there is one.
- Use the [writing guide](DOCUMENTATION_STANDARDS.md). Update the policy first when the rule changes. Update the relevant numbered procedure, assessment row, forms, examples and glossary together.
- Include one case where the proposed action is allowed and a similar case where the person must stop. Show the expected decisions and what records would prove them.
- Verify factual claims directly. Distinguish an external requirement from a proposed Bearing rule. Explain how AI assisted and which checks a person still needs to perform.
- Run `python3 tools/check_framework.py` from the project directory if Python 3.9 or newer is available. Report any checks you could not run. Someone reviewing a text suggestion can perform the same review manually.

## Review a proposed change

Follow the new instructions without help from the author. Try a different audience, an unavailable source and a correction after someone acts. If the decision changes, identify the sentence that requires it. Flag ambiguous authority, unsupported facts, missing records and any examples that reveal more than necessary.

Record the version reviewed, questions raised, changes made and remaining disagreements. A contributor's own review and automated document checks cannot stand in for independent human review of substantive policy decisions. Recheck affected passages after edits.

## Rights and attribution

The existing project license is [CC BY-NC-ND 4.0](LICENSE.md). By contributing you agree that your contribution will be licensed under those terms. Submit only material you have the right to contribute. Sending a suggestion does not grant permission to publish an adaptation of someone else's work. Resolve questions about distribution, modification or commercial use with the rights holder before sharing.
