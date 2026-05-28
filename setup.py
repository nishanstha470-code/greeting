from setuptools import setup, find_packages
setup(
    name="nishan_hello",
    version="0.2",
    packages=find_packages(),
    install_requires=[
        # Add de[endencies here.
        # e.g. 'numpy>=1.11.1'
    ],
    entry_points={
        "console_scripts":[
            "nishan-hello = nishan_hello:hello",
        ],
    },
)
