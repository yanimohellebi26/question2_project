# setup.py

from setuptools import find_packages, setup

setup(
    # === Package Metadata ===
    name="ml_model_package",  

    # Required: Version number
    version="0.2.0",

    #  Author information
    author="Yani MOHELLEBI",
    author_email="yanimohellebi@gmail.com", 

    #  Short description
    description="A simple ML model building package for Question 2 exercise.",
    license="MIT",

    # === Package Structure ===
    #  Specify where the package source code is located ('src' directory)
    package_dir={'': 'src'},

    #  Automatically find all packages within the 'src' directory
    # This will find 'ml_model_package' including 'builder.py' and 'OrdinaryLeastSquaresRegression.py'
    packages=find_packages(where='src'),

    # === Dependencies ===
    #  List of dependencies required for the package to run
    install_requires=[
        'numpy>=1.21',          # For numerical operations
        'scikit-learn>=1.0',    # For ML models, datasets, metrics
    ],

    # === Python Version Requirement ==
    # (versions tested by the CI workflow: 3.10, 3.11, 3.12, 3.13)
    python_requires='>=3.10',


    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)