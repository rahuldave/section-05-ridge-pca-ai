# Core 05 source map

Core 05 is the short shared start. It keeps the original data, units, OLS helpers, conditioning example, and patient-bootstrap principle.
The requested PCA recap and the checked five-fold OLS baseline remain. Fitted resampling distributions and specialized models belong to the team branches.
The original files and every earlier core revision remain unchanged.

## Scope and interface

The source has one main heading and peer headings for each part of the shared start.

The figure shows three views of the ten-predictor PCA scores.
The plot keeps cell ID `cd417a52`. Only its scaler lookup changes, from `scale` to the original pipeline name `preprocess`.

The JSON interface lists the exact shared symbols. T1 must supply its own SVD. T3 must supply or remove its ridge comparison.
Data-root discovery checks the current directory and all parents, so nested staging folders use the same frozen inputs.

## Necessary repairs

- The OLS pipeline receives raw predictors. The original cell passed standardized predictors through a second scaler.
- The original split code stays. Its comment now states that test patients are reserved.
- The conditioning discussion points to team investigations rather than a removed Part 2.
- Section headings have meaningful names and share one level.
- The VIF definition stays brief. Its auxiliary fits, table, and derivation belong to T1.
- The numerical build record uses a JSON display payload with a short reading-copy message.
- The closing route points to the excursion guide and includes changed-controls penalty questions without fixing the number of teams.

## Cell record

Cell positions use one-based numbering. The JSON map records text hashes and diffs for each changed source cell.
Some bridge cells join unchanged original code segments. The map records each segment separately.

| Core cell | ID | Source | Mode | Reason |
| ---: | --- | --- | --- | --- |
| 1 | c05-title | New bridge or protocol | bridge | title |
| 2 | 787211b5 | cs1090a_sec05.ipynb:5 | adapted | Add a meaningful peer-level heading; retain the original data paragraph. |
| 3 | f9111d9b | cs1090a_sec05.ipynb:10 | exact | Original cell retained verbatim. |
| 4 | 017c9171 | cs1090a_sec05.ipynb:11 | exact | Original cell retained verbatim. |
| 5 | b5cfc0ce | cs1090a_sec05.ipynb:12 | exact | Original cell retained verbatim. |
| 6 | c05-predictors | cs1090a_sec05.ipynb:14, cs1090a_sec05.ipynb:15, cs1090a_sec05.ipynb:18 | bridge | predictors |
| 7 | c05-split-heading | New bridge or protocol | bridge | split-heading |
| 8 | c05-study-protocol | cs1090a_sec05.ipynb:19 | bridge | study-protocol |
| 9 | c377da85 | cs1090a_sec05.ipynb:36 | adapted | Add a peer-level heading; retain the original standardization explanation. |
| 10 | c05-original-helpers | cs1090a_sec05.ipynb:21, cs1090a_sec05.ipynb:25, cs1090a_sec05.ipynb:28 | bridge | original-helpers |
| 11 | 10cae8a1 | cs1090a_sec05.ipynb:26 | adapted | Use raw predictors as the input to the original scaling pipeline; avoid double standardization. |
| 12 | c05-conditioning-table | cs1090a_sec05.ipynb:29, cs1090a_sec05.ipynb:33 | bridge | conditioning-table |
| 13 | 8a43fc99 | cs1090a_sec05.ipynb:31 | adapted | Repair the historical Part 2 cross-reference for the short shared start. |
| 14 | c05-overlap | cs1090a_sec05.ipynb:62 | bridge | overlap |
| 15 | d2372417 | cs1090a_sec05.ipynb:39 | adapted | Keep the original patient-bootstrap principle; add a short instruction about the repeated procedure and units. No bootstrap fit belongs in the shared core. |
| 16 | 004469c8 | notebooks/section05_common_core_03.ipynb:11 | adapted | Retain the requested recap; make its heading a peer of the other common sections. |
| 17 | cd417a52 | notebooks/section05_common_core_03.ipynb:12 | adapted | Change only the scaler lookup to the original OLS pipeline name. Keep plot id cd417a52 and every plotting line. |
| 18 | c05-branch-interface | New bridge or protocol | bridge | branch-interface |
| 19 | ad1413cf | notebooks/section05_common_core_03.ipynb:13 | adapted | Keep the predictor-spread distinction and name T2 as the owner of PCR/ridge comparisons. |
| 20 | 28b724a2 | notebooks/section05_common_core_03.ipynb:15 | adapted | Retain the checked fold definitions and guidance; remove the old section number. |
| 21 | ef7d8639 | notebooks/section05_common_core_03.ipynb:16 | exact | Keep the same five-fold OLS baseline and actual fitted-scaler checks. |
| 22 | c05-continue | New bridge or protocol | bridge | continue |
| 23 | c05-receipt | New bridge or protocol | bridge | receipt |

## Deliberate exclusions

The common start does not calculate bootstrap intervals, a full VIF table, SVD loadings, ridge or lasso penalties, or coefficient paths.
Those calculations appear in their team investigations. There is no additional dataset or two-predictor example.
No test outcome is used for fitting, tuning, or scoring.
