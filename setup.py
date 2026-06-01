"""Setup configuration for Dynamic API Adapter."""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="vclient",
    version="0.2.0",
    description="Auto-discover API schemas and generate type-safe clients in 6 languages",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Dynamic API Adapter",
    url="https://github.com/yc-trails/dynamic-api-adapter",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "httpx>=0.27.0",
        "aiohttp>=3.9.5",
        "pydantic>=2.7.0",
        "click>=8.1.7",
        "jinja2>=3.1.2",
        "jsonschema>=4.21.1",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.4",
            "pytest-asyncio>=0.23.0",
            "pytest-cov>=4.1.0",
            "pyinstaller>=6.0.0",
            "wheel>=0.42.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "vclient=src.cli:cli",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
