# Independent review of revision 02 and public repository preparation

Revision 02 passes this review for the requested PCA recap and the current staged public-repository contents.
The review covers the source and saved execution, the numerical checker, preservation, and the staged file snapshot.
It does not perform the commit, create the remote repository, or push.

## PCA content and execution

| Requirement | Evidence and result |
|---|---|
| Existing data and all ten predictors | The recap transforms `X_dev` using the OLS pipeline's development-fitted scaler and fits PCA to all ten resulting columns. No separate S1/S2 fit, synthetic dataset, or test-set fit is used. |
| Requested views | The three panels display PC1/PC2, PC9/PC10, and PC1/PC10 for the same development patients. All ten components remain retained. |
| Comparable axes | Each panel receives the same positive and negative limits on both axes and an equal aspect ratio. I inspected the saved PCA PNG and found readable labels and consistent displayed scales. |
| Interpretation | PC2 is described as having less predictor variance than PC1. The text explicitly separates predictor spread from outcome association and does not claim that high-variance components predict better. |
| Short recap | The inserted explanation recalls a principal direction and score after the PCA class, then interprets the requested views. The broader team experiment remains deferred. |
| Numerical replay | `uv run --locked python scripts/check_core.py` passes. It verifies the PCA variances, explained-variance ratios, orthonormal components, and sign-independent eigenvector alignment against a covariance eigendecomposition of the standardized development matrix. The earlier OLS and five-fold score checks still pass. |
| Saved execution | The notebook and HTML hashes match the build receipt. All seven code cells execute in order with no errors, and both intended figure outputs are embedded. |

The reviewed core source SHA256 is `6f887c8395e1e9e9760956bb0c4fd875e47469d8015b4180cdb0270455b302ee`.
The staged core source, checker, and receipt match the working files reviewed here.

## Preservation

All four revision 01 files match `work/core-r2/preserved-r1.json` exactly.
The five original notebook copies and both original environment files still match their source-manifest hashes.
The data and study-design hashes remain unchanged, and the current checker retains the original preservation checks.
Revision 01 is therefore preserved beside the separate revision 02.

## Public repository preparation

The repository root is the Section 5 folder.
I inspected the 207 staged paths and scanned staged text for private keys, GitHub and API token patterns, AWS access keys, and assigned literal credential values.
No credential values were found by that scan.
No `.venv`, `work`, `.jupyter`, checkpoint, or environment credential file is staged.
The ignore rules exclude the local environment, scratch evidence, notebook checkpoints, and environment files.
There were no unstaged changes at the reviewed snapshot.

The repository includes the intentionally preserved course notebooks, generated reading copies, data snapshots, software lock, and vendored presentation extension.
The staged contents stay within the authorized section-project boundary.
Actual remote visibility and the later commit or push require the parent's separate final observation.

## Prose and remaining limits

I read the new recap and updated documentation against rules 50 to 55 of the nossaifd guide.
The saved prose draft differs only by a blank-line correction in the README.
The explanations preserve their claims and make no unsupported prediction claim from PCA variance.
The prose checker reports no hard problems for the README, continuation note, and extracted core prose.

The saved PCA figure was inspected directly, while whole-HTML browser inspection remains the parent's separate evidence.
The reading estimate still needs a student rehearsal.
Live AI conversations, team notebooks, prompts, solutions, and presentation decks remain outside this revision.
