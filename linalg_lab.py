# ---------------------------------------------------------------------------
# linalg_lab.py - Linear Algebra Operations & Interactive Inspector for FORGUESS
#
# Explicitly implements and visualizes core Linear Algebra concepts for MATH 018 LE2
# and documents every active mathematical equation across Solo, One Word Challenge,
# MoltenTrials Multiplayer, and Forge Vault Gacha (synced to Forguess v15.53):
#   1. Vectors & Vector Operations (dot product, L2 norm, cosine, angle, distance, centroid)
#   2. Matrices & Matrix Operations (matrix-vector product, transpose, Gram matrix G = A^T A)
#   3. Determinants & Inverses (Gaussian elimination determinant, Gauss-Jordan matrix inverse)
#   4. Systems of Linear Equations & Gauss-Jordan Elimination (step-by-step RREF on Normal Equations)
#   5. Eigenvalues, Eigenvectors, SVD & Linear Transformations (Corpus SVD + PCA 2D projection)
#   6. 5-Layer Semantic Heat Calibration & Anti-Exploit Partial-Match Scaling
#   7. Solo Mode, One Word Challenge & Unlimited Streak / Power-Up Scoring
#   8. MoltenTrials Multiplayer (Pass Cap, Per-Category Fuse, Reuse Penalty, Temper) & Gacha Pity
# ---------------------------------------------------------------------------
import html
import math
import time
import numpy as np
try:
    import streamlit as st
    import streamlit.components.v1 as components
except Exception:
    st = None
    components = None

try:
    import forge_data as _forge_data
    _STOP_WORDS = set(_forge_data.STOP_WORDS)
except Exception:
    _STOP_WORDS = {"of", "the", "and", "in", "on", "to", "a", "an", "da", "de"}


