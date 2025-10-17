import os
import platform
import subprocess

from skbuild import setup

this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()


def _compute_version() -> str:
    # Environment overrides if provided by CI or user
    for key in ("PYPI_VERSION", "VERSION", "SETUPTOOLS_SCM_PRETEND_VERSION"):
        v = os.environ.get(key)
        if v:
            return v

    # Prefer tagged descriptions when available
    try:
        out = subprocess.check_output(["git", "describe", "--tags", "--long"], stderr=subprocess.DEVNULL)
        v = out.strip().decode("utf-8")
        v = v.lstrip("v").replace("-", ".")
        if ".g" in v:
            v = v[:v.rfind(".g")]
        return v
    except Exception:
        # Fallback to short commit sha if possible, otherwise a safe default
        try:
            sha = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], stderr=subprocess.DEVNULL).strip().decode("utf-8")
            return f"0.0.0.dev0+{sha}"
        except Exception:
            return "0.0.0"

version = _compute_version()

pysurvive_path = this_directory + '/bindings/python/pysurvive/'
cmake_args = [
    '-DPYTHON_GENERATED_DIR="' + pysurvive_path + '"',
    "-DDOWNLOAD_EIGEN=ON",
    "-DUSE_EIGEN=ON",
    "-DBUILD_APPLICATIONS=OFF",
    "-DLIB_INSTALL_DIR=bindings/python/pysurvive/",
]

if platform.system() != 'Windows':
    cmake_args.append('-DUSE_EIGEN=ON')

# On Linux, prefer a minimal core build to avoid optional system deps
if platform.system() == 'Linux':
    cmake_args.append('-DDO_CORE_BUILD=ON')
    cmake_args.append('-DBUILD_STATIC=OFF')

description = """Libsurvive is a set of tools and libraries that enable 6 DoF tracking
 on lighthouse and vive based systems that is completely open source and can run on
 any device. It currently supports both SteamVR 1.0 and SteamVR 2.0 generation of
 devices and should support any tracked object commercially available."""

setup(name='pysurvive',
      version=version,
      long_description=long_description,
      long_description_content_type='text/markdown',
      description=description,
      url='https://github.com/cntools/libsurvive',
      packages=['pysurvive'],
      package_dir={'pysurvive': 'bindings/python/pysurvive'},
      package_data={'pysurvive': ['images/*']},
      install_requires=['gooey'],
      include_package_data=False,
      license='MIT',
      cmake_args=cmake_args
      )
