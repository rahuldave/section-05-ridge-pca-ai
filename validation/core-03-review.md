# Review of common core revision 03

Revision 03 passes this narrow integration review.
Its source SHA256 is `e5330f5b3e998f700c9293fcf7a4ec17a43a7bbe56c6242251aaea74ba005e24`.
The [build receipt](../outputs/section05_common_core_03.receipt.json) binds the source, executed notebook, HTML, data, study design, and lock.

The seven code cells are exactly equal to revision 02.
Only Markdown cells 2 and 17 change their source text.
The software introduction now describes the existing team notebooks, and the hypothesis section now points to the conditional OLS reference on the same patients.
The notebook metadata correctly identifies revision 03.

The executed source matches the canonical notebook, all seven code cells completed, and both figures are embedded.
The current numerical proof is bound to the revision 03 source hash and retains the OLS, five-fold, and PCA checks.
All eighteen topic source notebooks have the same 20-cell common prefix.
All six reference source, executed-notebook, and HTML hashes match the refreshed [reference receipt](references-01.json).

The four public revision 02 artifacts are unchanged against the initial public commit `9ea9097`.
The original notebooks, environment files, and data also retain their saved hashes.
The private revision 02 numerical-check file was overwritten during the first integration check, so its original bytes are not claimed as preserved.
Current numerical proofs now use `work/core-r3/`.

The README, continuation note, and topic page agree with the current real-data-only scope and pass the prose checker with no hard problems.
The stale AI-status sentence and overlong continuation paragraph were corrected.
This review checks only the common prefix in the AI and student notebooks; it does not certify their dialogues or topic content.
No AI or student notebook was edited during this review.
