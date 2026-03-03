from setuptools import setup, find_packages

setup(
    name="Python_algorithms_package",  # unique package name
    version="0.1.0",
    packages=find_packages(),
    description="A simple Python package with searching and sorting algorithms",
    author="Your Name",
    author_email="nandakishoremanohar@gmail.com",
   
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[],  # list dependencies here if any, e.g., ["numpy"]
)
