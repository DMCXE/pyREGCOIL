#!/usr/bin/env python3
import json
import os
import pathlib
import shlex
import subprocess
import sys

if sys.platform == "darwin":
    from distutils import sysconfig

    vars = sysconfig.get_config_vars()
    vars["LDSHARED"] = vars["LDSHARED"].replace("-bundle", "-dynamiclib")

from skbuild import setup


def _strip_rpath_flags(flags):
    if not flags:
        return flags
    parts = shlex.split(flags)
    cleaned = []
    skip_next = False
    for part in parts:
        if skip_next:
            skip_next = False
            continue
        if part == "-Wl,-rpath":
            skip_next = True
            continue
        if part.startswith("-Wl,-rpath,"):
            continue
        cleaned.append(part)
    return " ".join(cleaned)


def _fix_duplicate_rpaths(so_file):
    if sys.platform != "darwin" or not os.path.exists(so_file):
        return
    try:
        result = subprocess.run(
            ["otool", "-l", so_file],
            capture_output=True,
            text=True,
            check=True,
        )
        lines = result.stdout.split("\n")
        rpaths = []
        for i, line in enumerate(lines):
            if "cmd LC_RPATH" in line:
                for j in range(i + 1, min(i + 5, len(lines))):
                    if "path " in lines[j]:
                        path = lines[j].split("path ")[1].split(" (offset")[0].strip()
                        rpaths.append(path)
                        break
        seen = set()
        duplicates = []
        for rpath in rpaths:
            if rpath in seen:
                duplicates.append(rpath)
            else:
                seen.add(rpath)
        for dup in duplicates:
            subprocess.run(
                ["install_name_tool", "-delete_rpath", dup, so_file],
                capture_output=True,
                check=False,
            )
            print(f"Removed duplicate RPATH: {dup}")
    except Exception as exc:
        print(f"Warning: Failed to fix rpaths in {so_file}: {exc}")


repo_root = pathlib.Path(__file__).resolve().parent
config_path = repo_root / "cmake_config_file.json"

# cmake_config_file.json references $CONDA_PREFIX, but CMake receives the
# arguments verbatim - expand environment variables here. $CONDA_PREFIX is
# taken to mean "the environment this build installs into", so derive it
# from the running interpreter whenever that is a conda env: the inherited
# shell value may point at conda's base env (or be unset entirely).
_interp_prefix = pathlib.Path(sys.executable).resolve().parents[1]
if (_interp_prefix / "conda-meta").is_dir():
    os.environ["CONDA_PREFIX"] = str(_interp_prefix)

cmake_args = []
if config_path.exists():
    with open(config_path) as fp:
        data = json.load(fp)
        cmake_args = [os.path.expandvars(arg) for arg in data.get("cmake_args", [])]

python_bindir = pathlib.Path(sys.executable).resolve().parent
for exe_name, cmake_var in (
    ("f90wrap", "F90Wrap_EXECUTABLE"),
    ("f2py", "F2PY_EXECUTABLE"),
):
    exe_path = python_bindir / exe_name
    if exe_path.exists():
        arg = f"-D{cmake_var}={exe_path}"
        if arg not in cmake_args:
            cmake_args.append(arg)

rpath_args = [
    "-DCMAKE_SKIP_RPATH=ON",
    "-DCMAKE_INSTALL_RPATH=",
    "-DCMAKE_BUILD_RPATH=",
    "-DCMAKE_INSTALL_RPATH_USE_LINK_PATH=FALSE",
    "-DCMAKE_MACOSX_RPATH=OFF",
]
for arg in rpath_args:
    if arg not in cmake_args:
        cmake_args.append(arg)

# Clean rpath flags from all relevant environment variables
for env_var in ["LDFLAGS", "LDSHARED", "CFLAGS", "FFLAGS", "FCFLAGS"]:
    flags = os.environ.get(env_var, "")
    cleaned = _strip_rpath_flags(flags)
    if cleaned != flags:
        os.environ[env_var] = cleaned

# Also add cmake flags to forcibly disable rpath at cmake level
if "-DCMAKE_SKIP_INSTALL_RPATH=ON" not in cmake_args:
    cmake_args.append("-DCMAKE_SKIP_INSTALL_RPATH=ON")
if "-DCMAKE_SKIP_BUILD_RPATH=ON" not in cmake_args:
    cmake_args.append("-DCMAKE_SKIP_BUILD_RPATH=ON")

os.chdir(repo_root)

class EmptyListWithLength(list):
    def __len__(self):
        return 1


# Static metadata (name/version/description/dependencies/python_requires)
# lives in pyproject.toml [project]; setup() keeps only the scikit-build
# specifics that cannot be expressed there.
setup(
    packages=["regcoil"],
    package_dir={"": "python"},
    ext_modules=EmptyListWithLength(),
    cmake_args=cmake_args,
    cmake_source_dir=".",
    cmake_install_dir="python",
)
