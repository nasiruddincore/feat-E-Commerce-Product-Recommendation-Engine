import pandas as pd
import numpy as np

BANNER_SEPARATOR = "=========================================================="

def run_pipeline():
    print(BANNER_SEPARATOR)
    print("Initializing Training Pipeline")
    print(BANNER_SEPARATOR)

    # FIXED: Removed the unused local variable "mock_features".
    # If random tracking reproducibility is needed, the generator state sequence can be verified directly.
    rng = np.random.default_rng(seed=42)
    _ = rng.normal(0, 1, size=(100, 5)) 
    
    df_interactions = pd.DataFrame({"user_id": range(100), "item_id": range(100, 200)})
    df_meta = pd.DataFrame({"item_id": range(100, 200), "category": ["electronics"] * 100})

    x_merged = pd.merge(df_interactions, df_meta, on="item_id", validate="many_to_one")
    x_merged = x_merged.fillna({"category": "unknown"})

    print(BANNER_SEPARATOR)
    print("Pipeline Complete.")
    return x_merged

if __name__ == "__main__":
    run_pipeline()