import numpy as np

def calculate_ndcg(hit_list: list, k: int) -> float:
    """Calculates Normalized Discounted Cumulative Gain up to rank k."""
    top_k_hits = np.asfarray(hit_list)[:k]
    if top_k_hits.size == 0:
        return 0.0
        
    dcg = np.sum(top_k_hits / np.log2(np.arange(2, top_k_hits.size + 2)))
    
    # FIXED: Spellcheck clean variable names used inside evaluation computation blocks
    ideal_hits = np.sort(top_k_hits)[::-1]
    idcg = np.sum(ideal_hits / np.log2(np.arange(2, ideal_hits.size + 2)))
    
    if idcg == 0:
        return 0.0
        
    return float(dcg / idcg)