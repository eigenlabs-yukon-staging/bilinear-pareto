# -*- coding: utf-8 -*-
# Bilinear-Pareto protected checker.
#
# Verifies a submitted bilinear algorithm for multiplying two matrices of the
# pinned shape <n,m,p> (default <3,3,3>: multiply a 3x3 by a 3x3 matrix), and
# measures its two Pareto axes exactly:
#   mults = number of active bilinear products (the rank of the decomposition),
#   adds  = number of additions/subtractions the algorithm performs.
#
# A decomposition is R products. Product r is
#   P_r = ( sum_{i,k} U_r[i,k]*A[i,k] ) * ( sum_{k,j} V_r[k,j]*B[k,j] )
# and the output is
#   C[a,b] = sum_r W_r[a,b] * P_r.
# It is a correct matrix-multiplication algorithm iff, as a formal identity in
# the entries of A and B over any commutative ring, C[a,b] == sum_k A[a,k]*B[k,b].
# Because the identity is bilinear, this is an exact finite check on integer
# coefficients: the coefficient of the monomial A[i,k]*B[k',j] in C[a,b] is
#   sum_r W_r[a,b]*U_r[i,k]*V_r[k',j],
# which must be 1 when (a==i and k==k' and j==b) and 0 otherwise.
#
# Coefficients are restricted to {-1, 0, +1} (as in Strassen's and Laderman's
# algorithms), so "adds" is an honest additive-operation count:
#   input adds  = sum_r ( max(0, nnz(U_r)-1) + max(0, nnz(V_r)-1) )
#   output adds = sum_{a,b} max(0, (#products with W_r[a,b]!=0) - 1)
#   adds = input adds + output adds
# Scalar multiplications by +/-1 are free; there are no other scalars.
#
# Reads the submission's decomposition and its claimed (mults, adds) on stdin,
# recomputes both axes, and passes only when the identity holds, the coefficients
# are legal, and the claimed counts equal the measured counts. stdlib only; no network.
import json
import os
import sys


def _load_target():
    here = os.path.dirname(os.path.abspath(__file__))
    roots = ["/snapshot/files", here, os.path.dirname(here), os.getcwd()]
    seen = set()
    for root in roots:
        if not root or root in seen or not os.path.isdir(root):
            continue
        seen.add(root)
        for dirpath, _dirs, files in os.walk(root):
            if "target.json" in files:
                try:
                    with open(os.path.join(dirpath, "target.json"), "r", encoding="utf-8") as f:
                        return json.load(f)
                except (OSError, ValueError):
                    continue
    return None


def _is_matrix(mat, rows, cols):
    if not isinstance(mat, list) or len(mat) != rows:
        return False
    for row in mat:
        if not isinstance(row, list) or len(row) != cols:
            return False
        for x in row:
            if not isinstance(x, int) or isinstance(x, bool) or x not in (-1, 0, 1):
                return False
    return True


def _nnz(mat):
    return sum(1 for row in mat for x in row if x != 0)


def main():
    target = _load_target() or {}
    dims = target.get("dims", [3, 3, 3])
    n, m, p = int(dims[0]), int(dims[1]), int(dims[2])
    ref_mults = int(target.get("reference_mults", n * m * p))
    ref_adds = int(target.get("reference_adds", n * p * (m - 1)))

    fail = {
        "passed": False, "mults": ref_mults, "adds": ref_adds,
        "n_products": 0, "dims_ok": False, "coeffs_ok": False,
        "identity_ok": False, "counts_match": False,
        "reference_mults": ref_mults, "reference_adds": ref_adds,
    }

    try:
        data = json.load(sys.stdin)
    except Exception:
        print(json.dumps(fail))
        return

    sub_dims = data.get("dims", [n, m, p])
    dims_ok = (isinstance(sub_dims, list) and len(sub_dims) == 3
               and [int(sub_dims[0]), int(sub_dims[1]), int(sub_dims[2])] == [n, m, p])
    products = data.get("products", None)
    claimed_mults = data.get("mults", None)
    claimed_adds = data.get("adds", None)

    if not dims_ok or not isinstance(products, list) or len(products) == 0 or len(products) > 1000:
        fail["dims_ok"] = dims_ok
        print(json.dumps(fail))
        return

    # Validate every product's three coefficient matrices.
    U, V, W = [], [], []
    coeffs_ok = True
    for prod in products:
        if not isinstance(prod, dict):
            coeffs_ok = False
            break
        u, v, w = prod.get("u"), prod.get("v"), prod.get("w")
        if not (_is_matrix(u, n, m) and _is_matrix(v, m, p) and _is_matrix(w, n, p)):
            coeffs_ok = False
            break
        U.append(u)
        V.append(v)
        W.append(w)
    if not coeffs_ok:
        fail["dims_ok"] = True
        print(json.dumps(fail))
        return

    R = len(products)

    # Exact bilinear identity check.
    identity_ok = True
    for a in range(n):
        for b in range(p):
            for i in range(n):
                for k in range(m):
                    for kk in range(m):
                        for j in range(p):
                            coeff = 0
                            for r in range(R):
                                wab = W[r][a][b]
                                if wab == 0:
                                    continue
                                uik = U[r][i][k]
                                if uik == 0:
                                    continue
                                vkj = V[r][kk][j]
                                if vkj == 0:
                                    continue
                                coeff += wab * uik * vkj
                            want = 1 if (a == i and k == kk and j == b) else 0
                            if coeff != want:
                                identity_ok = False
                                break
                        if not identity_ok:
                            break
                    if not identity_ok:
                        break
                if not identity_ok:
                    break
            if not identity_ok:
                break
        if not identity_ok:
            break

    # Measure the two axes.
    mults = R
    input_adds = sum(max(0, _nnz(U[r]) - 1) + max(0, _nnz(V[r]) - 1) for r in range(R))
    output_adds = 0
    for a in range(n):
        for b in range(p):
            cnt = sum(1 for r in range(R) if W[r][a][b] != 0)
            output_adds += max(0, cnt - 1)
    adds = input_adds + output_adds

    counts_match = (
        isinstance(claimed_mults, int) and not isinstance(claimed_mults, bool) and claimed_mults == mults
        and isinstance(claimed_adds, int) and not isinstance(claimed_adds, bool) and claimed_adds == adds
    )

    passed = bool(identity_ok and coeffs_ok and counts_match)
    print(json.dumps({
        "passed": passed,
        "mults": mults if passed else ref_mults,
        "adds": adds if passed else ref_adds,
        "n_products": R,
        "dims_ok": True,
        "coeffs_ok": True,
        "identity_ok": identity_ok,
        "counts_match": counts_match,
        "reference_mults": ref_mults,
        "reference_adds": ref_adds,
    }))


if __name__ == "__main__":
    main()
