"""
Setup script for calculator package.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="calculator",
    version="1.0.0",
    author="LemonStoneA",
    author_email="280121716+LemonStoneA@users.noreply.github.com",
    description="Calculator module with basic arithmetic operations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/LemonStoneA/pytest-demo",
    project_urls={
        "Bug Reports": "https://github.com/LemonStoneA/pytest-demo/issues",
        "Source": "https://github.com/LemonStoneA/pytest-demo",
        "Documentation": "https://github.com/LemonStoneA/pytest-demo#readme",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Typing :: Typed",
    ],
    keywords="calculator math arithmetic python",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
            "pytest-xdist>=3.5.0",
            "flake8>=6.1.0",
            "black>=23.12.0",
            "bandit>=1.7.5",
        ],
        "docs": [
            "sphinx>=7.2.0",
            "myst-parser>=2.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "calculator=src.calculator:main",
        ],
    },
)