# Review a report prepared with AI before it leaves the desk

At 08:15 a duty analyst has five minutes left to brief the service desk. A draft says two sources confirmed an outage. The supervisor also wants a public assessment. **What can the analyst actually support, and who can authorize each release?**

This fictional case follows [approved use U-07](../../CTI-AI-1/policy_templates/acceptable_use_policy.md#the-approved-use) and [the three source documents](../../CTI-AI-5/data_provenance/data_provenance_tracker.md#the-three-documents). All times are in Coordinated Universal Time (UTC) on 5 February 2027. The [policy](../../../../policy/AI-Use-Policy.md#4-review-and-release) governs the decisions.

## Decide which review applies

First check whether the intended use is authorized. More review cannot make an unauthorized task permissible. Then apply the highest category the **whole product and its intended use** require.

| Category | Illustrative request | Who checks it |
| --- | --- | --- |
| Editorial | Correct the spelling in an ordinary internal handover without changing meaning. | A person compares the versions, including numbers, names and words such as “may.” Keep the minimum use log and follow normal release rules. Mechanical changes alone need no additional AI notice unless required locally. |
| Standard | Compare two supplier accounts and prepare a routine internal summary. | The analyst checks every point relied on, including what the comparison omitted. The designated release authority approves the exact version and audience. A designated analyst may hold both roles. |
| Consequential | Prepare a public intelligence assessment, even if AI only corrected its layout. | The analyst verifies the assessment. A qualified person independent of the author checks the evidence and competing explanations. The independent reviewer may also authorize release if designated. The author cannot. |

U-07 permits only the middle example. The others illustrate separate decisions. Consequential review also applies when the work assigns responsibility for an incident, identifies a person as a threat, gives strategic warning, or could materially affect rights, safety or finances or lead to disruptive action. Bring in qualified specialists whenever the team cannot check a critical translation, technical claim or handling rule itself.

If spelling changes “North” to “South,” reject the change. If the user wants AI to decide which region is correct, stop and check whether that new task is authorized. It goes beyond Editorial work.

## Work through the request

1. **Check the proposed audience.** Jo Ellis verifies U-07, access, training and settings. The service desk wants to decide whether to mention a warning in its handover. Only the two public texts can enter the comparison tool.
2. **Write down what needs proof.** The draft implies an outage occurred, it affected West and two independent sources observed it. Verify those statements separately. Jo finds the supplier warned only that weekly emails might arrive late. The newsletter cited the same supplier. One East office test cannot resolve what happened in West.
3. **Examine the missing information.** Neither publication gives delivery counts, a cause or an end time. The supplier says sign-in remained available. Jo removes the outage claim and preserves the type of message, region and uncertainty. The [evidence record](../../CTI-AI-5/data_provenance/data_provenance_tracker.md#what-the-evidence-supports) explains each edit.
4. **Hold the public request.** At 08:17 a manager asks to publish an assessment. Jo records the request and refers it to the policy owner. Public release falls outside U-07. Even with authority for that use, the team would need independent review and a release authority other than Jo. A deadline cannot remove those requirements.
5. **Check the exact version.** Ren Idris, the designated release authority, reads the internal note against the original sources, checks the distribution list and confirms the AI notice. The text explains how AI affected the comparison even though Jo rewrote the draft.
6. **Record what actually left.** Ren authorizes the specific version and sends it through the approved channel. A changed text, audience or delivery channel goes back for review before it can be issued. Dev Singh owns the service desk decision about the handover.

## The issued update

> **P-18, version 1 · Internal service desk · 5 February 2027**
>
> Kestrel Post warned in bulletin 41 that weekly digest emails for West subscribers may arrive late. The newsletter repeats that warning. We have no independent confirmation of late delivery. Information cutoff is 08:15 UTC. We will update the desk by 09:00 UTC.
>
> AI helped compare the two public accounts. An analyst checked both texts and wrote this note.

This is the exercise's original version. A later [supplier correction](../../CTI-AI-5/data_provenance/data_provenance_tracker.md#correcting-the-record) changes the affected region.

### What the protected record shows

| Entry | Recorded decision |
| --- | --- |
| Purpose and scope | Case B-12, product P-18, version 1. Service desk handover only. Standard review under U-07. |
| AI contribution | Use L-28 at 08:12. Jo compared A-1 and B-1 using Elm 3.1, settings S-04, instructions version 2. C-1 stayed outside the tool. |
| Verification | Jo compared the original wording and origin of both accounts at 08:16. Jo rejected “confirmed outage” and the count of independent sources. No evidence supported a cause. Independent review was unnecessary for this routine internal note. Jo will check the bulletin again before 09:00. |
| Scope change | Jo held the public assessment request at 08:17. This remains a separate, unauthorized use. |
| Completion | Jo completed the internal version at 08:18. The information cutoff remained 08:15. |
| Release decision | Ren approved version 1 at 08:19 for the internal service desk group, including the notice shown above. |
| Actual issue | Ren sent version 1 at 08:20 through the internal briefing channel. Delivery log D-18 records the group membership at that time. At 08:22 Dev reported a quotation in handover H-6. |
| Later change | Correction K-04 links the superseded version to version 2 and records who received the replacement. |

Use the [product review record](../../../../policy/Implementation-Records.md#product-review-record) for the complete set of fields. The office protects this record under its own retention and access rules.

## When review cannot finish

- **A decisive source is unavailable.** Hold the affected claim. If the team can separately verify a narrow statement about what a publisher reported, consider that statement on its own merits. Avoid implying the underlying event occurred.
- **An independent reviewer is unavailable.** Hold Consequential work. A separate factual update may proceed under Standard review only if it has its own authorization, all necessary checks and no Consequential trigger. Give the recipient the limits of the update and the time of the next one. Removing a sentence while leaving the same recommendation or implication does not change the decision.
- **Two reviewers disagree.** Record their reasoning and the evidence at issue. Seek the relevant specialist or refer the dispute to the release authority. Preserve material differences in a supported assessment. Withhold disputed assertions that cannot be supported.
- **The notice might reveal a protected source.** Use a safe description such as “AI helped organize reporting. An analyst checked the underlying accounts.” If even a general notice is unsafe, hold release unless the governing authority expressly permits a documented exception. Preserve the actual contribution in the protected record.
- **An issued claim may be harmful.** Immediately alert the policy owner, system owner and release authority, stop the affected use and trace recipients and copies. A warning to readers cannot replace correction or withdrawal. Follow [the correction procedure](../../../../policy/AI-Use-Policy.md#5-records-and-corrections).

See [CTI-AI-3](../../../../CTI-AI-3.md) for review duties and [CTI-AI-7](../../../../CTI-AI-7.md) for disclosure.
