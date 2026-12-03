# Core 04 source map

Core 04 restores the original Section 5 explanation and worked code from `cs1090a_sec05.ipynb`.
Original files, previous core revisions, patient rows, and saved folds remain unchanged.
The JSON map binds every retained cell to its original text hash and records a diff for every change.

The four displayed figures are the original bootstrap forest, the original full correlation heatmap, the retained three-panel PCA recap, and the original ridge directional multipliers.
The PCA plot keeps cell ID `cd417a52` and its core03 source verbatim.

| Source | Mode | Cells |
| --- | --- | ---: |
| cs1090a_sec05.ipynb | adapted | 9 |
| protocol | protocol | 15 |
| cs1090a_sec05.ipynb | exact | 47 |
| notebooks/section05_common_core_03.ipynb | exact | 5 |

## Changes required to run the excerpt

- The original raw-data loader and split are retained. New checks bind them to the frozen CSV, patient order, data hashes, and saved validation folds.
- The OLS fit now passes raw predictors into its scaling pipeline. The original fit passed already standardized predictors through that scaler again.
- The original 3,000-draw bootstrap helper is unchanged. Its coefficients use the standard deviation of each resample. A short note distinguishes this statistic from fixed-development-SD coefficients used in later investigations.
- The interval table is unchanged but follows its helper. A small bridge defines its missing names and the standard-error column mentioned by the original prose.
- Correlation and VIF prose retain their wording; only rounded numbers change to match the saved development rows.
- The ridge prose specifies shrinkage along principal directions and makes centering an algebraic convention. The response is not silently replaced by a centered target.
- Ridge tuning searches the whole original pipeline within each saved fold. It keeps the original alpha grid and selects by mean fold R², matching the original criterion. The tuning minimum is not presented as a performance estimate.
- The lasso objective uses the scikit-learn normalization that matches the original alpha of two.
- A compatibility view reuses the original fitted scaler and regression object under the core03 step names. It checks identical predictions. The original modeling helpers remain available.
- Project-root discovery checks the current directory and every parent. This supports notebooks staged in nested project folders.

## Cell-level record

Cell positions below use one-based numbering.

