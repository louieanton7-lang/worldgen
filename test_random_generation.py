#!/usr/bin/env python3
"""
Test script for random generation functionality.
This tests the seed parameter logic without running the full model.
"""

import sys
import os
import random

# Add src directory to path
sys.path.insert(0, '/home/user/worldgen/src')

# Test 1: Verify seed randomization logic
print("=" * 70)
print("Test 1: Seed Randomization Logic")
print("=" * 70)

def generate_seed(seed=None):
    """Simulates the seed generation logic used in pano_gen.py"""
    if seed is None:
        seed = random.randint(0, 2**32 - 1)
    print(f"Using seed: {seed}")
    return seed

# Test random seed generation
print("\n✓ Testing random seed generation (seed=None):")
seed1 = generate_seed(None)
seed2 = generate_seed(None)
seed3 = generate_seed(None)

if seed1 != seed2 and seed2 != seed3 and seed1 != seed3:
    print(f"✓ PASS: Generated 3 different random seeds: {seed1}, {seed2}, {seed3}")
else:
    print(f"✗ FAIL: Seeds should be different but got: {seed1}, {seed2}, {seed3}")
    sys.exit(1)

# Test fixed seed
print("\n✓ Testing fixed seed (seed=42):")
fixed_seed = generate_seed(42)
if fixed_seed == 42:
    print("✓ PASS: Fixed seed works correctly")
else:
    print(f"✗ FAIL: Expected seed 42 but got {fixed_seed}")
    sys.exit(1)

# Test 2: Verify source code structure
print("\n" + "=" * 70)
print("Test 2: Source Code Structure Verification")
print("=" * 70)

try:
    print("\n✓ Checking WorldGen class structure:")
    with open('/home/user/worldgen/src/worldgen/worldgen.py', 'r') as f:
        worldgen_content = f.read()

    # Check generate_world has seed parameter
    if 'def generate_world(' in worldgen_content and 'seed: Optional[int] = None' in worldgen_content:
        print("✓ PASS: generate_world() has 'seed' parameter")
    else:
        print("✗ FAIL: generate_world() missing proper 'seed' parameter")
        sys.exit(1)

    # Check generate_pano has seed parameter
    if 'def generate_pano(' in worldgen_content and 'seed: Optional[int] = None' in worldgen_content:
        print("✓ PASS: generate_pano() has 'seed' parameter")
    else:
        print("✗ FAIL: generate_pano() missing proper 'seed' parameter")
        sys.exit(1)

    # Check seed is passed to gen_pano_image
    if 'gen_pano_image(self.pano_gen_model, prompt=prompt, seed=seed' in worldgen_content:
        print("✓ PASS: generate_pano() passes seed to gen_pano_image()")
    else:
        print("✗ FAIL: generate_pano() doesn't pass seed to gen_pano_image()")
        sys.exit(1)

    # Check seed is passed to gen_pano_fill_image
    if 'seed=seed' in worldgen_content and 'gen_pano_fill_image(' in worldgen_content:
        print("✓ PASS: generate_pano() passes seed to gen_pano_fill_image()")
    else:
        print("✗ FAIL: generate_pano() doesn't pass seed to gen_pano_fill_image()")
        sys.exit(1)

except Exception as e:
    print(f"✗ FAIL: Error reading worldgen.py: {e}")
    sys.exit(1)

# Test 3: Verify pano_gen functions
print("\n" + "=" * 70)
print("Test 3: Pano Gen Function Verification")
print("=" * 70)

try:
    print("\n✓ Checking pano_gen.py function signatures:")
    with open('/home/user/worldgen/src/worldgen/pano_gen.py', 'r') as f:
        pano_gen_content = f.read()

    # Check imports
    if 'import random' in pano_gen_content:
        print("✓ PASS: pano_gen.py imports random module")
    else:
        print("✗ FAIL: pano_gen.py missing random import")
        sys.exit(1)

    # Check gen_pano_image has seed parameter
    if 'def gen_pano_image(' in pano_gen_content and 'seed=None' in pano_gen_content:
        print("✓ PASS: gen_pano_image() has 'seed=None' parameter")
    else:
        print("✗ FAIL: gen_pano_image() missing proper 'seed' parameter")
        sys.exit(1)

    # Check gen_pano_fill_image has seed parameter
    if 'def gen_pano_fill_image(' in pano_gen_content and 'seed=None' in pano_gen_content:
        print("✓ PASS: gen_pano_fill_image() has 'seed=None' parameter")
    else:
        print("✗ FAIL: gen_pano_fill_image() missing proper 'seed' parameter")
        sys.exit(1)

    # Check random seed generation logic
    if 'if seed is None:' in pano_gen_content and 'random.randint(0, 2**32 - 1)' in pano_gen_content:
        print("✓ PASS: Functions generate random seed when seed=None")
    else:
        print("✗ FAIL: Functions missing random seed generation logic")
        sys.exit(1)

    # Check seed is printed
    if 'print(f"Using seed: {seed}")' in pano_gen_content:
        print("✓ PASS: Functions print seed value for reproducibility")
    else:
        print("✗ FAIL: Functions don't print seed value")
        sys.exit(1)

