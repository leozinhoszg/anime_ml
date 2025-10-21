from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="animejs-gen",
    version="0.1.0",
    author="animejs-gen contributors",
    description="ML-powered AnimeJS code generator from intent DSL",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/animejs-gen",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=[
        "transformers>=4.44.0",
        "accelerate>=0.24.0",
        "datasets>=2.14.0",
        "peft>=0.6.0",
        "trl>=0.7.0",
        "torch>=2.0.0",
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
        "pydantic>=2.0.0",
    ],
    entry_points={
        "console_scripts": [
            "animejs-gen=generator.cli:main",
            "animejs-train=training.sft_lora:main",
        ],
    },
)
