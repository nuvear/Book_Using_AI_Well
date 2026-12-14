# Author review

The review workspace is for the existing owner-only Sites preview. Always confirm the audience before including drafts. A normal reader build removes the dashboard directory and home link. Before changing the audience, deploy and inspect a normal reader build. Never make a private preview bundle public. This is build separation. There is no per-page authentication inside the static site.

The working copy of proposals.md is kept in the private Sites checkout. For a new private workspace, copy the approved review source file Editorial-Review.md to review/proposals.md. Do not commit proposals, exported decisions or author notes to the public repository. Run the following from the web root.

    AUTHOR_PREVIEW=1 python build.py
    node --check review/review.js
    python review/test_review.py
    python test.py

The review test ends with a private build. For reader-only distribution run python build.py again without AUTHOR_PREVIEW. Serve dist using Sites. The private dashboard is at review/. The reader, search index and first edition archive receive no proposed passages.

The queue is derived from the six proposal sections, nine amendment rows, 65 platform records, source register and chapter impact map. A changed record gets a new fingerprint. Old decisions appear in history and the new record returns to Pending. Editing proposed wording or evidence reopens the decision. Review notes remain editable. The review count includes rejected and revision-requested items. Approving a platform claim requires an HTTPS source, date and evidence. Review evidence manually.

Use a single tab. Browser-local storage is tied to the site origin and profile. Changes on another device do not sync automatically. Export a JSON backup before clearing storage or switching devices. Restore replaces local decisions after confirmation. The readable export is for discussion only. Both files can contain private notes.

A review decision is an editorial instruction, not a signed deployment authorisation. Before merging any exported items, compare version hashes with the queue and confirm the exact wording, source, approval and dependencies with the author. Apply accepted edits in a new branch, review Appendix G and numbering together and follow MAINTENANCE.md. No review state is submitted to GitHub or to a server.
The optional private review/comparisons.json maps revised item IDs to earlier wording and reader links. Keep this file beside proposals.md in the private checkout only.
