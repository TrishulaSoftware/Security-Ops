from setuptools import setup
from Cython.Build import cythonize

setup(
    name="SecurityOps",
    ext_modules=cythonize("token_rotator.py", compiler_directives={'language_level': "3"}),
    zip_safe=False,
)
