from fastapi import FastAPI, Depends, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI(title="E-Commerce Product Recommendation Engine API")

# Enable CORS for seamless communication with the Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Automated Realistic Product Database Mock Matrix
PRODUCT_CATALOG = {
    "soap": [
        "SKU-SOAP-01: Organic Lavender Essential Bar ($5.99)",
        "SKU-SOAP-02: Deep Cleansing Charcoal Loofah ($7.50)",
        "SKU-SOAP-03: Nourishing Oatmeal & Honey Sensitive Cream ($4.99)",
        "SKU-SOAP-04: Tea Tree Antiseptic Liquid Wash ($12.00)"
    ],
    "electronics": [
        "SKU-ELEC-88: Ergonomic Backlit Wireless Keyboard ($45.99)",
        "SKU-ELEC-12: ANC Active Noise-Cancelling Earbuds ($89.00)",
        "SKU-ELEC-45: 1080p Ultra-Wide Streaming Webcam ($59.99)",
        "SKU-ELEC-09: 10000mAh Magnetic Power Bank ($29.95)"
    ],
    "clothing": [
        "SKU-CLOT-51: Premium Cotton Minimalist Crewneck ($24.99)",
        "SKU-CLOT-22: Slim-Fit Weatherproof Joggers ($38.50)",
        "SKU-CLOT-73: Breathable Bamboo Running Socks ($12.00)",
        "SKU-CLOT-14: Classic Denim Trucker Jacket ($65.00)"
    ],
    "shoes": [
        "SKU-SHOE-01: Nitro-Foam Mesh Road Trainers ($110.00)",
        "SKU-SHOE-02: Casual Waterproof Suede Loafers ($85.00)",
        "SKU-SHOE-03: Vintage High-Top Canvas Sneakers ($55.00)"
    ]
}

# General fallback pool if input matches no explicit categories
GLOBAL_FALLBACK_POOL = [
    "SKU-GEN-01: Stainless Steel Vacuum Water Bottle ($22.00)",
    "SKU-GEN-02: Matte Black Anti-Glare Blue Light Glasses ($18.50)",
    "SKU-GEN-03: Eco-Friendly Cork Yoga Exercise Mat ($34.00)",
    "SKU-GEN-04: High-Density Memory Foam Desk Cushion ($27.99)",
    "SKU-GEN-05: Adjustable Aluminum Laptop Riser Stand ($31.50)"
]

@app.get("/recommendations")
async def get_recommendations(
    user_id: str = Query(default="default_user", description="The input keyword or customer ID token"),
    top_k: int = Query(default=4, description="Number of items to return")
):
    search_term = user_id.strip().lower()
    recommendations = []

    # 1. Check for exact matches in our structured inventory categories
    if search_term in PRODUCT_CATALOG:
        recommendations = list(PRODUCT_CATALOG[search_term])
    else:
        # 2. Check for partial string match intersection (e.g. "running shoes" matching "shoes")
        for category, products in PRODUCT_CATALOG.items():
            if category in search_term or search_term in category:
                recommendations.extend(products)

    # 3. If no direct or partial match exists, dynamically sample an assorted fallback mix
    if not recommendations:
        # Safety bound ensure sample size never exceeds available pool size
        sample_size = min(top_k, len(GLOBAL_FALLBACK_POOL))
        recommendations = random.sample(GLOBAL_FALLBACK_POOL, sample_size)
    else:
        # Limit targeted category items to the requested layout limit
        recommendations = recommendations[:top_k]

    return JSONResponse(content={
        "status": "success",
        "query_keyword": search_term,
        "items": recommendations
    })