# Self-Supervised Representation Learning - Theorem Proofs

This directory contains complete proofs for Theorems 3 and 5 from the paper on linear separation capacity of self-supervised representation learning.

## Files Created

### 1. `proofs.py`
Main Python module implementing the `prove_theorem(theorem_id, context)` function.

**Usage:**
```python
from proofs import prove_theorem

# Get Theorem 3 proof (no augmentation, dimension d)
proof_3 = prove_theorem(3, {})

# Get Theorem 5 proof (with augmentation, dimension d_s)
proof_5 = prove_theorem(5, {})
```

### 2. `theorem3_proof.txt`
Complete plain-text proof of Theorem 3: Information-theoretic lower bound without augmentation.

**Key Result:** δ(M) ≥ b(log n / n)^(1/d)

**Structure:**
- Step 1: Hypothesis Construction (H₀ vs H₁)
- Step 2: Chi-square Divergence Computation
- Step 3: Minimax Lower Bound via Fano Inequality

### 3. `theorem5_proof.txt`
Complete plain-text proof of Theorem 5: Information-theoretic lower bound with augmentation.

**Key Result:** δ(M) ≥ b(log n / n)^(1/d_s)

**Structure:**
- Step 1: Hypothesis Construction with Augmentation (fiber observations)
- Step 2: Chi-square Divergence with Fiber Observations
- Step 3: Minimax Lower Bound

### 4. `proof_output.json`
JSON file containing both proofs with keys:
- `"theorem_3"`: Full text of Theorem 3 proof
- `"theorem_5"`: Full text of Theorem 5 proof

## Key Insights

### Theorem 3 (No Augmentation)
- Operates on individual point observations X₁, ..., Xₙ
- Effective dimension: d (full manifold dimension)
- Separation requirement: δ(M) ≫ (log n / n)^(1/d)

### Theorem 5 (With Augmentation)
- Operates on fiber observations M(φ₁), ..., M(φₙ)
- Effective dimension: d_s (semantic/invariant dimension)
- Separation requirement: δ(M) ≫ (log n / n)^(1/d_s)
- **Improvement:** Since d = d_s + d_v and d_v > 0, we have 1/d_s > 1/d
  - This allows separation at smaller distances
  - Benefit increases with nuisance dimension d_v

## Mathematical Framework

Both proofs use the **fuzzy hypothesis testing** framework:

1. **Null Hypothesis H₀:** Data from single manifold
2. **Alternative Family {H₁,ℓ}:** Multiple separated manifold configurations
3. **Chi-square Divergence:** Control χ²(P₁^⊗n, P₀^⊗n) 
4. **Fano-type Inequality:** β_max ≥ 1 - α - √(χ²)/√|L|
5. **Geometric Constraint:** |L| ≤ (1/δ)^d for dimension d
6. **Critical Threshold:** Balance information and geometric constraints

## Verification

Run tests:
```bash
python3 proofs.py
```

All tests validate:
- Function returns correct proofs
- Proofs contain required sections
- Correct mathematical scaling
- Error handling for invalid theorem_id
