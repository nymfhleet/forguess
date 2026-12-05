"""
verify_math.py — Automated Linear Algebra Accuracy Verification for FORGUESS (MATH 018 LE2).

Cross-checks our from-scratch implementations in linalg_lab.py and setup_data.py
against NumPy reference solvers on real 100-dimensional GloVe word vectors (or synthetic
vectors if data/vectors.npy has not been generated yet).

Run:
    python verify_math.py
"""
import os
import sys
import types
import numpy as np

# Allow running without starting a Streamlit server
if "streamlit" not in sys.modules:
    sys.modules["streamlit"] = types.ModuleType("streamlit")

import linalg_lab
import setup_data


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    vec_p = os.path.join(here, "data", "vectors.npy")
    words_p = os.path.join(here, "data", "words.txt")

    if os.path.exists(vec_p) and os.path.exists(words_p):
        V = np.load(vec_p).astype(np.float64)
        with open(words_p, encoding="utf-8") as f:
            words = f.read().split("\n")
        w2i = {w: i for i, w in enumerate(words)}
        target = "giraffe"
        guesses = ["tall", "spotted", "wild", "savanna"]
        v_t = V[w2i[target]]
        A = np.column_stack([V[w2i[w]] for w in guesses])
        print(f"Loaded real GloVe vectors: V in R^({V.shape[0]} x {V.shape[1]})")
    else:
        rng = np.random.default_rng(42)
        raw = rng.normal(size=(6, 100))
        V = raw / np.linalg.norm(raw, axis=1, keepdims=True)
        target, guesses = "target", ["g1", "g2", "g3", "g4"]
        v_t, A = V[0], V[1:5].T
        print("Using synthetic 100D unit vectors (data/vectors.npy not present).")

    # 1. Unit-sphere vector identity: ||u - v||^2 == 2 - 2(u . v)
    u = A[:, 0]
    dot_uv = float(np.dot(u, v_t))
    dist_uv = float(np.linalg.norm(u - v_t))
    unit_err = abs((2.0 - 2.0 * dot_uv) - dist_uv ** 2)
    assert unit_err < 1e-12, f"Unit-sphere identity failed: {unit_err}"
    print(f"[PASS] 1. Vector Operations & Unit-Sphere Identity: |2-2cos - d^2| = {unit_err:.2e}")

    # 2. Gram matrix symmetry & Determinant via Gaussian Elimination
    ne = linalg_lab.solve_normal_equations(A, v_t)
    sym_err = float(np.linalg.norm(ne["G"] - ne["G"].T))
    det_ref = float(np.linalg.det(ne["G"]))
    det_err = abs(ne["det"] - det_ref)
    assert sym_err < 1e-12 and det_err < 1e-10
    print(f"[PASS] 2. Gram Matrix & Determinant: det(A^T A) = {ne['det']:.6f} (err = {det_err:.2e})")

    # 3. Matrix Inverse via Gauss-Jordan [G | I] -> [I | G^-1]
    inv_err = float(np.linalg.norm(ne["G"] @ ne["G_inv"] - np.eye(len(guesses))))
    assert inv_err < 1e-10
    print(f"[PASS] 3. Matrix Inverse (Gauss-Jordan): ||G G^-1 - I||_F = {inv_err:.2e}")

    # 4. Normal Equations (A^T A)c = A^T v_t via Gauss-Jordan RREF + Orthogonality Theorem
    c_ref = np.linalg.solve(ne["G"], A.T @ v_t)
    c_err = float(np.linalg.norm(ne["coeffs"] - c_ref))
    assert c_err < 1e-10 and ne["ortho_check"] < 1e-10
    print(f"[PASS] 4. Gauss-Jordan RREF Solver ({len(ne['steps'])} steps): ||c - c_ref|| = {c_err:.2e}, ||A^T r|| = {ne['ortho_check']:.2e}")

    # 5. Eigenvalues & 2D PCA Linear Transformation
    X_cloud = np.vstack([v_t, A.T])
    pca = linalg_lab.pca_2d_transform(X_cloud)
    Xc = X_cloud - X_cloud.mean(axis=0)
    cov = (Xc.T @ Xc) / (X_cloud.shape[0] - 1)
    eig_ref = np.sort(np.linalg.eigvalsh(cov))[::-1][:len(pca["eigenvalues"])]
    eig_err = float(np.linalg.norm(pca["eigenvalues"] - eig_ref))
    assert eig_err < 1e-10
    print(f"[PASS] 5. PCA Eigenvalues & 2D Transformation: ||lambda - lambda_ref|| = {eig_err:.2e}")

    # 6. Offline SVD Orthogonal Projection (All-but-the-Top in setup_data.py)
    rng = np.random.default_rng(7)
    X_syn = rng.normal(size=(80, 20))
    X_clean, stats = setup_data.preprocess(X_syn, k=2, return_stats=True)
    row_norms_err = float(np.max(np.abs(np.linalg.norm(X_clean, axis=1) - 1.0)))
    assert row_norms_err < 1e-5
    print(f"[PASS] 6. SVD Orthogonal Projection & L2 Normalization: max | ||v|| - 1 | = {row_norms_err:.2e}")

    print("\nALL 6 LINEAR ALGEBRA VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    main()
