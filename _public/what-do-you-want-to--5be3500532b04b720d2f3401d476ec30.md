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

Start from the task, follow one branch, and land on the page that answers that question. Every page on the map works without an account, except submission.

**You'll learn**

- Which page answers each common question.
- Which tasks need an account with permission.
- Where to start when the question is about a term rather than a task.

## Five branches cover finding, understanding, judging, downloading and submitting

Each box on the right is a page. Click a box to open the page.

```{mermaid}
%%{init: {"themeVariables": {"fontSize": "14px", "fontFamily": "IBM Plex Sans, sans-serif"}}}%%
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

## The same routes as a table

| Task | Question | Page | Account |
|---|---|---|---|
| Find data | I have a {term}`PDB ID`, such as 7C24 | [](find-entry-by-pdb-id.md) | Not needed |
| Find data | I have a protein name or a sequence | [](find-entry-by-pdb-id.md), section on {term}`sequence similarity <sequence similarity match>` | Not needed |
| Understand a record | What does this term or field mean? | [](dictionary.md) | Not needed |
| Understand a record | How do {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>` fit together? | [](data-organization.md) | Not needed |
| Understand a record | Which software and inputs produced this model? | [](provenance.md) | Not needed |
| Judge models | Can these two scores be compared? | [](compare-fairly.md) | Not needed |
| Judge models | What does {term}`RSCC` say about a residue or a conformation? | [](what-rscc-means.md) | Not needed |
| Get files | Download files and verify each {term}`checksum` | [](download-and-checksum.md) | Not needed |
| Contribute | Upload models | [](submit-a-manifest.md) | Account with permission |
| Contribute | Is a method or {term}`model type` in scope? | [](scope.md) | Not needed |

## Questions about words start at the terms page

A question about what a word means, such as "{term}`ensemble`" or "{term}`heterogeneity`", starts at [](terms.md). The terms page explains which published dictionary defines each word, and [](dictionary.md) gives every definition. Every linked term on every page also shows the definition on hover.

## Read more: purpose and capabilities

- What the registry is for: [](purpose.md)
- The six operations and the page for each: [](what-you-can-do.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, 2026-12-10.
