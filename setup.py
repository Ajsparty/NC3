from setuptools import setup, find_packages

setup(
    name="nc3",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "matplotlib",
        "jupyter",
    ],
    author="Aidan Swenson",
    description="NC3: Lansing Big 4 Community Wealth Scorecard analysis package",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    python_requires=">=3.9",
)
