from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
app = FastAPI(title="MarketSphere Intelligence", version="1.0.0", description="Pricing, commission and explainable recommendations")
class PriceItem(BaseModel):
    sku: str
    base_price: float = Field(gt=0)
    category: str
class PriceRequest(BaseModel):
    items: List[PriceItem]
    promo_percent: float = Field(default=0, ge=0, le=90)
    commission_percent: float = Field(default=10, ge=0, le=50)
@app.get('/health')
def health(): return {"ok": True, "service": "marketsphere-analytics"}
@app.post('/pricing/calculate')
def calculate(payload: PriceRequest):
    results=[]
    for item in payload.items:
        discounted=round(item.base_price*(1-payload.promo_percent/100),2)
        commission=round(discounted*payload.commission_percent/100,2)
        results.append({"sku":item.sku,"base_price":item.base_price,"discounted_price":discounted,"seller_commission":commission,"platform_fee":commission,"seller_net":round(discounted-commission,2)})
    return {"items":results,"rules":{"promotion_percent":payload.promo_percent,"commission_percent":payload.commission_percent}}
class RecommendationRequest(BaseModel):
    customer_id: str
    viewed_categories: List[str] = []
    purchased_product_ids: List[int] = []
    catalog: List[dict] = []
@app.post('/recommendations')
def recommendations(payload: RecommendationRequest):
    if not payload.catalog: return {"items":[],"strategy":"empty-catalog","explanation":"No active products were supplied."}
    if not payload.viewed_categories and not payload.purchased_product_ids:
        return {"items":payload.catalog[:5],"strategy":"popular-fallback","explanation":"No customer history exists; returning the first available catalog items as an explainable fallback."}
    matches=[p for p in payload.catalog if p.get('category') in payload.viewed_categories and p.get('id') not in payload.purchased_product_ids]
    if not matches: matches=[p for p in payload.catalog if p.get('id') not in payload.purchased_product_ids]
    return {"items":matches[:5],"strategy":"category-affinity" if matches else "fallback","explanation":"Ranked by viewed category affinity; previously purchased items are excluded."}
@app.post('/feeds/normalize')
def normalize(rows: List[dict]):
    normalized=[]; errors=[]
    for index,row in enumerate(rows):
        try:
            sku=str(row['sku']).strip().upper(); name=' '.join(str(row['name']).split()); price=float(row['price']); stock=int(row.get('stock',0))
            if not sku or not name or price<=0 or stock<0: raise ValueError('Invalid SKU, name, price or stock')
            normalized.append({"sku":sku,"name":name,"price":round(price,2),"stock":stock,"category":str(row.get('category','General')).strip().title()})
        except (KeyError,ValueError,TypeError) as exc: errors.append({"row":index,"error":str(exc)})
    return {"processed":len(normalized),"rejected":len(errors),"items":normalized,"errors":errors}
