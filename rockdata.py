import pandas as pd
import numpy as np

np.random.seed(42)
n = 300

data = {
    "grain_size": np.concatenate([
        np.random.uniform(0.1, 5, n//3),
        #for igneous rocks
        np.random.uniform(0.01, 2, n//3),
        #for sedimentary rocks
        np.random.uniform(0.05, 3, n//3)
        #for metamorphic rocks
    ]),

    "density": np.concatenate([
        np.random.uniform(2.6, 3.3, n//3),
        np.random.uniform(1.8, 2.8, n//3),
        np.random.uniform(2.5, 3.1, n//3),
    ]),

    "porosity": np.concatenate([
        np.random.uniform(0, 5, n//3),
        np.random.uniform(5, 30, n//3),
        np.random.uniform(0.5, 30, n//3),
    ]),

    "silica_content": np.concatenate([
        np.random.uniform(45, 70, n//3),
        np.random.uniform(20, 60, n//3),
        np.random.uniform(45, 70, n//3),
    ]),

    "rock_type": ["Igneous"]*(n//3) + ["Sedimentary"]*(n//3) + ["Metamorphic"]*(n//3)
}

df = pd.DataFrame(data)
df = df.sample(frac=1).reset_index(drop=True)

print(data)