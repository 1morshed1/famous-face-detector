from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Famous Face Detector",
    version="6.9",
    author="Morshed",
    packages=find_packages(),
    install_requires = requirements,
)