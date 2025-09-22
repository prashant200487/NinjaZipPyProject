from setuptools import setup, find_packages

setup(
    name='ninjazippy',
    version='0.1.0',
    description='NinjaZipPy - simple 7z zipper/unzipper',
    packages=find_packages(),
    install_requires=['py7zr>=0.20.0'],
    entry_points={
        'console_scripts': [
            'ninjazippy=ninjazippy.cli:main',
        ],
    },
    python_requires='>=3.8',
)
