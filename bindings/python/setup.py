#!/usr/bin/env python3
"""
Setup script for pysurvive - Python bindings for libsurvive
"""
import os
import sys
from pathlib import Path

# Get the libsurvive root and bin directories
SCRIPT_DIR = Path(__file__).parent.absolute()
LIBSURVIVE_ROOT = SCRIPT_DIR.parent.parent
BIN_DIR = LIBSURVIVE_ROOT / 'bin'

print(f"libsurvive root: {LIBSURVIVE_ROOT}")
print(f"bin directory: {BIN_DIR}")

if not BIN_DIR.exists():
    print(f"ERROR: bin directory not found at {BIN_DIR}")
    print("Please build libsurvive first with: cd bin && cmake .. && make")
    sys.exit(1)

# Check for libsurvive library
lib_pattern = "libsurvive*.dylib" if sys.platform == "darwin" else "libsurvive*.so"
lib_files = list(BIN_DIR.glob(lib_pattern))

if not lib_files:
    print(f"ERROR: No libsurvive library found in {BIN_DIR}")
    print(f"Looking for: {lib_pattern}")
    sys.exit(1)

print(f"Found libsurvive: {lib_files[0].name}")

# Create a wrapper script that sets environment variables
wrapper_script = """#!/usr/bin/env python3
import os
import sys

# Auto-configure library paths for libsurvive
_LIBSURVIVE_BIN = "{bin_dir}"

if sys.platform == 'darwin':
    os.environ.setdefault('DYLD_LIBRARY_PATH', _LIBSURVIVE_BIN)
elif sys.platform.startswith('linux'):
    os.environ.setdefault('LD_LIBRARY_PATH', _LIBSURVIVE_BIN)

# Add pysurvive to Python path
sys.path.insert(0, "{python_dir}")

if __name__ == '__main__':
    import pysurvive
    # Re-exec the target script
    if len(sys.argv) > 1:
        script_file = sys.argv[1]
        sys.argv = sys.argv[1:]  # Remove wrapper from args
        with open(script_file) as f:
            exec(f.read(), {{'__name__': '__main__', '__file__': script_file}})
    else:
        print("Usage: pysurvive-run <script.py>")
        print("This wrapper automatically sets up library paths for libsurvive")
""".format(bin_dir=BIN_DIR, python_dir=SCRIPT_DIR)

wrapper_path = BIN_DIR / 'pysurvive-run'
with open(wrapper_path, 'w') as f:
    f.write(wrapper_script)

os.chmod(wrapper_path, 0o755)

print(f"\n✓ Created wrapper script: {wrapper_path}")
print(f"\nTo run Python scripts with libsurvive:")
print(f"  {wrapper_path} your_script.py")
print(f"\nOr manually:")
print(f"  export DYLD_LIBRARY_PATH={BIN_DIR}:$DYLD_LIBRARY_PATH")
print(f"  export PYTHONPATH={SCRIPT_DIR}:$PYTHONPATH")
print(f"  python3 your_script.py")
