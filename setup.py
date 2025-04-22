# setup.py

from setuptools import setup, find_packages
setup(
    # === Package Metadata ===
    name="ml_model_package",  

    # Required: Version number
    version="0.1.0",

    #  Author information
    author="Yani MOHELLEBI",
    author_email="yanimohellebi@gmail.com", 

    #  Short description
    description="A simple ML model building package for Question 2 exercise.",

    # === Package Structure ===
    #  Specify where the package source code is located ('src' directory)
    package_dir={'': 'src'},

    #  Automatically find all packages within the 'src' directory
    # This will find 'ml_model_package' including 'builder.py' and 'OrdinaryLeastSquaresRegression.py'
    packages=find_packages(where='src'),

    # === Dependencies ===
    #  List of dependencies required for the package to run
    # Based on imports in question2.py: numpy, scikit-learn, matplotlib, plotly
    install_requires=[
        'numpy>=1.18.0',         # For numerical operations
        'scikit-learn>=0.24.0', # For ML models, datasets, metrics
        'matplotlib>=3.3.0',    # Imported in the script
        'plotly>=4.0.0',        # Imported in the script
    ],

    # === Python Version Requirement ==
    python_requires='>=3.8',


    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",  
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
)