FORGE_LAB_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');
.stApp {
  background: radial-gradient(circle at top, #1f1422 0%, #120b0e 65%, #0a0608 100%) !important;
  color: #f4ece6 !important;
}
.block-container {
  max-width: 1180px !important;
  padding: 1.6rem 2rem 3rem !important;
}
header[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], footer, #MainMenu {
  display: none !important;
}
h1, h2, h3 {
  font-family: 'Press Start 2P', 'Courier New', monospace !important;
  letter-spacing: 0.5px;
}
h1 { font-size: 1.45rem !important; color: #00E8FF !important; text-shadow: 3px 3px 0 #091722; }
h2, h3 { font-size: 0.98rem !important; color: #FFB733 !important; margin-top: 0.6rem !important; }
div[data-testid="stVerticalBlockBorderWrapper"] {
  background: rgba(29, 16, 18, 0.92) !important;
  border: 2px solid #593333 !important;
  border-radius: 6px !important;
  box-shadow: 6px 6px 0 rgba(0,0,0,0.45) !important;
}
div[data-testid="stMetric"] {
  background: #1a0f12 !important;
  border: 2px solid #492a2e !important;
  padding: 12px 14px !important;
  border-radius: 4px !important;
}
div[data-testid="stMetricLabel"] { color: #9bb6c2 !important; font-size: 0.78rem !important; }
div[data-testid="stMetricValue"] { color: #00E8FF !important; font-family: 'Courier New', monospace !important; font-weight: 700 !important; }
button[data-baseweb="tab"] {
  font-family: 'Press Start 2P', monospace !important;
  font-size: 0.65rem !important;
  color: #c8b8b0 !important;
  background: #231315 !important;
  border: 2px solid #4a2d2d !important;
  border-radius: 4px !important;
  padding: 8px 12px !important;
  margin-right: 6px !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
  background: #102b35 !important;
  color: #00E8FF !important;
  border-color: #00E8FF !important;
}
div[data-testid="stExpander"] {
  background: #1a0f11 !important;
  border: 2px solid #44272a !important;
  border-radius: 4px !important;
}
pre, code {
  background: #11090b !important;
  color: #ffe8d6 !important;
}
button[kind="primary"] {
  background: #FF7B00 !important;
  color: #fff !important;
  border: 2px solid #000 !important;
  font-family: 'Press Start 2P', monospace !important;
  font-size: 0.72rem !important;
  box-shadow: 4px 4px 0 #000 !important;
}
button[kind="secondary"] {
  background: #2b1518 !important;
  color: #00E8FF !important;
  border: 2px solid #00879F !important;
  font-family: 'Press Start 2P', monospace !important;
  font-size: 0.66rem !important;
}

@media (max-width: 720px) {
  .block-container { padding: 0.9rem 0.85rem 2.2rem !important; }
  h1 { font-size: 1.05rem !important; line-height: 1.45 !important; }
  h2, h3 { font-size: 0.82rem !important; line-height: 1.5 !important; }
  div[data-testid="stMetric"] { padding: 9px 10px !important; }
  div[data-testid="stMetricValue"] { font-size: 1.15rem !important; }
  .stTabs [data-baseweb="tab"] { font-size: 0.56rem !important; padding: 7px 8px !important; }
  .katex-display { overflow-x: auto !important; overflow-y: hidden !important; padding-bottom: 4px; }
}
</style>
"""


# ===========================================================================
# 1. FROM-SCRATCH LINEAR ALGEBRA ALGORITHMS (NumPy-backed, step-traceable)
# ===========================================================================

def _normalize_phrase(text: str) -> str:
    """Match app.py normalize_phrase: lowercase, hyphens -> spaces, strip punctuation."""
    cleaned = "".join(ch if (ch.isalpha() or ch in " -") else " " for ch in (text or "").lower())
    return " ".join(cleaned.replace("-", " ").split())


def get_phrase_vec(engine: dict, text: str):
    """Return L2-normalized 100D float64 vector for a single word or multi-word phrase (up to 4 words), or None."""
    V, w2i = engine["V"], engine["w2i"]
    clean = _normalize_phrase(text)
    if not clean:
        return None
    if clean in w2i:
        return V[w2i[clean]].astype(np.float64)
    toks = clean.split()
    if not toks or len(toks) > 4:
        return None
    alpha_toks = [t for t in toks if t.isalpha()]
    content = [t for t in alpha_toks if t not in _STOP_WORDS] or alpha_toks
    if not content or not all(t in w2i for t in content):
        return None
    if not all((t in w2i or t in _STOP_WORDS) for t in toks):
        return None
    vec = np.sum([V[w2i[t]].astype(np.float64) for t in content], axis=0)
    nrm = float(np.linalg.norm(vec))
    return None if nrm == 0 else (vec / nrm)


def gram_matrix(A: np.ndarray) -> np.ndarray:
    """Compute the symmetric Gram matrix G = A^T A where columns of A are guess vectors."""
    return (A.T @ A).astype(np.float64)


def determinant_via_elimination(M: np.ndarray, tol: float = 1e-12) -> tuple:
    """
    Compute det(M) using Gaussian elimination with partial pivoting.
    Returns (det_value, swaps, upper_triangular_matrix, pivots).
    """
    U = np.array(M, dtype=np.float64, copy=True)
    n = U.shape[0]
    swaps = 0
    for col in range(n):
        pivot_row = col + int(np.argmax(np.abs(U[col:, col])))
        if abs(U[pivot_row, col]) < tol:
            return 0.0, swaps, U, [float(U[i, i]) for i in range(n)]
        if pivot_row != col:
            U[[col, pivot_row]] = U[[pivot_row, col]]
            swaps += 1
        for r in range(col + 1, n):
            factor = U[r, col] / U[col, col]
            U[r, col:] -= factor * U[col, col:]
    pivots = [float(U[i, i]) for i in range(n)]
    det_val = ((-1.0) ** swaps) * float(np.prod(pivots))
    return det_val, swaps, U, pivots


def gauss_jordan_rref(aug: np.ndarray, num_vars: int = None, tol: float = 1e-9) -> tuple:
    """
    Perform full Gauss-Jordan Elimination to Reduced Row Echelon Form (RREF).
    Records every elementary row operation (swap, scale, eliminate) for educational display.
    Returns (rref_matrix, steps, pivot_cols).
    """
    M = np.array(aug, dtype=np.float64, copy=True)
    rows, cols = M.shape
    max_col = cols if num_vars is None else min(cols, num_vars)
    steps = [{"op": "Initial augmented matrix", "matrix": M.copy()}]
    pivot_cols = []
    r = 0

    for c in range(max_col):
        if r >= rows:
            break
        p_row = r + int(np.argmax(np.abs(M[r:, c])))
        if abs(M[p_row, c]) < tol:
            continue

        if p_row != r:
            M[[r, p_row]] = M[[p_row, r]]
            steps.append({"op": f"Swap R{r + 1} <-> R{p_row + 1}", "matrix": M.copy()})

        piv = M[r, c]
        if abs(piv - 1.0) > tol:
            M[r] = M[r] / piv
            steps.append({"op": f"Scale R{r + 1} <- (1 / {piv:.4f}) * R{r + 1}", "matrix": M.copy()})

        for i in range(rows):
            if i != r and abs(M[i, c]) > tol:
                fac = M[i, c]
                M[i] = M[i] - fac * M[r]
                sign = "-" if fac >= 0 else "+"
                steps.append({
                    "op": f"Eliminate R{i + 1} <- R{i + 1} {sign} {abs(fac):.4f} * R{r + 1}",
                    "matrix": M.copy(),
                })

        pivot_cols.append(c)
        r += 1

    M[np.abs(M) < 1e-10] = 0.0
    return M, steps, pivot_cols


def matrix_inverse_gauss_jordan(M: np.ndarray, tol: float = 1e-9):
    """
    Compute M^{-1} via Gauss-Jordan on [M | I] -> [I | M^{-1}].
    Returns (M_inv_or_None, rref_aug, is_invertible).
    """
    n = M.shape[0]
    aug = np.hstack([np.array(M, dtype=np.float64), np.eye(n, dtype=np.float64)])
    rref, _, pivots = gauss_jordan_rref(aug, num_vars=n, tol=tol)
    if len(pivots) < n:
        return None, rref, False
    return rref[:, n:].copy(), rref, True


def solve_normal_equations(A: np.ndarray, target_vec: np.ndarray) -> dict:
    """
    Solve the least-squares Normal Equations: (A^T A) c = A^T v_t
    using Gauss-Jordan Elimination to RREF.
    Finds the orthogonal projection of the target onto span{guess vectors}.
    """
    G = gram_matrix(A)
    rhs = (A.T @ target_vec).reshape(-1, 1)
    aug = np.hstack([G, rhs])
    rref, steps, pivots = gauss_jordan_rref(aug, num_vars=G.shape[0])
    det_g, swaps, upper_u, u_pivots = determinant_via_elimination(G)
    G_inv, _, invertible = matrix_inverse_gauss_jordan(G)

    if invertible:
        coeffs = rref[:, -1].copy()
    else:
        coeffs, *_ = np.linalg.lstsq(G, rhs.ravel(), rcond=None)

    proj = A @ coeffs
    residual = target_vec - proj
    res_norm = float(np.linalg.norm(residual))
    proj_norm = float(np.linalg.norm(proj))
    t_norm = float(np.linalg.norm(target_vec))
    proj_cos = 0.0 if (proj_norm == 0 or t_norm == 0) else float(np.dot(proj, target_vec) / (proj_norm * t_norm))
    ortho_check = float(np.linalg.norm(A.T @ residual))

    return {
        "G": G,
        "rhs": rhs.ravel(),
        "aug": aug,
        "rref": rref,
        "steps": steps,
        "pivots": pivots,
        "det": det_g,
        "swaps": swaps,
        "U": upper_u,
        "u_pivots": u_pivots,
        "G_inv": G_inv,
        "invertible": invertible,
        "rank": len(pivots),
        "coeffs": coeffs,
        "proj": proj,
        "residual_norm": res_norm,
        "proj_cos": proj_cos,
        "ortho_check": ortho_check,
    }


def pca_2d_transform(X: np.ndarray) -> dict:
    """
    Compute 2D Principal Component Analysis (Linear Transformation T(x) = W_2 (x - mu))
    via covariance eigen-decomposition / SVD.
    """
    X = np.asarray(X, dtype=np.float64)
    n_samples = X.shape[0]
    mu = X.mean(axis=0)
    Xc = X - mu
    _, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    denom = max(n_samples - 1, 1)
    eigenvalues = (S ** 2) / denom
    total_var = float(np.sum(eigenvalues)) if np.sum(eigenvalues) > 0 else 1.0
    var_ratio = eigenvalues / total_var

    W2 = Vt[:2] if Vt.shape[0] >= 2 else np.vstack([Vt, np.zeros((2 - Vt.shape[0], X.shape[1]))])
    coords_2d = Xc @ W2.T
    return {
        "mu": mu,
        "W2": W2,
        "eigenvalues": eigenvalues,
        "var_ratio": var_ratio,
        "coords_2d": coords_2d,
    }


# ===========================================================================
# 2. ZERO-DEPENDENCY SVG VISUALIZATION & REPORT FORMATTING
# ===========================================================================
def format_matrix_md(M: np.ndarray, row_labels=None, col_labels=None, aug_split: int = None) -> str:
    """Format a matrix cleanly into aligned monospace text for display."""
    M = np.asarray(M, dtype=np.float64)
    rows, cols = M.shape
    lines = []
    if col_labels:
        hdr = " " * 14 if row_labels else ""
        parts = []
        for j, lbl in enumerate(col_labels):
            if aug_split is not None and j == aug_split:
                parts.append("|")
            parts.append(f"{str(lbl)[:9]:>9s}")
        lines.append(hdr + " ".join(parts))
        lines.append("-" * len(lines[0]))
    for i in range(rows):
        prefix = f"{str(row_labels[i])[:12]:<12s}  " if row_labels else ""
        parts = []
        for j in range(cols):
            if aug_split is not None and j == aug_split:
                parts.append("|")
            val = M[i, j]
            if abs(val) < 1e-10:
                val = 0.0
            parts.append(f"{val:+9.4f}")
        lines.append(f"{prefix}[ " + " ".join(parts) + " ]")
    return "\n".join(lines)


def render_pca_svg(points: list, ev1_pct: float, ev2_pct: float) -> str:
    """Render a crisp dark-forge 2D SVG scatter plot of the transformed 100D vectors."""
    W, H = 760, 440
    pad = 54
    xs = [p["x"] for p in points]
    ys = [p["y"] for p in points]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    span_x = max(max_x - min_x, 1e-4)
    span_y = max(max_y - min_y, 1e-4)
    min_x -= span_x * 0.14
    max_x += span_x * 0.14
    min_y -= span_y * 0.14
    max_y += span_y * 0.14

    def sx(v):
        return pad + (v - min_x) / (max_x - min_x) * (W - 2 * pad)

    def sy(v):
        return H - pad - (v - min_y) / (max_y - min_y) * (H - 2 * pad)

    svg = [
        f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:780px;background:#140c0e;'
        f'border:3px solid #5a322d;border-radius:6px;font-family:monospace">',
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M0,1 L9,5 L0,9 z" fill="#FF8200"/></marker></defs>',
    ]
    for i in range(5):
        gx = pad + i * (W - 2 * pad) / 4
        gy = pad + i * (H - 2 * pad) / 4
        svg.append(f'<line x1="{gx:.1f}" y1="{pad}" x2="{gx:.1f}" y2="{H - pad}" stroke="#2d1a1e" stroke-width="1"/>')
        svg.append(f'<line x1="{pad}" y1="{gy:.1f}" x2="{W - pad}" y2="{gy:.1f}" stroke="#2d1a1e" stroke-width="1"/>')

    if min_x < 0 < max_x:
        ox = sx(0.0)
        svg.append(f'<line x1="{ox:.1f}" y1="{pad}" x2="{ox:.1f}" y2="{H - pad}" stroke="#57393f" stroke-dasharray="4,4"/>')
    if min_y < 0 < max_y:
        oy = sy(0.0)
        svg.append(f'<line x1="{pad}" y1="{oy:.1f}" x2="{W - pad}" y2="{oy:.1f}" stroke="#57393f" stroke-dasharray="4,4"/>')

    guess_pts = [p for p in points if p["kind"] == "guess"]
    for i in range(len(guess_pts) - 1):
        p0, p1 = guess_pts[i], guess_pts[i + 1]
        svg.append(
            f'<line x1="{sx(p0["x"]):.1f}" y1="{sy(p0["y"]):.1f}" '
            f'x2="{sx(p1["x"]):.1f}" y2="{sy(p1["y"]):.1f}" '
            f'stroke="#FF8200" stroke-width="2" stroke-opacity="0.75" marker-end="url(#arr)"/>'
        )

    for p in points:
        px, py = sx(p["x"]), sy(p["y"])
        lbl = html.escape(p["label"])
        kind = p["kind"]
        if kind == "neighbor":
            svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#6b7280" fill-opacity="0.65"/>')
            svg.append(f'<text x="{px + 7:.1f}" y="{py + 3:.1f}" fill="#8b95a5" font-size="11">{lbl}</text>')
        elif kind == "centroid":
            svg.append(f'<rect x="{px - 6:.1f}" y="{py - 6:.1f}" width="12" height="12" fill="#FFD166" stroke="#000" stroke-width="1.5"/>')
            svg.append(f'<text x="{px + 9:.1f}" y="{py + 4:.1f}" fill="#FFD166" font-size="12" font-weight="bold">{lbl}</text>')
        elif kind == "target":
            svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#FF3B3B" stroke="#FFF3B0" stroke-width="2.5"/>')
            svg.append(f'<text x="{px + 12:.1f}" y="{py + 4:.1f}" fill="#FF6B6B" font-size="13" font-weight="bold">{lbl}</text>')
        elif kind == "guess":
            col = p.get("color", "#00E8FF")
            svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="{col}" stroke="#000" stroke-width="2"/>')
            svg.append(f'<text x="{px + 10:.1f}" y="{py - 6:.1f}" fill="{col}" font-size="12" font-weight="bold">{lbl}</text>')

    svg.append(f'<text x="{W / 2:.1f}" y="{H - 14}" fill="#C8C8C8" font-size="12" text-anchor="middle">PC1 (Eigenvector w1 · {ev1_pct:.1f}% variance)</text>')
    svg.append(f'<text x="18" y="{H / 2:.1f}" fill="#C8C8C8" font-size="12" text-anchor="middle" transform="rotate(-90 18 {H / 2:.1f})">PC2 (Eigenvector w2 · {ev2_pct:.1f}% variance)</text>')
    svg.append(f'<text x="{pad}" y="26" fill="#FF6B6B" font-size="11">● Target</text>')
    svg.append(f'<text x="{pad + 88}" y="26" fill="#FFD166" font-size="11">■ Centroid v_c</text>')
    svg.append(f'<text x="{pad + 206}" y="26" fill="#00E8FF" font-size="11">● Player Guesses (ordered arrows)</text>')
    svg.append(f'<text x="{pad + 455}" y="26" fill="#8b95a5" font-size="11">● Context Neighbors</text>')
    svg.append("</svg>")
    return "".join(svg)


def build_sample_computation_md(target_label: str, category: str, guess_rows: list, ne_res: dict, pca_res: dict) -> str:
    """Produce a copy-ready Markdown sample computation for the MATH 018 LE2 PDF report."""
    lines = [
        "# FORGUESS — Sample Linear Algebra Computation",
        f"**Category:** {category}  ",
        f"**Target Vector:** `{target_label}` ($\\mathbf{{v}}_t \\in \\mathbb{{R}}^{{100}}$)  ",
        "**Concept Centroid:** $\\mathbf{v}_c = \\frac{0.84\\,\\mathbf{v}_t + 0.10\\,\\hat{\\mathbf{m}}_{\\text{core}} + 0.06\\,\\hat{\\mathbf{m}}_{\\text{desc}}}{\\|\\cdot\\|_2}$",
        "",
        "## 1. Per-Guess Vector Operations & Heat Calibration",
        "| Guess ($\\mathbf{u}$) | $\\mathbf{u}\\cdot\\mathbf{v}_t$ | $\\|\\mathbf{u}\\|_2$ | $\\cos\\theta$ | Angle $\\theta$ | Euclidean $d$ | Z-Score $z$ | CSLS Rank | Heat |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for g in guess_rows:
        z_str = f"{g['z_val']:+.2f}" if g.get("z_val") is not None else "-"
        r_str = str(g["rank_t"]) if g.get("rank_t") is not None else "-"
        lines.append(
            f"| `{g['word']}` | {g['dot']:+.4f} | {g['nu']:.4f} | "
            f"{g['cos']:+.4f} | {g['angle']:.2f}° | {g['dist']:.4f} | {z_str} | {r_str} | {g['heat']} |"
        )
    if ne_res is not None:
        g_names = [g["word"] for g in guess_rows if g["word"].upper() != target_label]
        if len(g_names) != ne_res["G"].shape[0]:
            g_names = [f"g{i+1}" for i in range(ne_res["G"].shape[0])]
        lines += [
            "",
            "## 2. Gram Matrix, Determinant & Linear Independence",
            f"- **Gram Matrix $G = A^T A$** ({len(g_names)}x{len(g_names)}):",
            "```",
            format_matrix_md(ne_res["G"], row_labels=g_names, col_labels=g_names),
            "```",
            f"- **Determinant:** $\\det(A^T A) = {ne_res['det']:.6f}$ ({'Linearly Independent' if ne_res['invertible'] else 'Linearly Dependent'})",
            f"- **Matrix Rank:** {ne_res['rank']} / {len(g_names)}",
            "",
            "## 3. Normal Equations $(A^T A)\\mathbf{c} = A^T \\mathbf{v}_t$ via Gauss-Jordan RREF",
            "```",
            format_matrix_md(ne_res["rref"], row_labels=g_names, col_labels=g_names + ["RHS"], aug_split=len(g_names)),
            "```",
            "- **Optimal Linear Combination:** "
            + " + ".join(f"({c:+.4f})·{w}" for c, w in zip(ne_res["coeffs"], g_names)),
            f"- **Projection Cosine Similarity:** $\\cos(\\hat{{\\mathbf{{v}}}}_t, \\mathbf{{v}}_t) = {ne_res['proj_cos']:+.4f}$",
            f"- **Residual Norm:** $\\|\\mathbf{{v}}_t - A\\mathbf{{c}}\\|_2 = {ne_res['residual_norm']:.4f}$",
            f"- **Orthogonality Check:** $\\|A^T(\\mathbf{{v}}_t - A\\mathbf{{c}})\\|_2 = {ne_res['ortho_check']:.2e}$",
        ]
    if pca_res is not None:
        ev = pca_res["eigenvalues"]
        vr = pca_res["var_ratio"] * 100.0
        lines += [
            "",
            "## 4. Eigenvalues & 2D Linear Transformation (PCA)",
            f"- $\\lambda_1 = {ev[0]:.5f}$ ({vr[0]:.2f}% variance)",
        ]
        if len(ev) > 1:
            lines.append(f"- $\\lambda_2 = {ev[1]:.5f}$ ({vr[1]:.2f}% variance)")
        lines.append(f"- **Cumulative 2D Variance Explained:** {float(np.sum(vr[:2])):.2f}%")
    return "\n".join(lines)


# ===========================================================================
# 3. STREAMLIT 5-TAB LINEAR ALGEBRA INSPECTOR & COMPLETE FORMULA REFERENCE
# ===========================================================================
def render_formulas_tab(n_vocab: int, n_targets: int, n_synth: int = 0) -> None:
    st.subheader("Complete Linear Algebra & Game-Engine Formula Reference (v15.53)")
    st.caption(
        "Every linear-algebraic and scoring equation currently executed across Solo, One Word Challenge, "
        "MoltenTrials Multiplayer, and Forge Vault Gacha — mapped to exact source files and functions."
    )

    with st.expander("1. Vectors & Vector Operations  (`app.py` → `dot_product`, `vector_norm`, `cosine_similarity`, `phrase_vector`, `build_ctx`)", expanded=True):
        synth_note = f" (including {n_synth:,} hybrid synthetic OOV vectors across 10 themed packs)" if n_synth > 0 else ""
        st.markdown(f"Each word in the vocabulary ($N = {n_vocab:,}${synth_note}) is a unit-normalized 100-dimensional real column vector $\\mathbf{{u}}, \\mathbf{{v}} \\in \\mathbb{{R}}^{{100}}$.")
        st.latex(r"\text{Dot Product (Inner Product):} \quad \mathbf{u} \cdot \mathbf{v} = \sum_{i=1}^{100} u_i v_i = \mathbf{u}^T \mathbf{v}")
        st.latex(r"\text{Euclidean } (L_2) \text{ Norm:} \quad \|\mathbf{u}\|_2 = \sqrt{\mathbf{u} \cdot \mathbf{u}} = \sqrt{\sum_{i=1}^{100} u_i^2}")
        st.latex(r"\text{Cosine Similarity \& Angle:} \quad \cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|_2 \|\mathbf{v}\|_2}, \qquad \theta = \arccos(\cos\theta)")
        st.latex(r"\text{Euclidean Distance:} \quad d(\mathbf{u}, \mathbf{v}) = \|\mathbf{u} - \mathbf{v}\|_2 = \sqrt{\|\mathbf{u}\|_2^2 + \|\mathbf{v}\|_2^2 - 2(\mathbf{u}\cdot\mathbf{v})}")
        st.latex(r"\text{Composite Multi-Word Phrase Vector } (m \le 4): \quad \mathbf{v}_{\text{phrase}} = \frac{\sum_{j=1}^{m}\mathbf{v}_{w_j}}{\left\|\sum_{j=1}^{m}\mathbf{v}_{w_j}\right\|_2} \in \mathbb{R}^{100}")
        st.latex(r"\text{Hybrid Synthetic Anchor Vector (OOV Expansion Terms):} \quad \mathbf{v}_{\text{synth}} = \frac{\sum_{j=1}^{k} w_j\,\mathbf{v}_{a_j}}{\left\|\sum_{j=1}^{k} w_j\,\mathbf{v}_{a_j}\right\|_2} \in \mathbb{R}^{100}")
        st.latex(r"\text{Target-Dominant Concept Centroid:} \quad \mathbf{v}_c = \frac{0.84\,\mathbf{v}_t + 0.10\,\hat{\mathbf{m}}_{\text{core}} + 0.06\,\hat{\mathbf{m}}_{\text{desc}}}{\left\|0.84\,\mathbf{v}_t + 0.10\,\hat{\mathbf{m}}_{\text{core}} + 0.06\,\hat{\mathbf{m}}_{\text{desc}}\right\|_2}")
        st.caption("Where $\\hat{\\mathbf{m}}_{\\text{core}}$ and $\\hat{\\mathbf{m}}_{\\text{desc}}$ are unit-normalized mean vectors of the target's core and non-generic descriptor terms.")

    with st.expander("2. Matrices & Matrix Operations  (`app.py` → `load_engine`, `build_ctx`; `linalg_lab.py` → `gram_matrix`)", expanded=True):
        st.markdown(f"All word vectors are stacked into vocabulary matrix $V \\in \\mathbb{{R}}^{{{n_vocab:,} \\times 100}}$ and target matrix $T \\in \\mathbb{{R}}^{{{n_targets} \\times 100}}$.")
        st.latex(r"\text{Cross-Target Similarity Matrix (Matrix Multiplication \& Transpose):} \quad S = V T^T \in \mathbb{R}^{N \times M}")
        st.latex(r"\text{CSLS Hubness-Corrected Ranking (Matrix-Vector Product):} \quad \mathbf{s}_{\text{adj}} = V \mathbf{v}_c - 0.35\,\mathbf{b}")
        st.latex(r"\text{Guess Gram Matrix (Symmetric):} \quad G = A^T A \in \mathbb{R}^{k \times k}, \quad G_{ij} = \mathbf{g}_i \cdot \mathbf{g}_j")
        st.caption("Here $A = [\\mathbf{g}_1 \\; \\mathbf{g}_2 \\; \\cdots \\; \\mathbf{g}_k] \\in \\mathbb{R}^{100 \\times k}$ holds the player's $k$ guessed word vectors as columns, and $\\mathbf{b}$ is the mean top-neighbor hubness vector.")

    with st.expander("3. Determinants & Matrix Inverses  (`linalg_lab.py` → `determinant_via_elimination`, `matrix_inverse_gauss_jordan`)", expanded=True):
        st.latex(r"\text{Determinant via Row Reduction:} \quad \det(G) = (-1)^{s} \prod_{i=1}^{k} u_{ii}")
        st.markdown("where $s$ is the number of row swaps during Gaussian elimination to upper triangular form $U$. Because $G = A^T A$ is a Gram matrix, $\\det(A^T A) > 0$ proves the player's guessed vectors are **linearly independent**.")
        st.latex(r"\text{Matrix Inverse via Gauss-Jordan:} \quad [\,G \;\mid\; I_k\,] \xrightarrow{\text{RREF}} [\,I_k \;\mid\; G^{-1}\,], \qquad G G^{-1} = I_k")

    with st.expander("4. Systems of Linear Equations, Gaussian / Gauss-Jordan Elimination & RREF  (`linalg_lab.py` → `gauss_jordan_rref`, `solve_normal_equations`)", expanded=True):
        st.markdown("To find the exact linear combination $\\hat{\\mathbf{v}}_t = c_1\\mathbf{g}_1 + \\cdots + c_k\\mathbf{g}_k = A\\mathbf{c}$ of the player's guesses that approximates the secret target $\\mathbf{v}_t$ as closely as possible, we solve the **Normal Equations**:")
        st.latex(r"(A^T A)\mathbf{c} = A^T \mathbf{v}_t \quad \Longleftrightarrow \quad [\,A^T A \;\mid\; A^T \mathbf{v}_t\,] \xrightarrow{\text{Gauss-Jordan RREF}} [\,I_k \;\mid\; \mathbf{c}\,]")
        st.latex(r"\text{Orthogonal Projection \& Residual Error:} \quad \hat{\mathbf{v}}_t = A\mathbf{c}, \qquad \mathbf{r} = \mathbf{v}_t - \hat{\mathbf{v}}_t, \qquad A^T \mathbf{r} = \mathbf{0}")

    with st.expander("5. Eigenvalues, Eigenvectors, SVD & Linear Transformations  (`setup_data.py` → `preprocess`; `linalg_lab.py` → `pca_2d_transform`)", expanded=True):
        st.markdown("**Offline Embedding Cleaning (`setup_data.py` — All-but-the-Top Projection):**")
        st.latex(r"\text{Mean Centering:} \quad X_c = X - \mathbf{1}\boldsymbol{\mu}^T, \qquad \boldsymbol{\mu} = \frac{1}{N}\sum_{i=1}^{N}\mathbf{x}_i")
        st.latex(r"\text{SVD \& Covariance Eigen-Decomposition:} \quad X_c = U \Sigma W^T, \qquad C = \frac{1}{N-1}X_c^T X_c = W \Lambda W^T, \quad \lambda_i = \frac{\sigma_i^2}{N-1}")
        st.latex(r"\text{Orthogonal Projection Transformation:} \quad P = I_{100} - W_2^T W_2, \qquad X_{\text{clean}} = X_c P = X_c - (X_c W_2^T)W_2")
        st.latex(r"\text{Unit-Sphere Normalization:} \quad \hat{\mathbf{v}}_i = \frac{\mathbf{x}_{\text{clean},i}}{\|\mathbf{x}_{\text{clean},i}\|_2}")
        st.markdown("**Live 2D Linear Transformation (PCA Visualization):**")
        st.latex(r"T: \mathbb{R}^{100} \to \mathbb{R}^{2}, \qquad T(\mathbf{x}) = W_2(\mathbf{x} - \boldsymbol{\mu}), \qquad \text{Variance Explained} = \frac{\lambda_1 + \lambda_2}{\sum_{i} \lambda_i}")

    with st.expander("6. 5-Layer Semantic Heat Calibration & Anti-Exploit Scaling  (`app.py` → `rank_to_heat`, `zscore_to_heat`, `score_guess`)", expanded=True):
        st.markdown("Raw vector similarity $\\mathbf{u}\\cdot\\mathbf{v}_c$ is calibrated into a 0–99° Forge Heat score via **60% log-rank interpolation + 40% empirical Z-score**, then refined by vector-anchored trait floors and contrast dampening:")
        st.latex(r"\text{Empirical Z-Score:} \quad z = \frac{\mathbf{u}\cdot\mathbf{v}_c - \mu_s}{\max(\sigma_s,\, 0.04)}, \qquad \text{Adjusted Sim:} \quad s_{\text{adj}} = \mathbf{u}\cdot\mathbf{v}_c - 0.35\,\bar{b}_g")
        st.latex(r"\text{Blended Base Vector Heat:} \quad H_{\text{vec}} = 0.60\,H_{\text{rank}}(\ln r_t) + 0.40\,H_z(z)")
        st.latex(r"\text{Multi-Word Partial-Match Ratio Scaling:} \quad \rho = \frac{|\{w \in G : w \in T\}|}{|G|}, \qquad \alpha(\rho) = \begin{cases} 1.00,\; \text{cap } 91^\circ & \rho \ge 0.85 \\ 0.55,\; \text{cap } 76^\circ & 0.50 \le \rho < 0.85 \\ 0.25,\; \text{cap } 60^\circ & \rho < 0.50 \end{cases}")
        st.latex(r"\text{Trait Floors:} \quad H_{\text{core}} \le 93^\circ,\;\; H_{\text{desc}} \le 87^\circ \;(74^\circ\text{ gen}),\;\; H_{\text{syn}} \le 83^\circ,\;\; H_{\text{loose}} \le 76^\circ")
        st.latex(r"\text{Dampening \& Caps:} \quad H_{\text{antonym}} = \min(0.28H,\, 20^\circ), \qquad H_{\text{filler}} = \min(0.45H,\, 22^\circ), \qquad H_{\text{sibling}} \le 79^\circ")

    with st.expander("7. Solo Mode, One Word Challenge & Unlimited Streak Scoring  (`app.py` → `round_points`, `round_speed_bonus`, `finish_round`)", expanded=False):
        st.markdown("**Daily Forge, Quickplay, Categories & Unlimited Modes:**")
        st.latex(r"\text{Base Accuracy Points:} \quad P_{\text{base}} = \begin{cases} 92 + 8 \cdot \dfrac{A_{\max} - a}{A_{\max} - 1} & \text{if solved in } a \text{ tries} \\ 65 \cdot \left(\dfrac{\min(H_{\text{best}},\, 99)}{99}\right)^{1.5} & \text{if unsolved} \end{cases}")
        st.latex(r"\text{Speed Bonus:} \quad B_{\text{speed}} = 10 \cdot \max\!\left(0,\; 1 - \frac{t_{\text{elapsed}}}{T_{\text{round}}}\right) \cdot m_{\text{diff}}, \qquad m_{\text{diff}} \in \{0.90\text{ Easy},\; 1.00\text{ Norm},\; 1.35\text{ Hard}\}")
        st.latex(r"\text{Unlimited Streak Multiplier:} \quad B_{\text{streak}} = \big(P_{\text{base}}\cdot m_{\text{diff}} + B_{\text{strike}}\cdot m_{\text{diff}}\big)\cdot\big(M_{\text{tier}} + \Delta m_{\text{powerup}} - 1\big)")
        st.caption("Strike bonuses $B_{\\text{strike}}$: One-Shot $+20$, Razor Sharp (2nd) $+12$, Solid $+5$, Close Call $+0$. Streak tiers climb $1.00\\times \\to 1.10\\times \\to 1.20\\times \\to 1.35\\times \\to 1.50\\times \\to 1.75\\times$, plus $+0.25\\times$ per Multiplier Power-Up (every 10 streak).")
        st.markdown("**One Word Challenge (`daily_word` / `quickplay_word`, $A_{\\max} = 30$, staged hints cost $-2, -4, -8$ tries):**")
        st.latex(r"P_{\text{one-word}} = \max\!\left(20,\; 100 - (a - 1)\cdot\frac{80}{A_{\max} - 1}\right) \qquad (\text{when solved in } a \text{ total tries})")

    with st.expander("8. MoltenTrials Multiplayer & Forge Vault Gacha Equations  (`app.py` → `_trials_*`, `resolve_gacha_spin`)", expanded=False):
        st.markdown("**MoltenTrials Dynamic Thresholds, Per-Category Fuse & Anti-Exploit Reuse Guard:**")
        st.latex(r"\text{Pass Heat Threshold:} \quad H_{\text{pass}}(p) = \min\!\big(H_{\text{cap}},\; H_0(\text{diff}, \text{lvl}) + 4p\big)")
        st.latex(r"\text{Per-Category Fuse Timer:} \quad F(p) = \max\!\big(\max(7.5,\; 0.55\,F_{\text{base}}),\; F_{\text{base}} - 0.65p\big) \quad (\text{resets to } F_{\text{base}} \text{ on new category})")
        st.latex(r"\text{Recycled-Token / Demonym Guard:} \quad H_{\text{final}} = \max\!\big(0,\; H(\mathbf{v}_{\text{fresh}}) - 12^\circ\big) \quad (\text{blocked if } \text{fresh} = \varnothing)")
        st.latex(r"\text{Same-Realm Sibling Decay:} \quad H_{\text{final}} = \max\!\big(0,\; H - 12^\circ \cdot n_{\text{sib}}\big) \quad (n_{\text{sib}} \ge 1)")
        st.latex(r"\text{Temper Charge \& Rising Combo:} \quad \Delta\tau = \tau_{\text{tier}}(H) \times \begin{cases} 1.25 & \text{if rising streak } \ge 2 \\ 1.00 & \text{otherwise} \end{cases}, \quad \tau_{\text{tier}} \in \{7, 13, 22, 32, 65\}")
        st.caption("Pass Cap before auto-reveal & category rotation: 2P = 8, 3P = 9, 4P = 8, 5–8P = 7 passes. Bellows Hint costs $-25$ Temper (or $-2\\text{s}$ Fuse).")
        st.markdown("**Forge Vault Slots Gacha (Triggered by 5× MP Win Streak, Daily Finish, or Admin):**")
        st.latex(r"P(\text{3-of-a-Kind Jackpot}) = \begin{cases} 1.00 & \text{if pity } p \ge 4 \\ \min\!\big(0.85,\; 0.30 + 0.14\,\max(0,\, p - 1)\big) & \text{otherwise} \end{cases}, \qquad w_{\text{tier}} = \{S:18,\; SS:12,\; SSS:7\}")


def render_linalg_inspector(engine: dict, build_ctx_fn, score_guess_fn, tiers: list, ss) -> None:
    """Full 5-tab Dark-Forge Linear Algebra Inspector & Formula Reference integrated with FORGUESS."""
    st.markdown(FORGE_LAB_CSS, unsafe_allow_html=True)
    components.html(
        """<script>
        (function() {
          try {
            const pWin = window.parent;
            const pDoc = pWin && pWin.document;
            if (!pWin || !pDoc) return;
            if (pWin.__forguessLabEscHandler) {
              pDoc.removeEventListener('keydown', pWin.__forguessLabEscHandler, true);
            }
            pWin.__forguessLabEscHandler = function(e) {
              if (e.key !== 'Escape') return;
              // Allow Escape to close an open BaseWeb select dropdown first
              if (pDoc.querySelector('[data-baseweb="popover"], [role="listbox"]')) return;
              const btns = Array.from(pDoc.querySelectorAll('button'));
              const backBtn = btns.find(b => (b.innerText || '').toUpperCase().includes('BACK TO FORGE'));
              if (backBtn) {
                e.preventDefault();
                e.stopPropagation();
                pDoc.removeEventListener('keydown', pWin.__forguessLabEscHandler, true);
                pWin.__forguessLabEscHandler = null;
                backBtn.click();
              }
            };
            pDoc.addEventListener('keydown', pWin.__forguessLabEscHandler, true);
          } catch (_) {}
        })();
        </script>""",
        height=0,
        width=0,
    )

    top_l, top_r = st.columns([5, 1.8])
    with top_l:
        st.title("FORGUESS · LINEAR ALGEBRA LAB")
        st.caption("Live matrix, determinant, RREF stepper, corpus SVD, 2D PCA, and v15.53 scoring formula inspector (MATH 018 LE2).")
    with top_r:
        if st.button("⬅ BACK TO FORGE", type="primary", use_container_width=True, help="Press Esc to return to the previous screen"):
            elapsed_pause = max(0.0, time.time() - ss.lab_entered_ts) if ss.get("lab_entered_ts") else 0.0
            if ss.get("lab_return") == "play" and ss.get("round") and ss.round.get("start_ts"):
                ss.round["start_ts"] += elapsed_pause
            elif ss.get("lab_return") == "reveal" and ss.get("reveal_ts"):
                ss.reveal_ts += elapsed_pause
            ss.lab_entered_ts = 0.0
            ss.lab_selected_round = None
            ss.phase = ss.get("lab_return", "home")
            st.rerun()

    ret_phase = ss.get("lab_return", "home")
    game = ss.get("game")
    active_round = ss.get("round")
    sel_override = ss.get("lab_selected_round")

    ctx = None
    guess_words = []
    hide_target = False

    with st.container(border=True):
        c1, c2 = st.columns([3, 1.6])
        if sel_override is not None and game and game.get("results") and 0 <= sel_override < len(game["results"]):
            res_list = game["results"]
            with c1:
                sel_r = st.selectbox(
                    "Inspecting Round from Run:",
                    range(len(res_list)),
                    index=sel_override,
                    format_func=lambda i: f"Round {i + 1}: {res_list[i]['target'].upper()} ({res_list[i]['category']}) — {len(res_list[i].get('guess_words', []))} guesses",
                    key="lab_override_round",
                )
            chosen_r = res_list[sel_r]
            ci_found = 0
            for ci, c_obj in enumerate(engine["clues"]):
                if chosen_r["target"] in c_obj["targets"]:
                    ci_found = ci
                    break
            ctx = build_ctx_fn(engine, ci_found, chosen_r["target"])
            guess_words = [w for w in chosen_r.get("guess_words", []) if get_phrase_vec(engine, w) is not None]
            with c2:
                st.metric("Round Result", "FORGED" if chosen_r["solved"] else f"Heat {chosen_r['best_heat']}")
        elif ret_phase in ("reveal", "play") and active_round is not None:
            ctx = ss.ctx
            guess_words = [g["word"] for g in active_round["guesses"] if get_phrase_vec(engine, g["word"]) is not None]
            with c1:
                st.markdown(f"**Inspecting Live Round {(game['idx'] + 1) if game else 1}** — Category: **{ctx['category']}** · Guesses so far: `{len(guess_words)}` *(Round timer is paused)*")
            with c2:
                reveal_demo = st.checkbox("Presentation Mode: Reveal Target", value=False, key="lab_reveal_live")
                hide_target = not reveal_demo
        elif ret_phase in ("result", "powerup") and active_round is not None and ss.ctx is not None:
            ctx = ss.ctx
            guess_words = [g["word"] for g in active_round["guesses"] if get_phrase_vec(engine, g["word"]) is not None]
            with c1:
                st.markdown(f"**Inspecting Completed Round {(game['idx'] + 1) if game else 1}** — Target: **`{ctx['target']}`** ({ctx['category']}) · Guesses: `{len(guess_words)}`")
        elif ret_phase == "final" and game and game.get("results"):
            res_list = game["results"]
            with c1:
                sel_r = st.selectbox(
                    "Select a round from your finished run to inspect:",
                    range(len(res_list)),
                    format_func=lambda i: f"Round {i + 1}: {res_list[i]['target'].upper()} ({res_list[i]['category']}) — {len(res_list[i].get('guess_words', []))} guesses",
                    key="lab_final_round",
                )
            chosen_r = res_list[sel_r]
            ci_found = 0
            for ci, c_obj in enumerate(engine["clues"]):
                if chosen_r["target"] in c_obj["targets"]:
                    ci_found = ci
                    break
            ctx = build_ctx_fn(engine, ci_found, chosen_r["target"])
            guess_words = [w for w in chosen_r.get("guess_words", []) if get_phrase_vec(engine, w) is not None]
            with c2:
                st.metric("Round Result", "FORGED" if chosen_r["solved"] else f"Heat {chosen_r['best_heat']}")
        else:
            with c1:
                sc1, sc2 = st.columns(2)
                with sc1:
                    lab_i = st.selectbox(
                        "Category (Sandbox Demo)",
                        range(len(engine["clues"])),
                        format_func=lambda i: engine["clues"][i]["category"],
                        key="lab_cat",
                    )
                with sc2:
                    lab_target = st.selectbox("Target Word", engine["clues"][lab_i]["targets"], key="lab_tgt")
            ctx = build_ctx_fn(engine, lab_i, lab_target)
            with c2:
                default_sample = ", ".join((ctx["desc"][:2] + ctx["core"][:1] + ["metal"])[:4])
                custom_seq = st.text_input("Sample Guesses (comma-separated):", value=default_sample, key="lab_custom_seq")
            raw_tokens = [tok.strip().lower() for tok in custom_seq.split(",") if tok.strip()]
            seen_g = set()
            for tok in raw_tokens:
                if get_phrase_vec(engine, tok) is not None and tok != ctx["target"] and tok not in seen_g:
                    guess_words.append(tok)
                    seen_g.add(tok)

    target_display = "TARGET [HIDDEN]" if hide_target else ctx["target"].upper()
    V = engine["V"]
    w2i = engine["w2i"]
    v_t = ctx["v_t"].astype(np.float64) if "v_t" in ctx else get_phrase_vec(engine, ctx["target"])
    v_c = ctx.get("v_c", v_t)
    sim_mean = float(ctx.get("sim_mean", 0.0))
    sim_std = max(float(ctx.get("sim_std", 0.12)), 1e-6)

    scored_rows = []
    for w in guess_words:
        u = get_phrase_vec(engine, w)
        raw_c = float(np.dot(u, v_c)) if (u is not None and v_c is not None) else 0.0
        z_val = (raw_c - sim_mean) / sim_std if engine.get("status") == "glove" else None
        if w == ctx["target"]:
            scored_rows.append({
                "word": w, "dot": float(np.dot(u, v_t)), "nu": float(np.linalg.norm(u)),
                "nv": float(np.linalg.norm(v_t)), "cos": 1.0, "angle": 0.0,
                "dist": 0.0, "rank_t": 0, "z_val": z_val, "heat": 100, "tier": len(tiers) - 1,
                "relation": "exact", "tip": "Exact target vector",
            })
        else:
            row_s = dict(score_guess_fn(engine, ctx, w))
            row_s["z_val"] = z_val
            scored_rows.append(row_s)

    t_form, t_vec, t_gram, t_rref, t_pca = st.tabs([
        "ALL FORMULAS",
        "VECTORS",
        "GRAM & DET",
        "RREF STEPPER",
        "EIGEN & SVD",
    ])

    with t_form:
        n_targets_total = sum(len(c["targets"]) for c in engine["clues"])
        render_formulas_tab(len(engine["words"]), n_targets_total, int(engine.get("synthetic_count", 0)))

    with t_vec:
        st.subheader(f"Vector Operations & Concept Centroid — {target_display}")
        st.latex(r"\mathbf{v}_c = \frac{0.84\,\mathbf{v}_t + 0.10\,\hat{\mathbf{m}}_{\text{core}} + 0.06\,\hat{\mathbf{m}}_{\text{desc}}}{\|\cdot\|_2}, \qquad \cos\theta = \frac{\mathbf{u}\cdot\mathbf{v}_t}{\|\mathbf{u}\|_2\|\mathbf{v}_t\|_2}, \qquad z = \frac{\mathbf{u}\cdot\mathbf{v}_c - \mu_s}{\sigma_s}")

        tc1, tc2 = st.columns([2, 3])
        with tc1:
            test_w = st.text_input("Test any word or multi-word phrase live:", "", key="lab_test_word").strip().lower()
        if test_w:
            u_t = get_phrase_vec(engine, test_w)
            if u_t is not None:
                if test_w == ctx["target"] and not hide_target:
                    with tc2:
                        st.success(f"**{test_w}** is the exact target! $\\cos\\theta = 1.0000$, $\\theta = 0.00^\\circ$, $d = 0.0000$.")
                else:
                    r_test = score_guess_fn(engine, ctx, test_w)
                    z_t = (float(np.dot(u_t, v_c)) - sim_mean) / sim_std if engine.get("status") == "glove" else 0.0
                    with tc2:
                        st.success(
                            f"**{test_w}** → Heat **{r_test['heat']}** ({tiers[r_test['tier']][3]}) | "
                            f"$\\mathbf{{u}}\\cdot\\mathbf{{v}}_t = {r_test['dot']:+.4f}$ | $\\cos\\theta = {r_test['cos']:+.4f}$ | "
                            f"$\\theta = {r_test['angle']:.2f}^\\circ$ | $d = {r_test['dist']:.4f}$ | $z = {z_t:+.2f}$ | Signal: `{r_test['relation'] or 'vector'}`"
                        )
            else:
                with tc2:
                    st.warning(f"“{test_w}” is not in the {len(engine['words']):,}-word vocabulary.")

        col_a, col_b, col_c = st.columns(3)
        col_a.metric("Vector Dimension", f"R^{V.shape[1]}")
        col_b.metric("||v_t||₂ (Unit Norm)", f"{float(np.linalg.norm(v_t)):.6f}")
        col_c.metric("cos(v_t, Centroid v_c)", f"{float(np.dot(v_t, v_c)):+.4f}")

        if scored_rows:
            tbl = {
                "Guess (u)": [g["word"] for g in scored_rows],
                "u · v_t": [round(g["dot"], 4) for g in scored_rows],
                "||u||₂": [round(g["nu"], 4) for g in scored_rows],
                "cos(θ)": [round(g["cos"], 4) for g in scored_rows],
                "Angle θ°": [round(g["angle"], 2) for g in scored_rows],
                "Distance d": [round(g["dist"], 4) for g in scored_rows],
                "Z-Score z": [round(g["z_val"], 2) if g.get("z_val") is not None else "-" for g in scored_rows],
                "CSLS Rank": [g["rank_t"] if g["rank_t"] is not None else "-" for g in scored_rows],
                "Heat": [g["heat"] for g in scored_rows],
                "Signal": [g["relation"] or "vector" for g in scored_rows],
            }
            st.dataframe(tbl, use_container_width=True, hide_index=True)

            latest_w = scored_rows[-1]["word"]
            u_lat = get_phrase_vec(engine, latest_w)
            with st.expander(f"Inspect raw vector components (first 12 of 100 dimensions): `{latest_w}` vs `{target_display}`"):
                comp_tbl = {
                    "Dim i": [f"x_{i + 1}" for i in range(12)],
                    f"u ({latest_w})": [round(float(u_lat[i]), 4) for i in range(12)],
                    f"v_t ({target_display})": [round(float(v_t[i]), 4) for i in range(12)],
                    "u_i · v_i": [round(float(u_lat[i] * v_t[i]), 5) for i in range(12)],
                    "(u_i - v_i)²": [round(float((u_lat[i] - v_t[i]) ** 2), 5) for i in range(12)],
                }
                st.dataframe(comp_tbl, use_container_width=True, hide_index=True)
        else:
            st.info("No guesses entered in this round yet. Type a word above or enter guesses in the game to see live vector calculations.")

        if not hide_target and engine["status"] == "glove":
            order = np.argsort(-ctx["adj_sims"])
            st.markdown(f"**Direct Descriptors (`desc`):** {', '.join(ctx['desc'])}")
            st.markdown(f"**Top 12 Nearest CSLS-Adjusted Neighbors to Centroid $\\mathbf{{v}}_c$:** " + ", ".join(engine["words"][i] for i in order[:12]))

    non_exact_guesses = [w for w in guess_words if w != ctx["target"]]
    ne_res = None
    if len(non_exact_guesses) >= 1:
        A_mat = np.column_stack([get_phrase_vec(engine, w) for w in non_exact_guesses])
        ne_res = solve_normal_equations(A_mat, v_t)

    with t_gram:
        st.subheader("Guess Gram Matrix $G = A^T A$, Determinant & Matrix Inverse")
        st.latex(r"G = A^T A \in \mathbb{R}^{k \times k}, \quad G_{ij} = \mathbf{g}_i \cdot \mathbf{g}_j, \qquad \det(G) = (-1)^s \prod_{i=1}^k u_{ii}")
        if ne_res is None:
            st.info("Need at least 1 non-target guess to construct the Guess Matrix $A$ and Gram Matrix $G = A^T A$.")
        else:
            k = len(non_exact_guesses)
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Matrix A Shape", f"100 × {k}")
            m2.metric("det(AᵀA)", f"{ne_res['det']:.6f}")
            m3.metric("Rank(AᵀA)", f"{ne_res['rank']} / {k}")
            m4.metric("Linear Independence", "INDEPENDENT" if ne_res["invertible"] else "DEPENDENT")

            st.markdown("**1. Symmetric Gram Matrix $G = A^T A$ (Pairwise Dot Products Between Guesses):**")
            st.code(format_matrix_md(ne_res["G"], row_labels=non_exact_guesses, col_labels=non_exact_guesses), language="text")

            st.markdown(f"**2. Upper Triangular Matrix $U$ (Gaussian Elimination, swaps $s = {ne_res['swaps']}$):**")
            st.code(format_matrix_md(ne_res["U"], row_labels=[f"R{i+1}" for i in range(k)]), language="text")
            piv_str = " × ".join(f"({p:.4f})" for p in ne_res["u_pivots"])
            st.markdown(f"$\\det(A^T A) = (-1)^{{{ne_res['swaps']}}} \\times {piv_str} = \\mathbf{{{ne_res['det']:.6f}}}$")

            st.markdown("**3. Matrix Inverse $(A^T A)^{-1}$ via Gauss-Jordan $[G \\mid I] \\to [I \\mid G^{-1}]$:**")
            if ne_res["invertible"] and ne_res["G_inv"] is not None:
                st.code(format_matrix_md(ne_res["G_inv"], row_labels=non_exact_guesses, col_labels=non_exact_guesses), language="text")
                ident_err = float(np.linalg.norm(ne_res["G"] @ ne_res["G_inv"] - np.eye(k)))
                st.success(f"Verification: $\\|G G^{{-1}} - I_{k}\\|_F = {ident_err:.2e}$ (exact inverse confirmed).")
            else:
                st.warning("Gram matrix is singular ($\\det = 0$), so $(A^T A)^{-1}$ does not exist (guesses are linearly dependent).")

    with t_rref:
        st.subheader("Normal Equations Linear System & Interactive Gauss-Jordan RREF Stepper")
        st.markdown(
            "Solves $(A^T A)\\mathbf{c} = A^T \\mathbf{v}_t$ to find the exact weights $c_1, \\dots, c_k$ whose "
            "linear combination $\\hat{\\mathbf{v}}_t = \\sum c_i \\mathbf{g}_i$ projects closest to $\\mathbf{v}_t$."
        )
        if ne_res is None:
            st.info("Enter at least 1 non-target guess to solve the Normal Equations system via Gauss-Jordan Elimination.")
        else:
            k = len(non_exact_guesses)
            col_lbls = non_exact_guesses + ["Aᵀv_t"]
            r1, r2, r3 = st.columns(3)
            r1.metric("Projection cos(v̂_t, v_t)", f"{ne_res['proj_cos']:+.4f}")
            r2.metric("Residual Error ||v_t - Ac||₂", f"{ne_res['residual_norm']:.4f}")
            r3.metric("Orthogonality ||Aᵀr||₂", f"{ne_res['ortho_check']:.2e}")

            combo_terms = " + ".join(f"({c:+.4f})\\,\\mathbf{{g}}_{{\\text{{{w}}}}}" for c, w in zip(ne_res["coeffs"], non_exact_guesses))
            st.latex(rf"\hat{{\mathbf{{v}}}}_t = {combo_terms}")

            total_steps = len(ne_res["steps"])
            show_all = st.checkbox("Show all row-operation steps at once (great for documentation screenshots)", value=False, key="rref_show_all")
            if show_all:
                for idx_s, step in enumerate(ne_res["steps"]):
                    st.markdown(f"**Step {idx_s} / {total_steps - 1}:** `{step['op']}`")
                    st.code(format_matrix_md(step["matrix"], col_labels=col_lbls, aug_split=k), language="text")
            else:
                step_key = f"rref_step_{ctx['target']}_{k}"
                if step_key not in st.session_state:
                    st.session_state[step_key] = total_steps - 1
                st.session_state[step_key] = min(max(0, st.session_state[step_key]), total_steps - 1)

                nav1, nav2, nav3 = st.columns([1, 4, 1])
                with nav1:
                    if st.button("◀ Prev", use_container_width=True, disabled=st.session_state[step_key] <= 0):
                        st.session_state[step_key] -= 1
                        st.rerun()
                with nav3:
                    if st.button("Next ▶", use_container_width=True, disabled=st.session_state[step_key] >= total_steps - 1):
                        st.session_state[step_key] += 1
                        st.rerun()
                with nav2:
                    cur_s = st.slider("Walk through Gauss-Jordan Elimination step-by-step:", 0, total_steps - 1, key=step_key)

                step = ne_res["steps"][cur_s]
                badge = "FINAL RREF" if cur_s == total_steps - 1 else f"STEP {cur_s} OF {total_steps - 1}"
                st.info(f"**{badge}:** `{step['op']}`")
                st.code(format_matrix_md(step["matrix"], row_labels=[f"R{i+1}" for i in range(k)], col_labels=col_lbls, aug_split=k), language="text")

    with t_pca:
        st.subheader("Eigenvalues, Corpus SVD & 2D Linear Transformation")
        pca_res = None
        if engine["status"] != "glove":
            st.warning("Word vectors are in fallback mode. Run `python setup_data.py` to view 100D SVD / PCA geometry.")
        else:
            c_svd = engine.get("corpus_svd")
            if c_svd:
                with st.expander(f"Full Vocabulary Corpus SVD Spectrum — V ∈ R^({len(engine['words']):,} × {V.shape[1]})", expanded=True):
                    st.markdown(
                        "Offline preprocessing (`setup_data.py`) centers the raw GloVe matrix $X$, removes the top-2 "
                        "anisotropic principal directions via orthogonal projection $P = I - W_2^T W_2$, and L2-normalizes each row."
                    )
                    cols_svd = {
                        "Rank i": [f"σ_{i + 1}" for i in range(len(c_svd["post_svd_top5"]))],
                        "Cleaned Matrix V Singular Value σ_i": c_svd["post_svd_top5"],
                        "Share of Total Energy %": [f"{v:.2f}%" for v in c_svd["post_var_top5"]],
                    }
                    if c_svd.get("pre_svd_top5"):
                        cols_svd["Pre-Projection σ_i (Raw GloVe)"] = c_svd["pre_svd_top5"]
                    st.dataframe(cols_svd, use_container_width=True, hide_index=True)

            order = np.argsort(-ctx["adj_sims"])
            nb_words = []
            for idx_w in order:
                w = engine["words"][idx_w]
                if w != ctx["target"] and w not in non_exact_guesses:
                    nb_words.append(w)
                if len(nb_words) >= 8:
                    break

            cloud_vecs = [v_t, v_c]
            cloud_meta = [
                {"label": target_display, "kind": "target"},
                {"label": "Centroid v_c", "kind": "centroid"},
            ]
            for w in nb_words:
                cloud_vecs.append(V[w2i[w]].astype(np.float64))
                cloud_meta.append({"label": "neighbor" if hide_target else w, "kind": "neighbor"})
            for idx_g, w in enumerate(non_exact_guesses):
                g_row = next((x for x in scored_rows if x["word"] == w), None)
                h_val = g_row["heat"] if g_row else 0
                col = "#FF4D4D" if h_val >= 83 else ("#FF8200" if h_val >= 68 else ("#FFD166" if h_val >= 50 else "#00E8FF"))
                cloud_vecs.append(get_phrase_vec(engine, w))
                cloud_meta.append({"label": f"{idx_g + 1}. {w} ({h_val})", "kind": "guess", "color": col})

            X_cloud = np.vstack(cloud_vecs)
            pca_res = pca_2d_transform(X_cloud)
            ev = pca_res["eigenvalues"]
            vr = pca_res["var_ratio"] * 100.0

            e1, e2, e3 = st.columns(3)
            e1.metric("Eigenvalue λ₁ (PC1)", f"{ev[0]:.5f} ({vr[0]:.1f}%)")
            e2.metric("Eigenvalue λ₂ (PC2)", f"{ev[1]:.5f} ({vr[1]:.1f}%)" if len(ev) > 1 else "0")
            e3.metric("2D Variance Preserved", f"{float(np.sum(vr[:2])):.1f}%")

            pts = []
            for meta, xy in zip(cloud_meta, pca_res["coords_2d"]):
                pts.append({**meta, "x": float(xy[0]), "y": float(xy[1])})
            st.markdown(render_pca_svg(pts, float(vr[0]), float(vr[1]) if len(vr) > 1 else 0.0), unsafe_allow_html=True)

            top_k = min(6, len(ev))
            st.markdown("**Local Cloud Covariance Eigenvalue Spectrum ($C = \\frac{1}{m-1} X_c^T X_c$):**")
            st.dataframe({
                "Component": [f"PC{i + 1} (w_{i + 1})" for i in range(top_k)],
                "Eigenvalue λ_i": [round(float(ev[i]), 5) for i in range(top_k)],
                "Singular Value σ_i": [round(float(math.sqrt(ev[i] * max(len(cloud_vecs) - 1, 1))), 5) for i in range(top_k)],
                "Variance %": [f"{vr[i]:.2f}%" for i in range(top_k)],
                "Cumulative %": [f"{float(np.sum(vr[:i + 1])):.2f}%" for i in range(top_k)],
            }, use_container_width=True, hide_index=True)

        st.divider()
        st.subheader("Sample Computation Report (Ready for LE2 Documentation)")
        md_report = build_sample_computation_md(target_display, ctx["category"], scored_rows, ne_res, pca_res)
        st.download_button(
            "⬇ Download Sample Computation (.md)",
            data=md_report,
            file_name=f"forguess_sample_{ctx['target'] if not hide_target else 'round'}.md",
            mime="text/markdown",
        )
        with st.expander("Preview / Copy Sample Computation Markdown"):
            st.code(md_report, language="markdown")


# ===========================================================================
# 4. NATIVE WEB / FASTAPI JSON PAYLOAD BUILDER (FOR VERCEL WITHOUT STREAMLIT)
# ===========================================================================
def build_lab_payload(engine: dict, build_ctx_fn, score_guess_fn, tiers: list, ss, params: dict | None = None) -> dict:
    """Build complete JSON data for all 5 tabs of the native HTML Linear Algebra Lab."""
    p = params if isinstance(params, dict) else {}
    ret_phase = str(ss.get("lab_return", "home") or "home")
    game = ss.get("game")
    active_round = ss.get("round")
    sel_override = ss.get("lab_selected_round")

    clues = engine["clues"]
    V = engine["V"]
    w2i = engine["w2i"]
    n_vocab = len(engine["words"])
    n_targets_total = sum(len(c["targets"]) for c in clues)
    n_synth = int(engine.get("synthetic_count", 0) or 0)

    mode = "sandbox"
    ctx = None
    guess_words = []
    hide_target = False
    round_options = []
    selected_round_idx = 0
    round_result_badge = ""
    sandbox_cat_idx = 0
    sandbox_target = clues[0]["targets"][0]
    sandbox_seq_text = ""

    # Determine source context: override round -> live play -> completed round -> final run -> sandbox
    req_ridx = p.get("round_idx")
    if sel_override is not None and game and game.get("results") and 0 <= int(sel_override) < len(game["results"]):
        res_list = game["results"]
        selected_round_idx = int(req_ridx) if (req_ridx is not None and 0 <= int(req_ridx) < len(res_list)) else int(sel_override)
        mode = "run_round"
    elif ret_phase == "final" and game and game.get("results"):
        res_list = game["results"]
        selected_round_idx = int(req_ridx) if (req_ridx is not None and 0 <= int(req_ridx) < len(res_list)) else 0
        mode = "run_round"
    elif ret_phase in ("reveal", "play") and active_round is not None and ss.get("ctx") is not None:
        mode = "live"
    elif ret_phase in ("result", "powerup") and active_round is not None and ss.get("ctx") is not None:
        mode = "completed"
    else:
        mode = "sandbox"

    if mode == "run_round":
        res_list = game["results"]
        round_options = [
            {
                "idx": i,
                "label": f"Round {i + 1}: {r['target'].upper()} ({r['category']}) — {len(r.get('guess_words', []))} guesses",
            }
            for i, r in enumerate(res_list)
        ]
        chosen_r = res_list[selected_round_idx]
        ci_found = 0
        for ci, c_obj in enumerate(clues):
            if chosen_r["target"] in c_obj["targets"]:
                ci_found = ci
                break
        ctx = build_ctx_fn(engine, ci_found, chosen_r["target"])
        guess_words = [w for w in chosen_r.get("guess_words", []) if get_phrase_vec(engine, w) is not None]
        round_result_badge = "FORGED" if chosen_r["solved"] else f"Heat {chosen_r['best_heat']}"
    elif mode == "live":
        ctx = ss.ctx
        guess_words = [g["word"] for g in active_round["guesses"] if get_phrase_vec(engine, g["word"]) is not None]
        hide_target = not bool(p.get("reveal_live", False))
        round_result_badge = f"Round {(game['idx'] + 1) if game else 1} · {len(guess_words)} guesses (Paused)"
    elif mode == "completed":
        ctx = ss.ctx
        guess_words = [g["word"] for g in active_round["guesses"] if get_phrase_vec(engine, g["word"]) is not None]
        round_result_badge = "FORGED" if active_round.get("solved") else f"Heat {active_round.get('best_heat', 0)}"
    else:
        try:
            sandbox_cat_idx = max(0, min(len(clues) - 1, int(p.get("cat_idx", 0))))
        except Exception:
            sandbox_cat_idx = 0
        c_targets = clues[sandbox_cat_idx]["targets"]
        req_tgt = str(p.get("target_word", "") or "")
        sandbox_target = req_tgt if req_tgt in c_targets else c_targets[0]
        ctx = build_ctx_fn(engine, sandbox_cat_idx, sandbox_target)
        default_sample = ", ".join((ctx["desc"][:2] + ctx["core"][:1] + ["metal"])[:4])
        if p.get("custom_seq") is not None and str(p.get("cat_idx", "")) == str(sandbox_cat_idx) and (not req_tgt or req_tgt == sandbox_target):
            sandbox_seq_text = str(p.get("custom_seq"))
        else:
            sandbox_seq_text = default_sample
        raw_tokens = [tok.strip().lower() for tok in sandbox_seq_text.split(",") if tok.strip()]
        seen_g = set()
        for tok in raw_tokens:
            if get_phrase_vec(engine, tok) is not None and tok != ctx["target"] and tok not in seen_g:
                guess_words.append(tok)
                seen_g.add(tok)

    target_display = "TARGET [HIDDEN]" if hide_target else ctx["target"].upper()
    v_t = ctx["v_t"].astype(np.float64) if ctx.get("v_t") is not None else get_phrase_vec(engine, ctx["target"])
    v_c = ctx.get("v_c", v_t)
    sim_mean = float(ctx.get("sim_mean", 0.0))
    sim_std = max(float(ctx.get("sim_std", 0.12)), 1e-6)

    scored_rows = []
    for w in guess_words:
        u = get_phrase_vec(engine, w)
        raw_c = float(np.dot(u, v_c)) if (u is not None and v_c is not None) else 0.0
        z_val = (raw_c - sim_mean) / sim_std if engine.get("status") == "glove" else None
        if w == ctx["target"]:
            scored_rows.append({
                "word": w, "dot": float(np.dot(u, v_t)), "nu": float(np.linalg.norm(u)),
                "nv": float(np.linalg.norm(v_t)), "cos": 1.0, "angle": 0.0,
                "dist": 0.0, "rank_t": 0, "z_val": z_val, "heat": 100, "tier": len(tiers) - 1,
                "relation": "exact", "tip": "Exact target vector",
            })
        else:
            row_s = dict(score_guess_fn(engine, ctx, w))
            row_s["z_val"] = z_val
            scored_rows.append(row_s)

    # Live word test
    test_word_raw = str(p.get("test_word", "") or "").strip().lower()
    test_result = None
    if test_word_raw:
        u_t = get_phrase_vec(engine, test_word_raw)
        if u_t is not None:
            if test_word_raw == ctx["target"] and not hide_target:
                test_result = {
                    "ok": True, "exact": True, "word": test_word_raw,
                    "heat": 100, "tier_name": "Forged!", "dot": 1.0, "cos": 1.0,
                    "angle": 0.0, "dist": 0.0, "z_val": 0.0, "relation": "exact",
                }
            else:
                r_test = score_guess_fn(engine, ctx, test_word_raw)
                z_t = (float(np.dot(u_t, v_c)) - sim_mean) / sim_std if engine.get("status") == "glove" else 0.0
                test_result = {
                    "ok": True, "exact": False, "word": test_word_raw,
                    "heat": int(r_test["heat"]), "tier_name": tiers[r_test["tier"]][3],
                    "dot": round(float(r_test["dot"]), 4), "cos": round(float(r_test["cos"]), 4),
                    "angle": round(float(r_test["angle"]), 2), "dist": round(float(r_test["dist"]), 4),
                    "z_val": round(float(z_t), 2), "relation": r_test["relation"] or "vector",
                }
        else:
            test_result = {"ok": False, "word": test_word_raw, "error": f"“{test_word_raw}” is not in the {n_vocab:,}-word vocabulary."}

    # First 12 dims breakdown of latest guess
    comp_rows = []
    latest_w = ""
    if scored_rows:
        latest_w = scored_rows[-1]["word"]
        u_lat = get_phrase_vec(engine, latest_w)
        if u_lat is not None:
            for i in range(min(12, len(u_lat))):
                comp_rows.append({
                    "dim": f"x_{i + 1}",
                    "u": round(float(u_lat[i]), 4),
                    "v": round(float(v_t[i]), 4),
                    "prod": round(float(u_lat[i] * v_t[i]), 5),
                    "sqdiff": round(float((u_lat[i] - v_t[i]) ** 2), 5),
                })

    nearest_neighbors = []
    if not hide_target and engine.get("status") == "glove" and "adj_sims" in ctx:
        order = np.argsort(-ctx["adj_sims"])
        nearest_neighbors = [engine["words"][int(i)] for i in order[:12]]

    # Gram matrix, Determinant, Inverse & RREF Normal Equations
    non_exact_guesses = [w for w in guess_words if w != ctx["target"]]
    ne_res = None
    gram_data = None
    rref_data = None
    if len(non_exact_guesses) >= 1:
        A_mat = np.column_stack([get_phrase_vec(engine, w) for w in non_exact_guesses])
        ne_res = solve_normal_equations(A_mat, v_t)
        k = len(non_exact_guesses)
        ident_err = float(np.linalg.norm(ne_res["G"] @ ne_res["G_inv"] - np.eye(k))) if (ne_res["invertible"] and ne_res["G_inv"] is not None) else None
        gram_data = {
            "k": k,
            "shape": f"{V.shape[1]} × {k}",
            "det": round(float(ne_res["det"]), 6),
            "rank": int(ne_res["rank"]),
            "invertible": bool(ne_res["invertible"]),
            "swaps": int(ne_res["swaps"]),
            "u_pivots": [round(float(x), 4) for x in ne_res["u_pivots"]],
            "G_text": format_matrix_md(ne_res["G"], row_labels=non_exact_guesses, col_labels=non_exact_guesses),
            "U_text": format_matrix_md(ne_res["U"], row_labels=[f"R{i+1}" for i in range(k)]),
            "G_inv_text": format_matrix_md(ne_res["G_inv"], row_labels=non_exact_guesses, col_labels=non_exact_guesses) if (ne_res["invertible"] and ne_res["G_inv"] is not None) else "",
            "ident_err": f"{ident_err:.2e}" if ident_err is not None else "",
        }
        col_lbls = non_exact_guesses + ["Aᵀv_t"]
        row_lbls = [f"R{i+1}" for i in range(k)]
        rref_data = {
            "k": k,
            "proj_cos": round(float(ne_res["proj_cos"]), 4),
            "residual_norm": round(float(ne_res["residual_norm"]), 4),
            "ortho_check": f"{ne_res['ortho_check']:.2e}",
            "combo": " + ".join(f"({c:+.4f})·g_{w}" for c, w in zip(ne_res["coeffs"], non_exact_guesses)),
            "steps": [
                {
                    "idx": idx_s,
                    "op": stp["op"],
                    "text": format_matrix_md(stp["matrix"], row_labels=row_lbls, col_labels=col_lbls, aug_split=k),
                }
                for idx_s, stp in enumerate(ne_res["steps"])
            ],
        }

    # Eigenvalues, Corpus SVD & 2D PCA SVG
    pca_res = None
    pca_data = None
    if engine.get("status") == "glove" and "adj_sims" in ctx:
        order = np.argsort(-ctx["adj_sims"])
        nb_words = []
        for idx_w in order:
            w = engine["words"][int(idx_w)]
            if w != ctx["target"] and w not in non_exact_guesses:
                nb_words.append(w)
            if len(nb_words) >= 8:
                break
        cloud_vecs = [v_t, v_c]
        cloud_meta = [
            {"label": target_display, "kind": "target"},
            {"label": "Centroid v_c", "kind": "centroid"},
        ]
        for w in nb_words:
            cloud_vecs.append(V[w2i[w]].astype(np.float64))
            cloud_meta.append({"label": "neighbor" if hide_target else w, "kind": "neighbor"})
        for idx_g, w in enumerate(non_exact_guesses):
            g_row = next((x for x in scored_rows if x["word"] == w), None)
            h_val = g_row["heat"] if g_row else 0
            col = "#FF4D4D" if h_val >= 83 else ("#FF8200" if h_val >= 68 else ("#FFD166" if h_val >= 50 else "#00E8FF"))
            cloud_vecs.append(get_phrase_vec(engine, w))
            cloud_meta.append({"label": f"{idx_g + 1}. {w} ({h_val})", "kind": "guess", "color": col})
        X_cloud = np.vstack(cloud_vecs)
        pca_res = pca_2d_transform(X_cloud)
        ev = pca_res["eigenvalues"]
        vr = pca_res["var_ratio"] * 100.0
        pts = [{**meta, "x": float(xy[0]), "y": float(xy[1])} for meta, xy in zip(cloud_meta, pca_res["coords_2d"])]
        top_k = min(6, len(ev))
        pca_data = {
            "ev1": round(float(ev[0]), 5),
            "vr1": round(float(vr[0]), 1),
            "ev2": round(float(ev[1]), 5) if len(ev) > 1 else 0.0,
            "vr2": round(float(vr[1]), 1) if len(ev) > 1 else 0.0,
            "var2d": round(float(np.sum(vr[:2])), 1),
            "svg": render_pca_svg(pts, float(vr[0]), float(vr[1]) if len(vr) > 1 else 0.0),
            "corpus_svd": engine.get("corpus_svd"),
            "spectrum": [
                {
                    "comp": f"PC{i + 1} (w_{i + 1})",
                    "ev": round(float(ev[i]), 5),
                    "sv": round(float(math.sqrt(ev[i] * max(len(cloud_vecs) - 1, 1))), 5),
                    "vr": round(float(vr[i]), 2),
                    "cum": round(float(np.sum(vr[:i + 1])), 2),
                }
                for i in range(top_k)
            ],
        }

    md_report = build_sample_computation_md(target_display, ctx["category"], scored_rows, ne_res, pca_res)

    return {
        "mode": mode,
        "engine_status": engine.get("status", "fallback"),
        "n_vocab": n_vocab,
        "n_targets": n_targets_total,
        "n_synth": n_synth,
        "dim": int(V.shape[1]),
        "category": ctx["category"],
        "target_display": target_display,
        "hide_target": hide_target,
        "round_result_badge": round_result_badge,
        "round_options": round_options,
        "selected_round_idx": selected_round_idx,
        "sandbox": {
            "categories": [{"idx": i, "name": c["category"]} for i, c in enumerate(clues)] if mode == "sandbox" else [],
            "cat_idx": sandbox_cat_idx,
            "targets": list(clues[sandbox_cat_idx]["targets"]) if mode == "sandbox" else [],
            "target_word": sandbox_target,
            "custom_seq": sandbox_seq_text,
        },
        "metrics": {
            "dim": f"R^{V.shape[1]}",
            "vt_norm": round(float(np.linalg.norm(v_t)), 6),
            "cos_vt_vc": round(float(np.dot(v_t, v_c)), 4) if v_c is not None else 1.0,
        },
        "test_word": test_word_raw,
        "test_result": test_result,
        "scored_rows": [
            {
                "word": g["word"],
                "dot": round(float(g["dot"]), 4),
                "nu": round(float(g["nu"]), 4),
                "cos": round(float(g["cos"]), 4),
                "angle": round(float(g["angle"]), 2),
                "dist": round(float(g["dist"]), 4),
                "z_val": round(float(g["z_val"]), 2) if g.get("z_val") is not None else None,
                "rank_t": g.get("rank_t"),
                "heat": int(g["heat"]),
                "signal": g.get("relation") or "vector",
            }
            for g in scored_rows
        ],
        "latest_word": latest_w,
        "comp_rows": comp_rows,
        "desc": [] if hide_target else list(ctx.get("desc", [])),
        "nearest_neighbors": nearest_neighbors,
        "gram": gram_data,
        "rref": rref_data,
        "pca": pca_data,
        "md_report": md_report,
        "md_filename": f"forguess_sample_{ctx['target'] if not hide_target else 'round'}.md",
    }
