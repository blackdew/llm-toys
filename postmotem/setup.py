from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="postmotem",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=requirements,
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "postmotem=postmotem.run:main",
        ],
    },
    author="Postmortem Team",
    author_email="example@example.com",
    description="음성 파일을 텍스트로 변환하여 회고를 도와주는 도구",
    keywords="speech-to-text, whisper, openai, audio, transcription",
    url="https://github.com/example/postmotem",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
) 