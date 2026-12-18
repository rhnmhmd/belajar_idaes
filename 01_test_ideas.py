import idaes
import pyomo
import pyomo.environ as pyo
import pandas as pd
import numpy as np

print("=" * 40)
print("IDAES ENVIRONMENT CHECK")
print("=" * 40)

print("IDAES :", idaes.__version__)
print("Pyomo :", pyomo.__version__)
print("Pandas:", pd.__version__)
print("NumPy :", np.__version__)

print("\nEnvironment is ready!")