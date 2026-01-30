# IDAES_Examples
This repository holds examples illustrating how to use IDAES.

## Quick setup instructions
Use conda to create a new "idaes-pse" (could be any name you like) environment then activate it:
```bash
conda create --name idaes-pse python=3.10
conda activate idaes-pse
```

Now, in that "idaes-pse" environment, install IDAES using `pip install`:
```bash
# install latest stable release
pip install idaes-pse
```

You can check the version installed with the command:
```bash
idaes --version
```

It's probably useful to install the pre-built extensions (binary solvers) too:
```bash
idaes get-extensions
```

Now you can access the examples by cloning this repository into your local machine.
