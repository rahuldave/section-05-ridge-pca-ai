"""Separate the original reduced-design penalty follow-ons from T1's OLS study."""

from typing import Any

from .t1 import build as build_original_appendix


def build(
    excerpt: Any,  # Source collector with the previous combined T1 provenance.
) -> None:
    """Keep the original penalty cells without rerunning the coefficient bootstrap."""
    build_original_appendix(excerpt)
    combined = list(excerpt.cells)
    numbers = {145, 95, 98, 100, 103, 120, 121, *range(155, 167)}
    selected = [cell for cell in combined
                if cell.metadata.section05_source.get("original_cell") in numbers]
    comparison = [cell for cell in combined if (
        cell.cell_type == "markdown" and cell.source.startswith("## Added decision check:"))
        or (cell.cell_type == "code" and "source_t1_models =" in cell.source)]
    final = comparison[-1]
    final.source = final.source[:final.source.index("display(Markdown(")] + r'''display(Markdown(f"""## Decision: changed penalties did not make the reduced design predict best

Under the stated lowest-mean-outer-RMSE rule, carry **{source_t1_choice['Design'].lower()} {source_t1_choice['Method']}** forward provisionally, at **{source_t1_choice['Mean outer RMSE']:.3f}** points. The table compares all six design/method combinations on the same saved outer patients. A smaller selected penalty did not itself establish a prediction advantage for the reduced design.

Full ridge selected alpha **{ridge_alpha_full:.3f}**, giving its weakest direction a multiplier of **{shrink_full[-1]:.3f}**. Reduced ridge selected **{ridge_alpha_reduced:.3f}**, with weakest-direction multiplier **{shrink_reduced[-1]:.3f}**. The designs have different numbers of columns and different rotated bases; these are their respective thinnest directions, not one identical PC before and after deletion.

Full lasso at alpha **{lasso_alpha_full:.3f}** sets **S2 to zero** while keeping S1. Reduced lasso at alpha **{lasso_alpha_reduced:.3f}** keeps **both S1 and S2**, with slopes **{lasso_reduced_coefs['s1']:.2f}** and **{lasso_reduced_coefs['s2']:.2f}** per development SD. The conditional comparison and selected representation both changed. These zeros are not evidence of absent population effects.

Freeze the recorded recipe before the reserved-test assessment. The five training sets overlap, the grids are finite, and these development margins leave uncertainty about future ranking.

**Central concepts:** changing controls changes the geometry and conditional question; penalty strength and lasso zeros belong to the whole design; compare matched omitted-patient predictions before choosing a procedure.
"""))
'''
    opening = excerpt.addition("markdown", """## T7. What changes when ridge and lasso lose three serum controls?

Keep the same development patients and compare the original ten predictors with the design that drops S4, S5, and S6. The original appendix asks how that change affects geometry, selected penalties, and zero coefficients. The final matched outer comparison asks which complete predictive procedure to carry forward.

This branch runs directly from the shared core. It fits no T1 coefficient bootstrap and no full VIF table.""")
    setup = excerpt.addition("code", """# Added dependencies for the standalone original penalty follow-ons.
from sklearn.base import clone
from sklearn.linear_model import Lasso, Ridge
from sklearn.model_selection import GridSearchCV, KFold
from IPython.display import Markdown
ols_coefs_full = coefficients(ols, FULL)
""")
    excerpt.cells = [opening, setup] + selected + comparison
