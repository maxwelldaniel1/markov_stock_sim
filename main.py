import pandas  as pd
import numpy as np
import matplotlib as mpl
import scipy as sp

print(f"Pandas Version: {pd.__version__}")


df = pd.read_csv("stock_data.csv")
print(df)