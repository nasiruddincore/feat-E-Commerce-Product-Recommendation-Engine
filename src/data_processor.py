import pandas as pd
import numpy as np

class DataProcessor:
    def __init__(self, seed: int = 42):
        # FIXED: Setup a unified, explicit generator instance for the entire lifecycle
        self.rng = np.random.default_rng(seed=seed)

    def generate_mock_products(self) -> pd.DataFrame:
        products = [
            {"product_id": 1, "name": "Anker USB-C Hub", "description": "High speed transfer multi-port hub"},
            {"product_id": 2, "name": "LG OLED TV", "description": "4K Ultra HD smart television panel"},
            {"product_id": 3, "name": "Dell Ultrabook", "description": "Lightweight development laptop with long battery life"}
        ]
        return pd.DataFrame(products)

    def sample_user_interactions(self, df_interactions: pd.DataFrame, sample_size: int) -> pd.DataFrame:
        # FIXED: Replaced legacy np.random.choice/permutation with generator models
        if len(df_interactions) == 0:
            return df_interactions
        indices = self.rng.choice(len(df_interactions), size=min(sample_size, len(df_interactions)), replace=False)
        return df_interactions.iloc[indices]

    def create_stochastic_features(self, df: pd.DataFrame) -> pd.DataFrame:
        # FIXED: All random distribution samplings explicitly migrated to uniform generator context
        df = df.copy()
        df["ctr_bias"] = self.rng.uniform(0.1, 0.9, size=len(df))
        df["engagement_noise"] = self.rng.normal(0, 0.1, size=len(df))
        df["random_rank_factor"] = self.rng.integers(1, 5, size=len(df))
        return df