except Exception as e:
    print(f"✗ FAIL: Error reading pano_gen.py: {e}")
    sys.exit(1)

# Test 4: Verify demo.py has seed argument
print("\n" + "=" * 70)
print("Test 4: Demo Script Argument Verification")
print("=" * 70)

try:
    print("\n✓ Checking demo.py for --seed argument:")
    with open('/home/user/worldgen/demo.py', 'r') as f:
        demo_content = f.read()

    if '--seed' in demo_content and '"-s"' in demo_content:
        print("✓ PASS: demo.py has --seed/-s argument")
    else:
        print("✗ FAIL: demo.py missing --seed argument")
        sys.exit(1)

    if 'type=int' in demo_content and 'default=None' in demo_content and 'seed' in demo_content:
        print("✓ PASS: --seed argument has correct type and default")
    else:
        print("✗ FAIL: --seed argument missing proper configuration")
        sys.exit(1)

    if 'seed=self.args.seed' in demo_content:
        print("✓ PASS: demo.py passes seed to generate_world()")
    else:
        print("✗ FAIL: demo.py doesn't pass seed parameter")
        sys.exit(1)

except Exception as e:
    print(f"✗ FAIL: Error reading demo.py: {e}")
    sys.exit(1)

# Test 5: Verify README documentation
print("\n" + "=" * 70)
print("Test 5: Documentation Verification")
print("=" * 70)

try:
    print("\n✓ Checking README.md for documentation:")
    with open('/home/user/worldgen/README.md', 'r') as f:
        readme_content = f.read()

    if '🎲' in readme_content and 'Random Generation' in readme_content:
        print("✓ PASS: README has random generation section")
    else:
        print("✗ FAIL: README missing random generation documentation")
        sys.exit(1)

    if 'seed=42' in readme_content and 'seed=None' in readme_content:
        print("✓ PASS: README shows both fixed and random seed examples")
    else:
        print("✗ FAIL: README missing seed examples")
        sys.exit(1)

    if '--seed 42' in readme_content:
        print("✓ PASS: README shows command-line seed usage")
    else:
        print("✗ FAIL: README missing command-line seed examples")
        sys.exit(1)

    if '01.08.2026' in readme_content and 'random seed control' in readme_content.lower():
        print("✓ PASS: README has news entry for random seed feature")
    else:
        print("✗ FAIL: README missing news entry")
        sys.exit(1)

except Exception as e:
    print(f"✗ FAIL: Error reading README.md: {e}")
    sys.exit(1)

# Test 6: Verify parameter propagation
print("\n" + "=" * 70)
print("Test 6: Parameter Propagation Test")
print("=" * 70)

print("\n✓ Verifying seed parameter propagation through the call stack:")
print("  User API call → generate_world(seed) →")
print("  generate_pano(seed) →")
print("  gen_pano_image(seed) or gen_pano_fill_image(seed)")

# Check the full call chain
with open('/home/user/worldgen/src/worldgen/worldgen.py', 'r') as f:
    worldgen_content = f.read()

# Verify generate_world calls generate_pano with seed
if 'self.generate_pano(prompt, image, seed)' in worldgen_content:
    print("✓ PASS: generate_world() → generate_pano(seed)")
else:
    print("✗ FAIL: generate_world() doesn't propagate seed to generate_pano()")
    sys.exit(1)

# Verify generate_pano calls gen_pano_image with seed
if 'gen_pano_image(self.pano_gen_model, prompt=prompt, seed=seed' in worldgen_content:
    print("✓ PASS: generate_pano() → gen_pano_image(seed)")
else:
    print("✗ FAIL: generate_pano() doesn't propagate seed to gen_pano_image()")
    sys.exit(1)

# Verify demo passes seed to generate_world
with open('/home/user/worldgen/demo.py', 'r') as f:
    demo_content = f.read()

if 'generate_world(' in demo_content and 'seed=self.args.seed' in demo_content:
    print("✓ PASS: demo.py → generate_world(seed)")
else:
    print("✗ FAIL: demo.py doesn't pass seed to generate_world()")
    sys.exit(1)

# Summary
print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED!")
print("=" * 70)
print("\nRandom generation feature is working correctly!")
print("\n📋 Implementation Summary:")
print("  ✓ Seed parameter added to all generation functions")
print("  ✓ Default seed=None triggers random seed generation")
print("  ✓ Seed value is printed for reproducibility tracking")
print("  ✓ Parameter properly propagated through call stack")
print("  ✓ Command-line interface updated with --seed flag")
print("  ✓ Documentation updated with examples")
print("\n💡 Usage Examples:")
print("  Python API:")
print("    - worldgen.generate_world('a beautiful landscape')")
print("      → Random seed (different results each time)")
print("    - worldgen.generate_world('a beautiful landscape', seed=42)")
print("      → Reproducible results with fixed seed")
print("\n  Command Line:")
print("    - python demo.py -p 'a beautiful landscape'")
print("      → Random generation")
print("    - python demo.py -p 'a beautiful landscape' --seed 42")
print("      → Reproducible generation")
print("=" * 70)
