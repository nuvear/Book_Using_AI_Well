# Using AI Well

**How AI assistants work, what they can do, and how to check their work**  
Rajkumar Rajagobalan · First edition dated 15 December 2026

This repository holds the requirements for a living HTML edition. The guiding principle is “Give AI a clear task, provide the right context, use the appropriate tools, and check what matters.”

## Start here

1. [Product and reading experience](#product-and-reading-experience) defines the launch scope, reader journeys and design.
2. [Migration inventory](#migration-inventory) identifies the source editions, page anchors, chapter counts and editorial checks.
3. [Publishing and maintenance](#publishing-and-maintenance) defines how to change a fact once, preserve historical examples and release revisions.
4. [Interactive learning roadmap](#interactive-learning-roadmap) specifies an activity for every chapter and future automation.
5. [Acceptance tests](#acceptance-tests) defines what to demonstrate before launch.

## Prompt for the next Sites session

> Use Sites to build a working preview of the HTML edition of *Using AI Well* from https://github.com/nuvear/Book_Using_AI_Well. Read all five specifications in README.md first. Use the original Word manuscript for content and the PDF for visual comparison. Read both from the originals/ directory in this repository and verify their checksums against the Migration inventory. If inaccessible, request the missing originals and continue independent work. Implement the launch requirements across the entire book, including navigation, search, resources, central platform facts and revision history. Use the existing artwork and complete text. Verify the migration against the inventory and run the acceptance tests. Return the preview, coverage report, test results, remaining editorial decisions and update instructions. Keep the work in preview until I approve publication. Leave roadmap features for later unless I request them.

## Scope and decisions

- This is a specification handoff. The original [Word manuscript](originals/Using_AI_Well_First_Edition_1.docx) and [PDF proof](originals/Using_AI_Well_First_Edition_1.pdf) are preserved in this repository.
- The public reading experience should work without sign-in or a PDF download. A separate downloadable edition is optional.
- Target address proposed by the author’s project discussion: https://www.rajagobalan.com/using-ai-well/ . Confirm hosting and path before connecting a domain.
- Requirements marked **Launch** define the proposed first public release. **Later** items are separately testable enhancements. **Editorial decisions** require the author’s judgement and can be deferred by preserving the original text.
- Keep the approved originals unchanged. Keep private correspondence, credentials and reader data out of this public repository.

© 2026 Rajkumar Rajagobalan. All rights reserved. Retain individual third-party notices with their assets.

## Product and reading experience

**Launch · R01 — Purpose.** Publish a free, English-language, HTML-first textbook that readers can start, search, cite, revisit and print without an account, payment, application install or AI subscription. Support independent learners, professionals checking a task, educators sharing a section and an author maintaining the work alone. Preserve the author's British English, examples, evidence and teaching sequence. A reader should be able to find the ferry example, check the source and return to the chapter without losing their place.

**R02 — Landing page.** Lead with the actual title, subtitle, author, first-edition date, current revision and the book’s four-part principle. Show a short audience statement, the no-programming prerequisite with optional code exercises, Start reading, Browse contents, Search and, where available, Continue reading. Show six parts in order with expandable chapter titles and descriptions. Surface the checklist, prompts and latest changes directly. Link About this book, author, sources, rights, privacy and corrections. Use supplied author material only. Keep the cover’s navy field, six coloured symbols and restrained accent line. Avoid a marketing carousel, unrelated imagery or a compulsory tour.

**R03 — Reading routes.** Full reading follows the preface, six part introductions and their chapters, reflection pages and reference material. Offer optional shortcuts with a linked ordered list and the next suggested chapter. Always retain full-book navigation.

| Route | Chapters |
|---|---|
| Beginner | 1–5, 8, 18 |
| Working professional | 5–11, 16–18 |
| Business leader | 1, 3, 6, 7, 9, 17, 18 |

**R04 — Stable addresses.** Use a configurable base path. Each address must open directly on refresh and support browser back and forward. Give figures, checks, exercises, answers, terms, prompts, references and headings permanent IDs. Provide heading permalinks, Share or Copy link, a manual fallback and redirects for renamed URLs. Avoid title-dependent identifiers. Example paths relative to the book root:

| Page | Example |
|---|---|
| Home, contents, introduction, author | `/`, `/contents/`, `/about/`, `/author/` |
| Part, chapter, reflection | `/parts/03/`, `/chapters/09/#fig-9-4`, `/parts/03/notes/` |
| Appendix, answer | `/appendices/platform-facts/`, `/appendices/answers/#ch09-ex01` |
| Resource shortcuts | `/prompts/`, `/glossary/`, `/checklist/`, `/mind-maps/`, `/practice/` |
| Maintenance | `/changes/`, `/corrections/`, `/privacy/`, `/editions/1.0.0/` |

Use canonical destinations for shortcuts to avoid duplicate indexing. An unknown route offers search, contents and home.

**R05 — Reading layout.** Desktop has a collapsible book tree on the left, the article in the centre and an “On this page” outline on the right. Mark current part, chapter and section. Keep outline and tree independently usable for long chapters. Collapse the right outline first on tablets. On phones use a single column with separate accessible Contents and On this page controls. Closing a drawer restores focus and position. Sticky navigation must leave anchor headings visible. Show breadcrumbs, part and chapter number, title, estimated reading time derived from text, edition, dates, changes, related material and named previous/next destinations across part boundaries.

**R06 — Visual system.** Start around 18 px body text, 1.6 line spacing and 65–75 characters per line. Allow resizing. Use navy headings and blue, purple, green, orange, teal and red part accents in source order. Retain meaningful panel icons and text labels. Distinguish examples, checks and reflections consistently. Keep prose uncluttered. Offer system, light and dark themes and adjustable text size. Preserve artwork colours on a suitable backing. Support Korean text, currency, equations, superscripts and exact code whitespace. Print CSS removes controls, expands relevant content, keeps captions with figures, repeats table headings and prints title, revision and source URL.

**R07 — Search.** Index published body text, headings, captions, glossary, prompts, platform rows and reference titles locally. Prioritise exact titles and terms. Include part, chapter, section, an excerpt and a direct link. Offer content-type filtering, clear and escape, keyboard selection and an actionable empty state. Exclude reader entries, drafts and archived duplicates. Never send queries to a model. Contents must remain usable if the index fails.

**R08 — Personal reading state.** Resume at the last section. Let readers bookmark multiple sections, list and remove saved items, mark chapters complete or incomplete and see completion out of 18. Scrolling alone does not signify completion. Store stable IDs, preferences and progress on this browser only. Explain limits on shared devices and after clearing storage. Offer a confirmed reset. With storage denied, retain the reading experience, use temporary state and inform the reader. Reflections support private typing, copying, local text export and clearing. Default to session-only notes with explicit opt-in for durable saving. No reflection text in URLs, logs, analytics or feedback.

**R09 — Resources.**

- Render glossary definitions alphabetically with term links and chapter references. Show prompts by purpose and chapter with the exact prompt, expected inputs, verification step and source. Reuse the same prompt block in chapter and library. Copy only prompt text and preserve line breaks. Provide selection when clipboard access fails.
- Keep worked examples in place. Let readers reveal each answer separately or jump to Appendix E and back. Preserve open-ended answers. Provide complete, printable part reflections instead of blank writing lines.
- Offer six zoomable mind maps, high-resolution images, accessible text outlines and links to the relevant chapters. Reproduce all 17 checks, four questions and two habits from Chapter 18 as accessible text with individual toggles, reset, print and links. Offer a standalone checklist.
- Provide verified practice files tied to instructions and expected results, including both Python scripts, the four-row CSV and permitted fictional examples. Label file format and size. Never require execution of reader code on a server.
- Provide a correction link with chapter, section and version prefilled. Use an approved contact channel or offer a copyable report template with a link to the public repository’s issue page if enabled. Warn that public reports are visible to others. Never claim submission without confirmation.

**R10 — Accessibility and delivery.** Target WCAG 2.2 AA. Include skip navigation, semantic landmarks, one article H1, logical headings, labelled controls, visible focus, keyboard operation, sufficient contrast, reduced motion, meaningful alternatives, transcripts and labelled scroll regions for wide tables. Support 320 CSS px width and 200% text resizing without clipping. Use native links, HTML text and accessible data tables. Preserve core reading, references and navigation if enhancements fail. Load relevant assets on demand, reserve image dimensions, optimise diagrams without blurring labels and defer search and widgets. Target LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1 at the 75th percentile when field data exist. Report lab results separately.

**R11 — Discoverability and privacy.** Provide unique page titles, descriptions, canonical URLs, social previews, Book and Chapter structured metadata, a sitemap and appropriate robots rules. Exclude previews and unpublished drafts from indexing. Keep preview access restricted where available. Self-host essential assets. No trackers, remote fonts, advertising or newsletter gates by default. Later analytics require approval and a privacy disclosure. Limit metrics to aggregate chapter usage, resource actions and navigation. Exclude personal entries and raw search queries.

## Migration inventory

**Launch · M01 — Inputs.** Use the DOCX for selectable text, tables, original illustration assets and unwrapped code. Use the 245-page PDF for order, hierarchy, figure comparison, cover, copyright and pagination checks. The checksums identify the reviewed files. If a later edition is supplied, rerun the inventory and record the differences. Preserve originals separately. Never reconstruct chapters from this outline.

- `Using_AI_Well_First_Edition_1.docx` · SHA-256 `76493d39a950549fe41d127298b692e48a20bce64588b051bb6ba2cb57c9e4ac`
- `Using_AI_Well_First_Edition_1.pdf` · SHA-256 `e4e52694ed70426eb9f4eaf8871dbe8eb8b65812b2db3b59bc4a7be85e4da9e8`

| Source section | PDF start | H2 | H3 | Figures | Code-style blocks | Tables |
|---|---:|---:|---:|---:|---:|---:|
| Preface · About this book | 5 | 3 | 0 | 0 | 0 | 0 |
| Chapter 1 · What AI is, and where today’s assistants fit | 8 | 10 | 6 | 4 | 0 | 2 |
| Chapter 2 · Inside a language model: tokens and prediction | 16 | 10 | 6 | 4 | 0 | 0 |
| Chapter 3 · How a model is made, and what it knows | 23 | 10 | 6 | 4 | 0 | 0 |
| Chapter 4 · The context window: what the model can see | 31 | 10 | 5 | 4 | 0 | 0 |
| Chapter 5 · Asking well | 38 | 10 | 6 | 4 | 0 | 0 |
| My notes on Part I | 46 | 0 | 0 | 0 | 0 | 0 |
| Chapter 6 · Choosing a provider, plan and model | 48 | 10 | 6 | 5 | 0 | 2 |
| Chapter 7 · Thinking models: when more reasoning helps | 58 | 10 | 6 | 5 | 1 | 1 |
| My notes on Part II | 67 | 0 | 0 | 0 | 0 | 0 |
| Chapter 8 · Web search: when the answer can go stale | 69 | 10 | 7 | 5 | 1 | 0 |
| Chapter 9 · Deep research: from a lookup to a decision | 78 | 10 | 7 | 5 | 1 | 0 |
| Chapter 10 · Reading documents | 88 | 10 | 7 | 5 | 3 | 1 |
| My notes on Part III | 97 | 0 | 0 | 0 | 0 | 0 |
| Chapter 11 · Calculations and data: ask for the run | 99 | 10 | 10 | 5 | 4 | 1 |
| Chapter 12 · Interactive outputs: small apps and diagrams | 110 | 10 | 6 | 5 | 4 | 1 |
| Chapter 13 · Coding agents: accept a change on evidence | 119 | 10 | 6 | 5 | 3 | 1 |
| My notes on Part IV | 128 | 0 | 0 | 0 | 0 | 0 |
| Chapter 14 · Voice: checking what it heard | 130 | 10 | 5 | 5 | 1 | 0 |
| Chapter 15 · Images and video: read before you interpret | 138 | 10 | 6 | 5 | 3 | 0 |
| Chapter 16 · Memory, instructions and reusable assistants | 146 | 10 | 7 | 5 | 1 | 2 |
| My notes on Part V | 155 | 0 | 0 | 0 | 0 | 0 |
| Chapter 17 · Workflows and agents: delegate with a stopping point | 157 | 10 | 7 | 5 | 1 | 0 |
| Chapter 18 · Checking AI output: one checklist for the whole book | 169 | 10 | 5 | 4 | 0 | 0 |
| My notes on Part VI | 178 | 0 | 0 | 0 | 0 | 0 |
| Appendix A · Platform facts, mid-December 2026 | 180 | 6 | 0 | 0 | 0 | 5 |
| Appendix B · Under the hood: how machine learning trains | 192 | 8 | 14 | 9 | 0 | 2 |
| Appendix C · Glossary | 202 | 0 | 20 | 0 | 0 | 0 |
| Appendix D · Prompt library | 209 | 13 | 0 | 0 | 17 | 0 |
| Appendix E · Exercises and answers | 217 | 19 | 2 | 0 | 4 | 0 |
| Appendix F · Sources and further reading | 227 | 9 | 0 | 0 | 2 | 0 |
| Appendix H · Mind maps | 233 | 13 | 0 | 6 | 0 | 0 |

H2 and H3 are Word paragraph styles. Figures count caption paragraphs and exclude decorative icons. Code-style blocks include prompts, outputs and other verbatim material. Inspect each before deciding how to render it.

**M02 — Front matter and dividers.** Include cover, copyright, trademarks, independence and professional advice disclaimers, examples policy, figure credits, contents and chapter key from pages 1–4. Retain the Lucide and Feather licence texts in Appendix F. Preserve part introductions and the reference index.

| PDF page | Part | Chapters |
|---|---|---|
| 7 | I · How AI assistants work | 1–5 |
| 47 | II · Choosing and directing the assistant | 6–7 |
| 68 | III · Getting the facts right | 8–10 |
| 98 | IV · Making things with AI | 11–13 |
| 129 | V · Beyond text | 14–16 |
| 156 | VI · Putting it together | 17–18 |
| 179 | Reference | A–F and H |

**M03 — Conversion.** Build a repeatable importer or document a reproducible conversion. Extract headings, paragraphs, lists, tables and illustrations in document order including relationships and inline formatting. Save one editable content unit per chapter or appendix. Remove running page furniture. Replace print references with named links and retain source page metadata. Preserve every learning objective, idea in brief, explanation, worked example, exercise, common mistake, check, reflection, change note and source. Preserve fictional and illustrative labels, local times, currencies, dates, quotations and attribution. Keep links between recurring examples across chapters.

**M04 — Reconciliation.** Produce a machine-readable manifest with source location, element ID, type, destination URL, asset or text checksum, status and reason for any change. Check 99 captioned figures, 18 tables, 46 code-style paragraphs and all six reflections against source. Compare normalised article text with source by section. Account for deliberate merges, repeated prompts, transformed writing lines and approved edits individually. Review all 99 figures for legibility and caption pairing. Use accessible HTML descriptions for information-rich diagrams. No full-page screenshots, abbreviated chapters, invented results or placeholder sources.

**M05 — Editorial decisions for Rajkumar.** Track separately from mechanical conversion. Preserve original wording in the archive. Submit proposed changes for approval in a reviewable diff.

| Location | Treatment |
|---|---|
| pp. 4, 179, 233 | Source skips G. Keep H and semantic mind-map URLs unless the author chooses renumbering or supplies Appendix G. Update every reference if approved. |
| Front matter | Propose a personal preface, approved author bio and photo, a clear acknowledgement of Andrej Karpathy’s talk, the author’s contributions and an accurate AI-assistance disclosure. Do not invent personal testimony. |
| p. 5 | Link directly to the chapter layout key at the end of the contents. |
| p. 8 | Qualify the claim that all behaviour follows from training examples. Include tools, instructions and system design. |
| pp. 82, 87 | Show both Sindo clause numbering schemes with dated provenance beside the example. Preserve the historical schedule. |
| pp. 138–143, 147 | Explain how memory, project files and instructions can affect a fresh chat. Recommend an isolated test where supported. |
| pp. 170–171 | Distinguish visible chat from supplied context, possible assumptions from inevitable guessing, and tool evidence from generated explanation. |
| pp. 180–191, 227–232 | Resolve official source URLs and record actual verification dates. Flag unresolved claims. |
| pp. 223–226 | Use the Word blocks for executable files. PDF line breaks introduced syntax errors. |
| Optional Appendix G | Decision, Reason, Control, Evidence applied to the Batam decision. Include only after author review of the new text. |

## Publishing and maintenance

**Launch · P01 — Architecture.** Use a Sites-compatible implementation with pre-rendered or server-rendered semantic HTML and small browser enhancements. Prefer editable Markdown or MDX, typed structured data and reusable templates. Astro with Starlight, React components, TypeScript, SVG, Pagefind and Plotly or D3 are candidate tools when supported. An equivalent Sites stack is acceptable. Document any substitution. Keep content exportable independently of the renderer. No paid model API, database or account system is needed to read the book. Use one canonical build and release path. GitHub Actions and external hosting are alternatives if later selected.

**P02 — Content model.** Maintain a version-controlled book manifest for ordering, aliases and identities. Suggested structure relative to the selected site project:

| Path | Contract |
|---|---|
| `content/book.*` | Title, subtitle, author, locale, edition, dates, rights, route base, parts, chapter order and reading paths |
| `content/chapters/` and `content/appendices/` | Stable ID, part, order, slug, title, summary, source pages, first publication, last substantive update, last verified date, status, revision, section IDs, related IDs and body |
| `data/facts/` | One record per scoped product claim with revisions and source references |
| `data/sources/` | Source ID, organisation or author, title, direct URL or bibliographic locator, publication and access dates, relevant section and evidence note |
| `data/resources/` | Prompts, terms, checks, exercises, answers, files and maps with source IDs, chapter references and links both ways |
| `assets/` | Stable asset IDs, originals where authorised, display variants, alt text, caption, credit and usage rights |
| `releases/` | Version, date, affected IDs, change summary, evidence, approval record, immutable source revision and rollback target |

**P03 — Change a fact once.** Use the same approved record to render the live Appendix A, chapter callouts, comparisons and any future selector. Generate the reverse list of affected pages from references. Separate provider, product, app versus API, plan, region, model, mode and effective period. An unknown entitlement must remain unknown. Distinguish an absent statement from a denied capability. Historical examples pin a revision. Never silently replace the values used in a dated calculation, exercise or archived edition.

Illustrative schema fixture for development only:

```json
{
  "id": "example.chat.search",
  "revision": 2,
  "scope": {"provider":"Example","product":"Chat","surface":"web","plan":"Basic","region":"SG"},
  "claim": "Search is available with a usage limit.",
  "effectiveFrom": null,
  "effectiveTo": null,
  "checkedOn": "2026-12-12",
  "reviewDue": "2026-12-19",
  "sourceIds": ["example-help-search"],
  "previousRevision": 1,
  "status": "draft"
}
```

Validate required fields, unique IDs, dates, scope conflicts and resolved references. For current claims require a checked source, evidence locator and approval. Display checked date, scope and official link near the claim. Mark overdue records visibly and show a verification reminder. If an official page disappears, retain the dated record and flag its status. Never infer a new check date from a build. Filter Appendix A by provider, topic and plan. Allow readers to distinguish the edition snapshot from subsequent changes.

**P04 — Author workflow.**

1. Review dynamic facts weekly and on announcements, applied guidance monthly or quarterly, foundational explanations every six months. Provide a command or report listing overdue records and their dependants. These are proposed cadences. No schedule is activated by this specification.
2. Open the primary source, record scope and effective date separately from access date, preserve an evidence note, draft a new revision and inspect affected prose, diagrams, exercises and references.
3. Run schema, link, migration, code, accessibility and visual checks. Show a preview diff with previous and proposed text, rationale and affected pages. Keep drafts out of public HTML, static files, client bundles and search.
4. Rajkumar approves the publication revision. Record approval against that revision, invalidate it if content changes, tag the release and deploy the approved build. Keep publication credentials outside the browser bundle and repository.
5. Smoke-test direct links, current values and archives. Restore the last known good build on failure. Document the correction and retain history.

**P05 — Editions.** Use 1.0.0 for the approved first web baseline, patches for corrections, minor releases for new examples, platform updates or activities and major releases for restructuring. Show book edition, web revision, first publication, changed date, verified date and estimated reading time separately. Do not backdate web deployment. Provide a readable change log by release and chapter, permanent citations to archived versions and a link back to latest. At minimum preserve the first-edition snapshot and reproducible release tags. Confirm the domain before changing DNS or canonical metadata.

**P06 — Operations handoff.** Deliver a maintainer guide with project layout, prerequisites, exact install/build/test/preview commands or equivalent Sites steps, adding a chapter, replacing a figure, updating one claim, generating the impact report, approving a release, restoring a backup and handling corrections. Test the guide from a clean checkout. Record where the site code lives and how it relates to this requirements repository. Keep an export of the content and release manifest. If enabled later, generate a print PDF from the same content, verify links, fonts and scripts and label its revision. Optional offline reading must expose the cached date, refresh and clear controls.

## Interactive learning roadmap

**Later · L01.** Preserve the complete original lesson and exercises at launch. Add these enhancements progressively. Begin with Chapters 5, 11 and 18. Each activity needs concise instructions, labelled controls, keyboard use, feedback explaining the result, reset, an equivalent text example and a link back to the lesson. Keep examples local and deterministic where possible. Label simulations, state assumptions, never collect private inputs and never imply that a simulation queried a live service.

| Chapter | Reader action | Observable result |
|---|---|---|
| 1 | Explore AI, machine learning, deep learning and generative AI | Reveal definitions and examples, including where the simplified diagram has limits. |
| 2 | Change text or a probability distribution | Show token boundaries for a named encoding or a labelled illustration. Normalised probabilities sum to one within rounding. |
| 3 | Step through model training | Distinguish examples, prediction, loss, parameter updates, post-training and evaluation on unseen inputs. |
| 4 | Add messages, files and output allowance to a simulated window | Show capacity and overflow, including system overhead. Explain why actual apps may summarise or retrieve. |
| 5 | Fill Context, Role, Ask, Format and Tone | Preview and copy an editable prompt. Flag a missing task and allow optional fields to remain empty. |
| 6 | Select task, constraints and available tools | Explain recommendations using scoped, dated facts. Return insufficient evidence when necessary. |
| 7 | Diagnose a failed answer | Select among more reasoning, obtaining a missing fact and testing a proposed fix. Explain the choice. |
| 8 | Compare source dates and claims | Distinguish publication, effective and access dates and identify the supporting passage. |
| 9 | Compare historical ferry rows | Distinguish check-in, cancellation risk, gate closure and departure. Flag unconfirmed seats. |
| 10 | Select evidence in a document | Highlight the supporting passage and surrounding qualification with a source link. |
| 11 | Vary growth rules and chart scale | Update table and chart together. Default results match the manuscript. Distinguish missing values from zero and projections from forecasts. |
| 12 | Use the nail-maker example and inspect a diagram | Check the arithmetic and arrow direction independently of working controls. |
| 13 | Replay a ninth-move win | Demonstrate why checking victory before declaring a draw matters. Include a genuine draw and restart. |
| 14 | Compare supplied audio and transcripts | Reveal time or gate discrepancies against the verified transcript. No microphone required. |
| 15 | Compare clear and obscured notices | Score unreadable separately from absent and incorrect. Prevent answer leakage before the first attempt. |
| 16 | Sort instructions by intended duration | Explain chat, memory, custom instructions, project and reusable assistant. Include a held-back test. |
| 17 | Walk through a simulated travel brief | Record evidence, flag instructions in retrieved content and stop for explicit approval. Provide reject and revise. No external transaction. |
| 18 | Apply the launch checklist to a case | Suggest relevant checks by claim type, capture missing evidence temporarily and print the result. |

**L02 — Editorial automation.** Later, configurable monitoring may detect official changes. Research verifies evidence, impact analysis lists affected IDs, editing proposes a diff, consistency review finds contradictions, QA records test outcomes and publishing uses only the exact approved revision. Deduplicate alerts, record source failures and route conflicting evidence to the author. An unapproved proposal cannot modify the public edition.

**L03 — Optional book assistant.** Retrieve only authorised published passages from the selected edition, cite section anchors and distinguish current from historical facts. Abstain when evidence is missing. Keep private notes and drafts outside retrieval. Define provider, privacy, cost limit and abuse controls before enabling. A service outage must leave reading and search usable.

## Acceptance tests

**Launch · A01.** Build a representative preview using the cover and Chapters 5, 9, 11 and 18, then complete the entire book. A sample is an intermediate review milestone. Supply the preview URL, deployed revision, coverage manifest, test evidence, deviations and maintainer guide. Record pass, fail or untested with the actual result and device for each test. Never mark a proposed check as executed.

| ID | Test | Pass condition |
|---|---|---|
| T01 · M01–04 | Compare the source inventory and rendered content | Six parts, 18 complete chapters, six part notes, seven supplied appendices, all 99 captioned figures, 18 tables and 46 code-style blocks accounted for. Every omission or transformation is explained. |
| T02 · R01–05 | Start anonymously, take each recommended route, cross parts, share a figure and refresh a deep link | Correct destination and heading remain visible. Previous, next, return and browser navigation work under the configured base path. |
| T03 · R06, R10 | Check widths 320, 390, 768, 1024 and 1440 px, 200% text, both themes and print | No clipped text or global horizontal scroll. Diagrams zoom, tables remain labelled, colours and captions remain legible. Test desktop Chrome, Safari and Firefox, iOS Safari and Android Chrome where available. |
| T04 · R07 | Search for CRAFT, 21:50, context window and a nonsense term | Relevant deep links and excerpts for real queries, helpful empty state for nonsense. No draft or private text appears. |
| T05 · R08 | Bookmark two sections, complete one chapter, reload, resume, remove one bookmark, export notes, clear state and repeat with storage blocked | Progress is 1/18 before reset. Durable notes require opt-in. The reader sees storage limits and a warning before clearing. Reading continues without storage. |
| T06 · R09 | Copy a multiline prompt, deny clipboard, reveal one answer and return, toggle checklist items and print | Exact prompt only, manual fallback, correct paired answer and preserved location, all checks present and individually resettable or collectively clearable. |
| T07 · M05 | Download scripts and CSV from the preview and run both with Python 3 | Chapter 7 exposes the unequal expense swap and S$720 total. Chapter 11 gives 121,932,631,112,635,269, four input rows, three reported valuations, a blank 2015 value and US$3.06 trillion versus US$55.43 trillion. |
| T08 · M03 | Review Figure 9.4, Chapter 15 and Korean text in Chapter 16 | Four historical event times remain distinct (20:50, 21:05, 21:35, 21:50). Covered information stays covered. Korean characters survive display and copying. |
| T09 · P01–03 | In a test build edit one shared fact, mark it overdue and try an invalid source ID | All live consumers update, pinned examples and archived pages stay fixed, overdue warning appears and bad references fail validation. |
| T10 · P04–06 | Preview a draft, approve a test revision, change it and restore the previous version in staging | Draft stays private, changed content requires new approval, history identifies the revision and rollback restores working links and facts. |
| T11 · R10 | Run automated accessibility checks and manually navigate by keyboard and a screen reader | No unresolved serious or critical findings. Skip link, focus return, menus, headings, figures, instructions and status announcements work without a mouse. |
| T12 · R10–11 | Test a cold mobile load, disabled scripts, unavailable search and a broken URL | Readable article and navigation, performance report, useful recovery, correct canonical and metadata, no unneeded third-party calls. |
| T13 · R09, M05 | Crawl links and submit a mock correction without sending it | Zero broken internal anchors, missing assets or orphan answers. Record external redirects and failures for review. Report contains page and version without private notes. |
| T14 · L01–03 | For each enabled extension exercise success, invalid input, reset and failure | Expected outcome in the roadmap is demonstrated with a usable fallback. Unbuilt features have no dead controls. |

**Release decision.** Resolve missing content, broken core journeys, exposed private data, material factual errors and failed reproducibility checks before launch. Report any untested environments, accessibility gaps and open editorial choices to Rajkumar. Review release scope and obtain approval before publishing. Keep a dated record of the outcome.
