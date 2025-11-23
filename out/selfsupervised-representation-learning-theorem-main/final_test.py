#!/usr/bin/env python3
"""
Final comprehensive test of the proof system.
"""
import json
import sys

def test_prove_theorem_function():
    """Test the prove_theorem function with both theorem IDs."""
    from proofs import prove_theorem
    
    print("\n" + "="*80)
    print("TESTING prove_theorem() FUNCTION")
    print("="*80)
    
    # Test Theorem 3
    print("\n1. Testing prove_theorem(3, {})...")
    try:
        proof_3 = prove_theorem(3, {})
        assert len(proof_3) > 1000, "Proof 3 too short"
        assert "STEP 1:" in proof_3, "Missing STEP 1"
        assert "STEP 2:" in proof_3, "Missing STEP 2"
        assert "STEP 3:" in proof_3, "Missing STEP 3"
        assert "STEP 4:" in proof_3, "Missing STEP 4"
        assert "(log n / n)^(1/d)" in proof_3 or "(log n/n)^(1/d)" in proof_3, "Missing rate formula"
        print("   ✓ Theorem 3 proof generated successfully")
        print(f"   ✓ Length: {len(proof_3)} characters")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test Theorem 5
    print("\n2. Testing prove_theorem(5, {})...")
    try:
        proof_5 = prove_theorem(5, {})
        assert len(proof_5) > 1000, "Proof 5 too short"
        assert "STEP 1:" in proof_5, "Missing STEP 1"
        assert "STEP 2:" in proof_5, "Missing STEP 2"
        assert "STEP 3:" in proof_5, "Missing STEP 3"
        assert "STEP 4:" in proof_5, "Missing STEP 4"
        assert "(log n / n)^(1/d_s)" in proof_5 or "(log n/n)^(1/d_s)" in proof_5, "Missing rate formula"
        assert "fiber" in proof_5.lower(), "Missing fiber discussion"
        print("   ✓ Theorem 5 proof generated successfully")
        print(f"   ✓ Length: {len(proof_5)} characters")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test with context
    print("\n3. Testing with context parameters...")
    try:
        context = {"alpha": 0.05, "n": 1000, "d": 5}
        proof_3_ctx = prove_theorem(3, context)
        assert len(proof_3_ctx) == len(proof_3), "Context shouldn't change proof"
        print("   ✓ Context parameter handled correctly")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test invalid theorem_id
    print("\n4. Testing error handling...")
    try:
        prove_theorem(99, {})
        print("   ✗ Should have raised ValueError")
        return False
    except ValueError as e:
        print(f"   ✓ Correctly raised ValueError: {e}")
    except Exception as e:
        print(f"   ✗ Unexpected error: {e}")
        return False
    
    return True

def test_output_files():
    """Test that all output files are correct."""
    print("\n" + "="*80)
    print("TESTING OUTPUT FILES")
    print("="*80)
    
    # Test theorem3_proof.txt
    print("\n1. Testing theorem3_proof.txt...")
    try:
        with open('theorem3_proof.txt', 'r') as f:
            content = f.read()
        assert len(content) > 1000, "File too short"
        assert "Theorem 3" in content or "THEOREM 3" in content, "Wrong theorem"
        print(f"   ✓ File exists and is valid ({len(content)} characters)")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test theorem5_proof.txt
    print("\n2. Testing theorem5_proof.txt...")
    try:
        with open('theorem5_proof.txt', 'r') as f:
            content = f.read()
        assert len(content) > 1000, "File too short"
        assert "Theorem 5" in content or "THEOREM 5" in content, "Wrong theorem"
        print(f"   ✓ File exists and is valid ({len(content)} characters)")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    # Test proof_output.json
    print("\n3. Testing proof_output.json...")
    try:
        with open('proof_output.json', 'r') as f:
            data = json.load(f)
        assert "theorem_3" in data, "Missing theorem_3 key"
        assert "theorem_5" in data, "Missing theorem_5 key"
        assert len(data["theorem_3"]) > 1000, "Theorem 3 proof too short"
        assert len(data["theorem_5"]) > 1000, "Theorem 5 proof too short"
        print(f"   ✓ JSON file is valid")
        print(f"   ✓ theorem_3: {len(data['theorem_3'])} characters")
        print(f"   ✓ theorem_5: {len(data['theorem_5'])} characters")
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return False
    
    return True

def test_proof_content():
    """Test specific content requirements."""
    print("\n" + "="*80)
    print("TESTING PROOF CONTENT")
    print("="*80)
    
    from proofs import prove_theorem
    
    proof_3 = prove_theorem(3, {})
    proof_5 = prove_theorem(5, {})
    
    # Check Theorem 3 content
    print("\n1. Checking Theorem 3 content requirements...")
    checks = [
        ("H₀ hypothesis", "H₀" in proof_3),
        ("H₁ hypothesis", "H₁" in proof_3),
        ("Chi-square divergence", "χ²" in proof_3 or "chi-square" in proof_3.lower()),
        ("Dimension d", "dimension d" in proof_3.lower()),
        ("Rate formula", "(log n" in proof_3 and "1/d)" in proof_3),
        ("Minimax/testing", "test" in proof_3.lower() and "error" in proof_3.lower()),
        ("Type II error", "type ii error" in proof_3.lower() or "type-ii error" in proof_3.lower()),
    ]
    
    all_passed = True
    for name, passed in checks:
        status = "✓" if passed else "✗"
        print(f"   {status} {name}")
        if not passed:
            all_passed = False
    
    # Check Theorem 5 content
    print("\n2. Checking Theorem 5 content requirements...")
    checks = [
        ("H₀ hypothesis", "H₀" in proof_5),
        ("H₁ hypothesis", "H₁" in proof_5),
        ("Chi-square divergence", "χ²" in proof_5 or "chi-square" in proof_5.lower()),
        ("Dimension d_s", "d_s" in proof_5 or "d_{s}" in proof_5),
        ("Rate formula", "(log n" in proof_5 and "1/d_s)" in proof_5),
        ("Fiber structure", "fiber" in proof_5.lower()),
        ("Augmentation", "augmentation" in proof_5.lower()),
        ("Semantic manifold", "semantic" in proof_5.lower()),
    ]
    
    for name, passed in checks:
        status = "✓" if passed else "✗"
        print(f"   {status} {name}")
        if not passed:
            all_passed = False
    
    return all_passed

def main():
    """Run all tests."""
    print("="*80)
    print("FINAL COMPREHENSIVE TEST SUITE")
    print("="*80)
    
    results = []
    
    # Run tests
    results.append(("prove_theorem() function", test_prove_theorem_function()))
    results.append(("Output files", test_output_files()))
    results.append(("Proof content", test_proof_content()))
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    all_passed = True
    for name, passed in results:
        status = "PASSED ✓" if passed else "FAILED ✗"
        print(f"{name:.<50} {status}")
        if not passed:
            all_passed = False
    
    print("="*80)
    if all_passed:
        print("ALL TESTS PASSED ✓✓✓")
        print("="*80)
        return 0
    else:
        print("SOME TESTS FAILED ✗")
        print("="*80)
        return 1

if __name__ == "__main__":
    sys.exit(main())
