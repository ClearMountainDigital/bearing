# CTI-AI-2 Ethical use and protection of people

*Bearing · 2.0.0-draft.1 · 21 December 2026 · Center for Cyber Intelligence*

## Rule

Use AI only for an authorized intelligence purpose. Limit the information about people to what that purpose requires. A person’s identity, affiliations, language or appearance cannot substitute for evidence of conduct. An AI score, label or suggestion cannot by itself justify an adverse decision. Stop work that would exceed authority, fabricate evidence or place a person at risk through an unsupported claim.

## Why it matters

An incorrect name match can turn a witness into a suspect. An automatic filter can remove the one report that contradicts the leading explanation. Even when every sentence is accurate, the selection of sources can give a reader a distorted picture. The analyst must examine how people and reports were selected, who was left out and what consequences may follow.

## How to apply it

**2.1** **Establish authority and purpose.** Before processing, write the question in ordinary language. Identify the decision the product will inform, who may receive it and what information about people is necessary. Match the proposed work to the approved use and the underlying authority to collect, examine and share the information. Permission to use a tool cannot expand the intelligence mission.

Ask whether the question can be answered without identifying anyone. If identification is unnecessary, use an event, role, organization or aggregate count instead. If individual identification is necessary, confirm why this person is relevant, what activity falls within scope and who may see the result. Public availability alone does not establish that authority. If a request expands into tracking a person, inferring sensitive traits or linking separate records, stop until the appropriate authority and review requirements are clear. Do not proceed with unauthorized targeting.

**2.2** **Minimize identifying data.** Start with the smallest amount of information that can answer the question. Inspect the proposed input, what the application adds automatically, the draft, attachments and the information a recipient could combine with them. Apply the same test to internal notes and logs.

| What to inspect | How identification can occur | How to reduce exposure when the detail is unnecessary |
| --- | --- | --- |
| Names, usernames, account numbers and contact details | A direct identifier points to one person. | Omit the field or use a case reference whose lookup is separately protected. |
| Role, location, shift and precise time | Only one person may fit the combination. | Broaden the time or location, combine groups or remove one identifying detail. |
| Images, filenames, comments and document history | A visible badge, author field or earlier revision may reveal a source. | Use an authorized working copy, remove the unnecessary material and inspect the final export. |
| Quotations and links | A distinctive phrase or link may identify the author even after the name is removed. | Use an accurate paraphrase when permitted and keep the original source reference in the protected record. |
| Small groups and repeated releases | Comparing two totals can reveal the contribution of a single person. | Check earlier releases, combine categories or withhold the affected count. |

Removing a name does not establish anonymity. Ask what a recipient who knows the workplace or community could infer. If the remaining risk is unclear, seek privacy review before submission or release. Preserve original evidence under its applicable handling rules. Make reductions in a separate authorized copy and document any change that limits interpretation.

**2.3** **Test assumptions about people.** Separate observed conduct from identity, motive and responsibility. Write down what the source establishes directly. Then identify which claims depend on a name match, a translation, a location, an association or an inference. Check each link independently against relevant evidence.

- A shared account, copied display name or repeated surname can connect unrelated people. Check competing explanations before joining records. Leave the identity unresolved if the evidence does not distinguish them.
- A language, nationality, belief, disability, occupation or membership can be irrelevant to the behavior under review. Examine whether a seemingly neutral feature, such as a postcode, is being used as a substitute for a personal trait. Remove unsupported inferences.
- A model may assign a confident label to a witness, reporter or victim. Identify the person’s actual role in the source. Preserve uncertainty where the source is ambiguous.
- A quotation may contain a slur, false allegation or misleading statement. If its existence matters, preserve the authorized original and describe who made the claim. Limit repetition to what the audience needs. A filter must not silently rewrite evidence or remove the context needed to understand it.

Do not manufacture a quotation, source, identity, observation or image to fill a gap. Keep invented examples visibly separate from operational records. Where a generated item is itself under examination, explain what was observed about that item and what remains unverified.

**2.4** **Inspect selection and exclusions.** When AI groups, ranks, translates, filters or summarizes material, compare the result with the original set. Check what was left out as well as what was selected. Use available, authorized information to identify coverage gaps without collecting new personal details merely to run the check.

