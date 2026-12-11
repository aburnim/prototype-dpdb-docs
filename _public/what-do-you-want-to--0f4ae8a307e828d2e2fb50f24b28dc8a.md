---
title: Each question leads to one page
short_title: What do you want to do?
options:
  audiences: [all]
  tier: 3
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

Start from your task, find your question, and open the page. Only uploading {term}`models <model>` needs an account.

## The diagram covers the most common questions

Each purple box on the right is a page. Click a box to open the page.

```{mermaid}
%%{init: {"flowchart": {"rankSpacing": 22, "nodeSpacing": 18, "padding": 8, "wrappingWidth": 120}}}%%
flowchart LR
  Q(["What do you want to do?"])

  Q --> F["Find data"]
  Q --> U["Understand a record"]
  Q --> J["Judge models"]
  Q --> D["Get files"]
  Q --> S["Contribute"]

  F --> F1["I have a PDB ID"] --> P1["Find an entry by PDB ID"]
  F --> F2["I have a protein name<br/>or a sequence"] --> P1

  U --> U1["What does this term<br/>or field mean?"] --> P2["Dictionary"]
  U --> U2["How do entries, models<br/>and files fit together?"] --> P3["Data organization"]
  U --> U3["Which software and inputs<br/>produced this model?"] --> P4["Provenance"]

  J --> J1["Can these two scores<br/>be compared?"] --> P5["Compare fairly"]
  J --> J2["What does RSCC say about<br/>a residue or a conformation?"] --> P6["What RSCC means"]

  D --> D1["Download files and<br/>verify each checksum"] --> P7["Download and checksum"]

  S --> S1["Upload models<br/>(account with permission)"] --> P8["Submit a manifest"]
  S --> S2["Is a method or model<br/>type in scope?"] --> P9["Scope"]

  click P1 "/docs/find-entry-by-pdb-id"
  click P2 "/docs/dictionary"
  click P3 "/docs/data-organization"
  click P4 "/docs/provenance"
  click P5 "/docs/compare-fairly"
  click P6 "/docs/what-rscc-means"
  click P7 "/docs/download-and-checksum"
  click P8 "/docs/submit-a-manifest"
  click P9 "/docs/scope"

  classDef page fill:#f1edfd,stroke:#663be4,color:#1a1e2a
  classDef branch fill:#ffffff,stroke:#d0d2e0,color:#1a1e2a
  classDef start fill:#eaebf4,stroke:#1a1e2a,stroke-width:2px,color:#1a1e2a
  class P1,P2,P3,P4,P5,P6,P7,P8,P9 page
  class F,U,J,D,S,F1,F2,U1,U2,U3,J1,J2,D1,S1,S2 branch
  class Q start
```

## The table lists every question and page

| Task | Question | Page |
|---|---|---|
| Find data | I have a {term}`PDB ID`, such as 7C24 | [Find an entry by PDB ID](find-entry-by-pdb-id.md) |
| Find data | I have a protein name or a sequence | [Find an entry by PDB ID](find-entry-by-pdb-id.md) |
| Understand a record | What does this term or field mean? | [Dictionary](dictionary.md) |
| Understand a record | Where do the definitions come from? | [Terms](terms.md) |
| Understand a record | How do {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>` fit together? | [Data organization](data-organization.md) |
| Understand a record | Which software and inputs produced this model? | [Provenance](provenance.md) |
| Judge models | Can these two scores be compared? | [Compare fairly](compare-fairly.md) |
| Judge models | What does {term}`RSCC` say about a residue or a conformation? | [What RSCC means](what-rscc-means.md) |
| Judge models | Does the density support this conformation? | [Walkthrough: an alternate conformation](walkthrough-alternate-conformation.md) |
| Get files | How do I download files and verify each {term}`checksum`? | [Download and checksum](download-and-checksum.md) |
| Use the website | What does this button or panel do? | [Interface guide](interface-guide.md) |
| Use the website | How does the 3D viewer work? | [Heterogeneity viewer](heterogeneity-viewer.md) |
| Use the API | How do I build a table of scores in Python? | [Tutorial: PDB ID to compared metrics](tutorial-pdb-to-metrics.md) |
| Use the API | Which is best here: the website, the shell, Python or a bulk download? | [Tutorial: one question, four routes](tutorial-four-routes.md) |
| Contribute | How do I upload models? (account with permission) | [Submit a manifest](submit-a-manifest.md) |
| Contribute | Is a method or {term}`model type` in scope? | [Scope](scope.md) |

## Hover over any linked word to see the definition

The first use of each term in a section is a link. Hover to read the definition, or click to open the [dictionary](dictionary.md).

## Read more: purpose and capabilities

- What the registry is for: [Purpose](purpose.md)
- The six operations and the page for each: [What you can do](what-you-can-do.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, 2026-12-10.
