# Appendix D · Primary references for AI use in intelligence

Center for Cyber Intelligence · Bearing 2.0.0-draft.1 · 21 December 2026

These are the public texts used in the [control comparisons](../examples/framework_mappings.md). Start with the question you need to answer. Check the issuing body's scope, date and amendments before relying on a passage. An organization adopting the [AI Use Policy](../policy/AI-Use-Policy.md) must establish which laws, contracts, agency instructions and handling rules apply to its work.

## Analytic standards

**How should an analyst defend a judgment?** The U.S. Office of the Director of National Intelligence (ODNI) publishes Intelligence Community Directives (ICDs) for the U.S. Intelligence Community. [ICD 203, Analytic Standards](https://archive.dni.gov/files/documents/ICD/ICD-203.pdf), signed 2 January 2015, as amended, sets out its scope in §C. It excludes purely law enforcement information. For mixed material, it covers the intelligence-related portion.

Read §§D.5–6 for personal information, objectivity, independence, timeliness and use of relevant sources. Section D.6.e(2) distinguishes how likely an event is from how strong the basis for that judgment is. When a model scores a match highly, the analyst still needs to explain the evidence and its weaknesses. For recurring briefs, §D.6.e(7) addresses changes in judgment and significant differences of view.

The UK [Professional Head of Intelligence Assessment Common Analytical Standards](https://www.gov.uk/government/publications/phia-common-analytical-standards/phia-common-analytical-standards), 24 March 2025, provide a second perspective. Read “Auditable” and “Rigorous” for recording methods, contradictory evidence and competing explanations. A reviewer can use a protected, fully referenced copy even when the recipient receives a shorter brief.

## Source traceability

**Which evidence supports this statement?** [ICD 206, Sourcing Requirements for Disseminated Analytic Products](https://archive.dni.gov/files/documents/ICD/ICD-206.pdf), signed 22 January 2015 and amended 18 December 2025, addresses which products it covers (§C), how to identify key sources (§D) and how to make sources retrievable (§F.1.d). An authorized reviewer should be able to recover the source behind a judgment even when the distributed version omits some details.

The amendment directs analysts to [Intelligence Community Standard 206-01](https://archive.dni.gov/files/documents/ICD/ICS-206-01.pdf), 18 December 2025, for public information, commercially available information and open source intelligence. Section D and appendices A–C address references, the sources behind other sources and identifying details. For example, trace a story found through an aggregation service to the publisher and identify whose observations the publisher used.

Check §C of each document separately. The standard excludes certain products primarily for current intelligence or warning. Bearing still calls for a protected evidence trail for an AI-assisted alert. Use the applicable organization’s citation and handling rules for the delivered version.

## AI accountability and notice

**Who is responsible, and who needs to know?** The public text of [ICD 505, Artificial Intelligence](https://archive.dni.gov/files/documents/ICD/ICD-505-Artificial-Intelligence.pdf), signed 17 January 2025, as amended, has specific exclusions in §C. Sections D.3–5 address oversight, accountability, evaluation and risk. Section D.7 covers handling and traceability.

Section D.6, page 8, places responsibility on personnel and provides for recipients to be informed when Intelligence Community AI produced or substantially influenced the data they receive. It recognizes constraints involving operations, protection of sources and methods, or security. A watermark is one example. Under Bearing, use a safe general notice if details are sensitive. If notice is impossible, hold release unless the governing authority explicitly permits an exception and the decision is documented.

**Check current instructions.** ICD 505 cites National Security Memorandum 25. On 5 June 2026, [National Security Presidential Memorandum 11](https://www.whitehouse.gov/presidential-actions/2026/06/national-security-presidential-memorandum-nspm-11/) §3(e)–(f) rescinded and replaced that memorandum and associated guidance and directed agencies to update their policies. The [archived ODNI index](https://archive.dni.gov/index.php/who-we-are/organizations/policy-capabilities/ps/ps-related-menus/ps-related-links/policy-division/intelligence-community-directives) also flags a policy review. These public records alone cannot establish which implementing instructions govern a particular mission today. Confirm them with the responsible agency before relying on the directive.

## AI risk management

**How can a team test a proposed use?** The U.S. National Institute of Standards and Technology (NIST) publishes the voluntary [AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), NIST AI 100-1, January 2023. Section 5, tables 1–4, contains the numbered practices used in the comparisons. GOVERN assigns responsibility, MAP describes use and impact, MEASURE checks performance and MANAGE addresses decisions and response. The numbers in this guide refer to that edition.

For systems that generate content, the [Generative Artificial Intelligence Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), NIST AI 600-1, July 2024, describes confidently presented errors in §2.2. Suggested action MS-2.5-003 addresses checking sources and citations before deployment and during monitoring. Bearing separately requires analysts to verify each claim they rely on in a product.

## Access and audit records

**Can the system act outside its assignment?** [NIST Special Publication 800-53, Revision 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), September 2020 with December 2020 updates, is a catalog of security and privacy controls. AC-6 addresses limiting access to what each user or process needs. AU-9 addresses protection of audit information and logging tools. Compare the actual permissions of the AI service with those of the analyst and release authority. Consult the [publication record and later releases](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) for the edition your organization uses.

## Checking a reference before adoption

Record the applicable text, issuing body, edition, exact section, affected tasks and reviewer in the [adoption record](../policy/Implementation-Records.md#adoption-record) or its supporting material. If the current authority is unclear, refer the issue to the policy owner and the appropriate legal, security, privacy or records contact. Keep the affected use on hold until resolved. Review the comparison again when a source or the task changes.
