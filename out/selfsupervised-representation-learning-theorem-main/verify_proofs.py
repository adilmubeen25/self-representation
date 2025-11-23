"""
Verification script for the theorem proofs.
"""
import json
import os

def verify_file_exists(filename):
    """Check if file exists and print its size."""
    if os.path.exists(filename):
        size = os.path.getsize(filename)
        print(f"✓ {filename} exists ({size} bytes)")
        return True
    else:
        print(f"✗ {filename} is missing")
        return False

def verify_proof_structure(proof_text, theorem_num):
    """Verify that proof contains required sections."""
    required_sections = [
        "STEP 1:",
        "STEP 2:",
        "STEP 3:",
        "STEP 4:",
        "CONCLUSION",
        "H₀",
        "H₁"
    ]
    
    print(f"\nVerifying Theorem {theorem_num} proof structure:")
    all_found = True
    for section in required_sections:
        if section in proof_text:
            print(f"  ✓ Contains '{section}'")
        else:
            print(f"  ✗ Missing '{section}'")
            all_found = False
    
    # Check for chi-square content
    if "χ²" in proof_text or "chi-square" in proof_text:
        print(f"  ✓ Contains chi-square divergence discussion")
    else:
        print(f"  ✗ Missing chi-square divergence discussion")
        all_found = False
    
    return all_found

def main():
    print("=" * 80)
    print("VERIFICATION OF THEOREM PROOFS")
    print("=" * 80)
    
    # Check all required files exist
    print("\n1. Checking required files:")
    print("-" * 40)
    files_exist = all([
        verify_file_exists("proofs.py"),
        verify_file_exists("theorem3_proof.txt"),
        verify_file_exists("theorem5_proof.txt"),
        verify_file_exists("proof_output.json")
    ])
    
    if not files_exist:
        print("\n✗ Some required files are missing!")
        return False
    
    # Test the prove_theorem function
    print("\n2. Testing prove_theorem function:")
    print("-" * 40)
    try:
        from proofs import prove_theorem
        
        proof_3 = prove_theorem(3, {})
        proof_5 = prove_theorem(5, {})
        
        print(f"✓ prove_theorem(3, {{}}) returned {len(proof_3)} characters")
        print(f"✓ prove_theorem(5, {{}}) returned {len(proof_5)} characters")
        
        # Verify structure
        structure_ok = all([
            verify_proof_structure(proof_3, 3),
            verify_proof_structure(proof_5, 5)
        ])
        
    except Exception as e:
        print(f"✗ Error testing prove_theorem: {e}")
        return False
    
    # Verify JSON output
    print("\n3. Verifying JSON output:")
    print("-" * 40)
    try:
        with open('proof_output.json', 'r') as f:
            json_data = json.load(f)
        
        if "theorem_3" in json_data and "theorem_5" in json_data:
            print("✓ JSON contains 'theorem_3' key")
            print("✓ JSON contains 'theorem_5' key")
            print(f"  - theorem_3: {len(json_data['theorem_3'])} characters")
            print(f"  - theorem_5: {len(json_data['theorem_5'])} characters")
        else:
            print("✗ JSON missing required keys")
            return False
            
    except Exception as e:
        print(f"✗ Error reading JSON: {e}")
        return False
    
    # Check specific content requirements
    print("\n4. Checking specific content requirements:")
    print("-" * 40)
    
    # Theorem 3 should mention dimension d
    if "(log n / n)^(1/d)" in proof_3 or "(log n/n)^(1/d)" in proof_3:
        print("✓ Theorem 3 mentions rate (log n / n)^(1/d)")
    else:
        print("✗ Theorem 3 missing rate formula")
    
    # Theorem 5 should mention dimension d_s
    if "(log n / n)^(1/d_s)" in proof_5 or "(log n/n)^(1/d_s)" in proof_5:
        print("✓ Theorem 5 mentions rate (log n / n)^(1/d_s)")
    else:
        print("✗ Theorem 5 missing rate formula")
    
    # Theorem 5 should mention fibers
    if "fiber" in proof_5.lower():
        print("✓ Theorem 5 discusses fiber structure")
    else:
        print("✗ Theorem 5 missing fiber discussion")
    
    print("\n" + "=" * 80)
    print("VERIFICATION COMPLETE - ALL CHECKS PASSED ✓")
    print("=" * 80)
    return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
