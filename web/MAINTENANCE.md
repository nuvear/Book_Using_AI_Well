# Using AI Well | Maintenance and deployment

## Two repositories, one build

The web-preview branch of nuvear/Book_Using_AI_Well contains the reproducible edition under web/. The main branch retains the requirements and both original documents. Sites has its own private deployment repository, including generated assets, the editable units and the site identity. The GitHub branch has no deployment credentials or domain binding. Keep the two repositories aligned by reviewing the source diff before each Sites build. There is no automatic deployment from GitHub.

## Bootstrap from a fresh GitHub checkout

Use Python 3.12, Git and Node 22 or later. From the repository root on macOS or Linux run the following.

```sh
git switch web-preview
cd web
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python import_book.py ../originals
python cover.py
python build.py
python test.py
python lifecycle.py
node --check app.js
node --check labs.js
python -m http.server 8000 --directory dist
```

Open http://localhost:8000/ in a browser. In managed Sites use the native preview with the project directory. Static generation keeps reading available without a runtime service. No external font, analytics service, API key or database is required.

**Only run the importer in a fresh directory.** It verifies both source checksums, then recreates content and data from the Word document, with descriptions from the PDF. Preserve the resulting content, first-edition directory, source register, assets and manifest in your working branch before making edits. The private Sites project already contains these. For everyday work run only the build and tests. Never regenerate the archive from a later edition.

## Editing

- book.json orders units. The chapter files in content use stable Word paragraph IDs, source style s, plain text t and optional trusted formatted html. Keep both text representations synchronised or remove html for plain paragraphs. Keep the IDs on revisions. Add new IDs for new content. Never interpolate untrusted HTML. Compare coverage.json with the baseline before accepting intended differences.
- For a chapter addition insert a new unit before its part reflection, extend chap and the routes in build.py, update paths, cross-link patterns, answer mapping, checks, progress denominator in app.js, and inventory assertions. Update print and release metadata. Preserve old URLs through a static redirect page when moving a route.
- To correct a diagram use a fresh filename under assets, change the img field, width, height, caption and matching caption row. Keep archived image paths intact. Check the caption, alternative text, legibility, credit and figure links at phone and desktop widths. Include an explicit ID alias if the asset filename changes.
- Prompts and code use the same copy component. Match wording and whitespace with the edition, including Appendix D. For changes shared between chapter and library review both passages. Reproduce both scripts from Appendix E with the interpreter, compare stdout and the CSV rows. The migration test intentionally flags divergence from the original tables or figures. Review any new baseline separately.
- Add activities through labs.js and the chapter activity map in build.py. Keep a text fallback and deterministic, keyboard-accessible reset. Serve only static files from dist. Keep notes, drafts and personal inputs out of the index.

## Platform changes

Read the relevant official page. Verify product, app or API, mode, model, region, plan, exact claim, effective period and limitations. Null means unknown. Keep source locator, direct URL and actual access date separate from historical checked dates. Edit a copy of facts.json and sources.json outside the served directory. Increment revision and preserve the old release in Git. Keep the same key. Set status to current only after independent review. Use checked in day abbreviated-month year format, verified and reviewDue in ISO format. Set effective when known. Revise the chapters list only if needed. Run the build to see overdue IDs and use impact.json to inspect the appendix and each dependent chapter. A row can combine several statements from the same source. Split it before applying different scopes, including its table entry. Historical examples, worked numbers, illustrations and printed prose remain pinned.

For an authorised current row the approval field is a SHA-256 fingerprint of the JSON array containing the fact without approval and its source, serialised by Python json.dumps with sort_keys=True and other defaults. See lifecycle.py for a disposable example. This detects edits and does not provide identity authentication. Keep Rajkumar’s written approval of the exact Git revision separately. A change to either object invalidates the fingerprint. Never use rehearsal data as evidence. If a source disappears, retain the dated record and mark it for review. Proposed review intervals are weekly for platform claims, quarterly for applied guidance and six months for foundations. No schedule runs.

## Release procedure

1. Create a branch, review changes with git diff, update the affected book.json dates and release.json, and add an entry in the changes template. Keep external suggestions out of the served build. Use patch releases for corrections, minor for activities or platform revisions and major for restructuring.
2. Build and test from clean source. Compare screenshots, text, code and links. Review keyboard, print, browser matrix, failed sources and historical pins. Save the exact commit and QA record. For corrections collect only the supplied passage, source and proposed wording.
3. In Sites, open the existing private project. Preserve its .openai/hosting.json, stage the reviewed files, run python build.py and tests, then use the Sites source workflow to package dist and save an owner-only preview. Check the root, a chapter deep link, a search and the archive. Do not change the audience before separate author approval.
4. Before a public release confirm hosting, base URL, rights and reader access. Replace preview noindex and robots disallow only in that authorised release. Generate absolute canonical, social and sitemap URLs for the confirmed origin and base. Review the 404 links for that mount. Test anonymous access externally. Tag the approved baseline v1.0.0 and preserve the build, content, source evidence and approval. Record release date separately from the printed edition.
5. Roll back by restoring the previous saved Sites version or building the prior reviewed Git tag in a clean checkout. Re-run the link tests, compare the archive and affected facts, and record the rollback. Never rewrite main or delete original files.

## Roadmap

Keep the README’s L01 table as the interaction specification. The preview adds Chapters 2, 5, 11 and 18. Next prioritise Chapter 4 window budgeting, 8 source dating, 9 ferry evidence and 10 document passages. Follow with 1 definitions, 3 training stages, 6 scoped selection and 7 error diagnosis. Then add 12 diagram checks, 13 ninth-move tests, 14 audio transcripts, 15 obscured fields, 16 instruction duration and 17 approval boundaries. Add a regression fixture and accessible non-interactive explanation for each.

Only after approval, create a review queue for changed provider pages and an edition-specific assistant using published section IDs. Cite the selected edition, abstain on missing evidence and exclude all browser notes. Define privacy, budget, abuse controls and outage behaviour before enabling any external service.