| Core cell | ID | Original cell | Mode | Reason |
| ---: | --- | --- | --- | --- |
| 1 | 9c02c2a8 | cs1090a_sec05.ipynb:2 | adapted | Title excerpt: omit only the embedded logo before the original title. |
| 2 | c04-opening | New protocol | protocol | opening |
| 3 | 787211b5 | cs1090a_sec05.ipynb:5 | exact | Retained original cell verbatim. |
| 4 | c3262dfc | cs1090a_sec05.ipynb:9 | exact | Retained original cell verbatim. |
| 5 | f9111d9b | cs1090a_sec05.ipynb:10 | exact | Retained original cell verbatim. |
| 6 | c04-protocol | New protocol | protocol | protocol |
| 7 | 017c9171 | cs1090a_sec05.ipynb:11 | exact | Retained original cell verbatim. |
| 8 | b5cfc0ce | cs1090a_sec05.ipynb:12 | exact | Retained original cell verbatim. |
| 9 | 08450ca2 | cs1090a_sec05.ipynb:14 | exact | Retained original cell verbatim. |
| 10 | bcb9b7f8-b4d1-4197-a18b-fd9c8189ea92 | cs1090a_sec05.ipynb:15 | exact | Retained original cell verbatim. |
| 11 | 09693f03-0c3b-4b19-8eff-d7b051811950 | cs1090a_sec05.ipynb:18 | exact | Retained original cell verbatim. |
| 12 | 3e2b79a9 | cs1090a_sec05.ipynb:19 | adapted | Replace obsolete test-scoring comment; preserve original split code and row order. |
| 13 | c04-input-check | New protocol | protocol | input-check |
| 14 | e7469ae3 | cs1090a_sec05.ipynb:20 | exact | Retained original cell verbatim. |
| 15 | c377da85 | cs1090a_sec05.ipynb:36 | exact | Retained original cell verbatim. |
| 16 | 8c9d73e0-d19f-4533-be6c-4f8e0021a54e | cs1090a_sec05.ipynb:21 | exact | Retained original cell verbatim. |
| 17 | bcf93bde-6cc4-48ec-bfe8-499829af4378 | cs1090a_sec05.ipynb:23 | exact | Retained original cell verbatim. |
| 18 | e71d8d67 | cs1090a_sec05.ipynb:37 | exact | Retained original cell verbatim. |
| 19 | 9ee1fa1b | cs1090a_sec05.ipynb:25 | exact | Retained original cell verbatim. |
| 20 | 10cae8a1 | cs1090a_sec05.ipynb:26 | adapted | Pass raw predictors to the original scaling pipeline; remove the second standardization. |
| 21 | ea585fc3 | cs1090a_sec05.ipynb:28 | exact | Retained original cell verbatim. |
| 22 | 31bebdec | cs1090a_sec05.ipynb:29 | exact | Retained original cell verbatim. |
| 23 | 8b8c2719 | cs1090a_sec05.ipynb:33 | exact | Retained original cell verbatim. |
| 24 | 8a43fc99 | cs1090a_sec05.ipynb:31 | exact | Retained original cell verbatim. |
| 25 | c04-conditional-note | New protocol | protocol | conditional-note |
| 26 | ad8c3e11 | cs1090a_sec05.ipynb:38 | exact | Retained original cell verbatim. |
| 27 | d2372417 | cs1090a_sec05.ipynb:39 | exact | Retained original cell verbatim. |
| 28 | c04-bootstrap-units | New protocol | protocol | bootstrap-units |
| 29 | 46ae7422-c2e4-4b20-bb13-ce1cb036ed3d | cs1090a_sec05.ipynb:42 | exact | Retained original cell verbatim. |
| 30 | c04-bootstrap-aliases | New protocol | protocol | bootstrap-aliases |
| 31 | ddf65bf3-6563-4e02-a215-f72ae1fc94e0 | cs1090a_sec05.ipynb:41 | exact | Move the unchanged original interval code after its bootstrap helper and name bridge. |
| 32 | 14a31edf | cs1090a_sec05.ipynb:46 | exact | Retained original cell verbatim. |
| 33 | c04-bootstrap-caution | New protocol | protocol | bootstrap-caution |
| 34 | 84fd82f4-44cc-4e38-88cc-317847345866 | cs1090a_sec05.ipynb:49 | exact | Retained original cell verbatim. |
| 35 | 2fb28f6d | cs1090a_sec05.ipynb:54 | exact | Retained original cell verbatim. |
| 36 | 2147cd7c | cs1090a_sec05.ipynb:55 | exact | Retained original cell verbatim. |
| 37 | d44e73df | cs1090a_sec05.ipynb:56 | exact | Retained original cell verbatim. |
| 38 | 69f64128 | cs1090a_sec05.ipynb:57 | exact | Retained original cell verbatim. |
| 39 | 89047381 | cs1090a_sec05.ipynb:58 | adapted | Update the correlation to the value on the unchanged saved development rows (0.902165...). |
| 40 | 827b7d18-659e-41f8-9b02-b28dec010325 | cs1090a_sec05.ipynb:62 | exact | Retained original cell verbatim. |
| 41 | c04-vif-units | New protocol | protocol | vif-units |
| 42 | 75696844 | cs1090a_sec05.ipynb:63 | exact | Retained original cell verbatim. |
| 43 | 3495d1fc | cs1090a_sec05.ipynb:64 | adapted | Update only rounded VIF numbers for the saved development rows; leave the original explanation intact. |
| 44 | f17e2f04 | cs1090a_sec05.ipynb:71 | exact | Retained original cell verbatim. |
| 45 | 640b72da-2586-4ab6-9501-a9b2fd4efc01 | cs1090a_sec05.ipynb:70 | exact | Retained original cell verbatim. |
| 46 | 18a8ad91 | cs1090a_sec05.ipynb:72 | exact | Retained original cell verbatim. |
| 47 | 6f7f2391-3b9d-4f9a-91e1-3f20bbadca48 | cs1090a_sec05.ipynb:73 | exact | Retained original cell verbatim. |
| 48 | cb304580-ea96-4d3a-99ec-2c9a8e60ad43 | cs1090a_sec05.ipynb:76 | exact | Retained original cell verbatim. |
| 49 | c04-api-bridge | New protocol | protocol | api-bridge |
| 50 | 004469c8 | notebooks/section05_common_core_03.ipynb:11 | exact | Retain the requested all-ten-predictor PCA recap from core03 verbatim. |
| 51 | cd417a52 | notebooks/section05_common_core_03.ipynb:12 | exact | Retain the existing three-panel plot verbatim, including cell id cd417a52. |
| 52 | ad1413cf | notebooks/section05_common_core_03.ipynb:13 | exact | Retain the existing PCA spread interpretation verbatim. |
| 53 | c04-svd-pca-convention | New protocol | protocol | svd-pca-convention |
| 54 | 00400bc9 | cs1090a_sec05.ipynb:89 | exact | Retained original cell verbatim. |
| 55 | e70d9894-454d-4402-b7d7-ffeeb7773511 | cs1090a_sec05.ipynb:90 | adapted | Correct shrinkage to principal-direction coefficients; clarify centering is for the derivation while sklearn fits an unpenalized intercept. |
| 56 | a5114d40-2085-46fe-927a-eb7f5b484819 | cs1090a_sec05.ipynb:91 | exact | Retained original cell verbatim. |
| 57 | 0c1d8c38 | cs1090a_sec05.ipynb:94 | exact | Retained original cell verbatim. |
| 58 | 8e01ce5e | cs1090a_sec05.ipynb:95 | exact | Retained original cell verbatim. |
| 59 | c04-fold-check | New protocol | protocol | fold-check |
| 60 | 96433c2b | cs1090a_sec05.ipynb:97 | adapted | Match the repaired whole-pipeline search and explicitly name the score. |
| 61 | 81b17004 | cs1090a_sec05.ipynb:98 | exact | Retained original cell verbatim. |
| 62 | cd93f9a1 | cs1090a_sec05.ipynb:100 | adapted | Replace internal RidgeCV after global scaling with GridSearchCV around the original full pipeline. Keep the same alpha grid and five folds; select by mean fold R² (the original RidgeCV criterion). |
| 63 | c04-tuning-scope | New protocol | protocol | tuning-scope |
| 64 | ee7689ea | cs1090a_sec05.ipynb:102 | exact | Retained original cell verbatim. |
| 65 | 20cfb2d5 | cs1090a_sec05.ipynb:103 | exact | Retained original cell verbatim. |
| 66 | 28b724a2 | notebooks/section05_common_core_03.ipynb:15 | exact | Retain the existing fold-score definitions and training-only preprocessing guidance. |
| 67 | ef7d8639 | notebooks/section05_common_core_03.ipynb:16 | exact | Retain the checked shared OLS validation table and compatibility variables. |
| 68 | 3cc336e2 | cs1090a_sec05.ipynb:110 | exact | Retained original cell verbatim. |
| 69 | 5e3214f4 | cs1090a_sec05.ipynb:111 | adapted | Use sklearn Lasso normalization SSE/(2n) + alpha*L1 so the formula matches the original alpha=2 code. |
| 70 | d3a04c42 | cs1090a_sec05.ipynb:112 | exact | Retained original cell verbatim. |
| 71 | 78c8df79 | cs1090a_sec05.ipynb:113 | exact | Retained original cell verbatim. |
| 72 | 111e6c2a | cs1090a_sec05.ipynb:114 | exact | Retained original cell verbatim. |
| 73 | c04-lasso-scope | New protocol | protocol | lasso-scope |
| 74 | 82ff66ad-d8db-4097-acf3-9449285cc0da | cs1090a_sec05.ipynb:143 | exact | Retained original cell verbatim. |
| 75 | c04-followons | New protocol | protocol | followons |
| 76 | c04-receipt | New protocol | protocol | receipt |

## Deliberate omissions

The excerpt leaves test scoring, incomplete historical attempts, coefficient paths, and full follow-on investigations out of the common start.
It also omits the two-column example and passages that equate predictor variance with predictive usefulness.
The JSON map lists the relevant source cell numbers and reasons.
No companion-notebook material is needed.
