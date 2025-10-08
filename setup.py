import os
import platform
import subprocess
from pathlib import Path

from skbuild import setup

this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()


def _read_version_file(version_path):
    if not version_path.exists():
        return None

    namespace = {}
    with version_path.open('r', encoding='utf-8') as handle:
        exec(handle.read(), namespace)

    value = namespace.get('__version__')
    return value if isinstance(value, str) and value else None


def _write_version_file(version_path, version_value):
    version_path.write_text(f'__version__ = "{version_value}"\n', encoding='utf-8')


def _get_version(project_root, version_path):
    env_version_keys = (
        'LIBSURVIVE_VERSION',
        'PY_SURVIVE_VERSION',
        'PYTHON_PACKAGE_VERSION',
        'SETUPTOOLS_SCM_PRETEND_VERSION',
    )

    for key in env_version_keys:
        env_value = os.environ.get(key)
        if env_value:
            return env_value.strip()

    describe_cmd = ['git', 'describe', '--tags', '--long']
    try:
        describe_output = subprocess.check_output(
            describe_cmd,
            cwd=project_root,
            stderr=subprocess.DEVNULL,
        )
    except (OSError, subprocess.CalledProcessError):
        describe_output = None

    if describe_output:
        version_text = describe_output.strip().decode('utf-8')
        if version_text:
            normalized = version_text.replace('-', '.')
            if normalized.startswith('v'):
                normalized = normalized[1:]
            g_index = normalized.rfind('g')
            if g_index > 0:
                normalized = normalized[:g_index - 1]
            return normalized

    file_version = _read_version_file(version_path)
    if file_version:
        return file_version

    return '0.0.0+unknown'


project_root = Path(this_directory)
pysurvive_path = project_root / 'bindings' / 'python' / 'pysurvive'
pysurvive_path_str = str(pysurvive_path)
version_file = pysurvive_path / '_version.py'

version = _get_version(project_root, version_file)
_write_version_file(version_file, version)

cmake_args = ['-DPYTHON_GENERATED_DIR="' + pysurvive_path_str + '"',
              "-DDOWNLOAD_EIGEN=ON",
              "-DUSE_EIGEN=ON",
              "-DBUILD_APPLICATIONS=OFF",
              "-DLIB_INSTALL_DIR=bindings/python/pysurvive/"]

if platform.system() != 'Windows':
    cmake_args.append('-DUSE_EIGEN=ON')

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
