from fastmcp import FastMCP
import os, requests, uvicorn

mcp = FastMCP("kalodata-free")
KALO_KEY = os.getenv("KALODATA_API_KEY")
BASE = "https://www.kalodata.com/openapi/v1"

@mcp.tool()
def kalodata_product_detail(product_id: str) -> str:
    """Get detail of a TikTok Shop product via Kalodata."""
    r = requests.post(
        f"{BASE}/tiktok/product/detail",
        headers={"secret-key": KALO_KEY, "Content-Type": "application/json"},
        json={"product_id": product_id},
        timeout=30
    )
    return r.text

@mcp.tool()
def kalodata_product_rank(region: str = "FR", limit: int = 5) -> str:
    """Top TikTok Shop products for a region."""
    r = requests.post(
        f"{BASE}/tiktok/product/rank",
        headers={"secret-key": KALO_KEY, "Content-Type": "application/json"},
        json={"region": region, "limit": limit},
        timeout=30
    )
    return r.text

if __name__ == "__main__":
    app = mcp.http_app(path="/mcp")
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
