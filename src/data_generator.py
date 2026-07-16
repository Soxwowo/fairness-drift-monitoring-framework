import numpy as np
import pandas as pd

def generate(n=1000,shift=False):
    np.random.seed(1)
    g=np.random.randint(0,2,n)
    x=np.random.randn(n)+g
    if shift:
        x=x+0.8*g
    y=(x+np.random.randn(n)*0.3>0).astype(int)
    return pd.DataFrame({"x":x,"group":g,"label":y})