1. Record what sources, dates and languages were available and which were missing. Preserve a way to revisit the original set.
2. Examine low-ranked, excluded and grouped items for relevant differences. Look for contradictory reports, minority accounts, corrected versions, missing context and repeated copies of the same account.
3. Compare performance across relevant conditions, such as short and long reports or languages represented in the source set. Seek a qualified reader when the meaning of a translation could change the conclusion.
4. Restore omitted evidence, revise the assessment and describe material coverage limits. If the team cannot check the selection well enough to support the claim, narrow or hold it. If the problem repeats or could cause serious harm, stop the affected use and alert the system and policy owners.

A count of reports describes the material examined. A claim about how often something happens in the wider population requires independent support for that inference. Apparent silence in a filtered result cannot establish that no event occurred.

**2.5** **Separate decisions from reporting.** Consider what a reasonable recipient might do with the finding. A report that could identify a person as a threat, materially affect rights, safety or finances, or prompt disruptive action requires Consequential review. Apply the other triggers in [CTI-AI-3](CTI-AI-3.md) as well. A tentative label or an internal audience does not remove the consequence.

Explain the evidence, the plausible alternative explanations and what the information cannot establish. Record foreseeable harm from both an incorrect accusation and an overlooked warning. Obtain qualified specialist review when needed. If a material uncertainty about identity or conduct remains unresolved, withhold the unsupported allegation. A separate decision owner must determine any action under the authority for that decision. The system cannot initiate action or place someone on a list of threats.

**2.6** **Raise concerns and protect evidence.** Protect anyone raising a concern in good faith. Provide a way to reach the named policy owner and appropriate security, privacy, legal or records contact without routing the issue solely through the person whose work is questioned. Use an approved protected channel. Provide the product or use reference, what appears wrong, who could be affected, whether anyone has received it and what has been stopped. Avoid copying sensitive material into an unrestricted ticket.

For a suspected exposure or harmful released error, stop the affected workflow and notify the responsible contacts immediately. Preserve the relevant authorized records and identify any later products that depend on the error. For an ordinary error caught before release, correct it and record the check. Escalate repeated errors and serious failures even when caught early.

The person assigned to resolve the concern records the finding, who was consulted, the decision and why. Route affected products for correction or withdrawal. Confirm the result with the person who raised the issue to the extent permitted. If the workflow was suspended, require correction of the cause, retesting and written reinstatement by the policy owner.

## What to keep

Record the authorized purpose, why identifying detail was necessary, which information was removed or generalized, the checks on identity and selection, relevant alternatives, specialist advice and any unresolved limits. Link to the protected source and product review records. For a complaint or concern, keep the date, decision, action, responsible person and follow-up.

Keep enough information to explain the decision without building a second collection of personal information. An authorized reference to a restricted record may be sufficient. Follow the applicable retention schedule and preservation holds.

## How to check it

| Question for the reviewer | Evidence to inspect | Reason to hold or revise |
| --- | --- | --- |
| Why is this person identifiable? | The question, authority, permitted audience and a reason each identifying detail matters | The same question can be answered without exposing identity. |
| Could these records describe different people? | Original evidence, verified links and plausible alternatives | A name, writing style or model score is the only connection. |
| Could the source selection change the conclusion? | Excluded items, language coverage, missing periods and conflicting accounts | Relevant contradictions disappeared or important material could not be evaluated. |
| Who can correct an unfair finding? | A protected reporting route, named owner and record of decisions | The author is the only person able to receive or resolve the concern. |

## Worked example

*Fictional exercise.* An analyst asks an approved system to group reports of service disruptions. It labels one night-shift employee a possible cause because that employee appears in three reports. An urgent manager asks for the name.

The analyst opens the originals. The employee submitted all three reports as the duty contact. None describes the employee causing a disruption. Two reports describe the same event and the third describes a separate disruption. A fourth, lower-ranked report describes maintenance during the first disruption.

The analyst removes the allegation, flags maintenance as a possible explanation for the first event and counts two distinct disruptions. The draft omits the name and shift because the timing and role together would identify the employee. The analyst records the faulty inference and alerts the owner to check for the same error in prior work. If anyone already received the allegation, the release authority must arrange a prompt correction and trace further distribution. The manager’s request supplies no independent authority to identify or act against the employee.

## Related guidance

- [Policy on authorization and data handling](policy/AI-Use-Policy.md#2-authorization-and-data-handling) and [evidence and judgment](policy/AI-Use-Policy.md#3-evidence-and-judgment)
- [Source handling](CTI-AI-5.md), [human verification](CTI-AI-3.md) and [disclosure and accountability](CTI-AI-7.md)
- [Product review record](policy/Implementation-Records.md#product-review-record), [correction record](policy/Implementation-Records.md#correction-record) and [assessment checklist](appendices/appendix_b_assessment_checklist.md)
