# Python Bindings for libsurvive on macOS

The Python bindings have been configured to work seamlessly with your venv!

## Quick Start

### 1. Activate your venv (REQUIRED)

```bash
# In fish shell:
source .venv/bin/activate.fish

# In bash/zsh:
source .venv/bin/activate
```

The activation script automatically sets `DYLD_LIBRARY_PATH` and `PYTHONPATH` for you!

### 2. Run your Python scripts

**Without USB devices (lighthouses only):**
```bash
python3 test-reading.py
```

**With USB trackers (requires sudo):**
```bash
sudo -E python3 test-reading.py
```

The `-E` flag preserves your environment variables when using sudo.

## What Was Fixed

1. **Plugin paths**: Modified `pysurvive_generated.py` to dynamically find the bin directory
2. **Library search**: Added bin directory to library search paths automatically  
3. **Venv integration**: Modified `.venv/bin/activate` and `.venv/bin/activate.fish` to export library paths
4. **Python path**: Added `.pth` file to site-packages for automatic module discovery

## Testing

**Simple test (no USB required):**
```bash
source .venv/bin/activate.fish  # or activate for bash
python3 -c "import pysurvive; print('✓ Success!')"
```

**Full test with trackers (USB required):**
```bash
source .venv/bin/activate.fish
sudo -E python3 test-reading.py
```

You should see:
```
Info: Loaded drivers: GlobalSceneSolver, HTCVive
Info: Adding tracked object WM0 from HTC
Info: Adding tracked object WM1 from HTC
b'LH0'
b'LH1'
```

## Troubleshooting

**"Cannot find any valid Poser/Disambiguator"**
- Make sure you activated the venv: `source .venv/bin/activate.fish`
- Check library path: `echo $DYLD_LIBRARY_PATH` should include `.../bin`

**"ModuleNotFoundError: No module named 'pysurvive'"**
- Activate the venv first
- Or run: `pip install -e bindings/python`

**Script hangs**
- This is normal - `actx.Running()` loops until Ctrl+C
- For testing, use a timeout or limited loop

## Tools Available

### 1. sensors-readout
Real-time terminal view of IMU and sensor data:
```bash
sudo ./bin/sensors-readout
```

### 2. survive-cli  
Basic tracking with console output:
```bash
sudo ./bin/survive-cli
```

### 3. Web Visualization
Browser-based 3D tracker view:
```bash
./start-websocketd.sh
# Then open: file:///Users/carlosdp/code/libsurvive/tools/viz/index.html
```

## Files Modified

- `.venv/bin/activate` - Added DYLD_LIBRARY_PATH/LD_LIBRARY_PATH exports
- `.venv/bin/activate.fish` - Added library path exports for fish shell
- `.venv/lib/python3.13/site-packages/libsurvive_paths.pth` - Auto-add bindings to Python path
- `bindings/python/pysurvive/pysurvive_generated.py` - Dynamic bin directory discovery
- `bindings/python/pysurvive/__init__.py` - Auto-configure paths (backup method)

All changes are in the venv, so they won't affect other projects!
