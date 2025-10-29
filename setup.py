"""
Setup script for SightDistance package.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="sightdistance",
    version="1.0.0",
    description="A library for calculating stopping sight distances and decision sight distances based on AASHTO standards",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Original author",
    packages=find_packages(include=["sightdistance", "sightdistance.*"]),
    python_requires=">=3.7",
    install_requires=[
        # No external dependencies for core library
    ],
    extras_require={
        "viktor": [
            "viktor>=14.8.0",
            "plotly",
        ],
        "dev": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "sightdistance=cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Engineers",
        "Topic :: Scientific/Engineering",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
