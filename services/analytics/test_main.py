from fastapi.testclient import TestClient
from main import app
client = TestClient(app)
def test_health():
    assert client.get('/health').json()['ok'] is True
def test_pricing_and_commission():
    r=client.post('/pricing/calculate',json={'items':[{'sku':'SKU-1','base_price':1000,'category':'Home'}],'promo_percent':10,'commission_percent':10})
    assert r.status_code==200
    assert r.json()['items'][0]['discounted_price']==900
    assert r.json()['items'][0]['seller_net']==810
def test_recommendation_fallback_is_explained():
    r=client.post('/recommendations',json={'customer_id':'demo','catalog':[{'id':1,'name':'Sample'}]})
    assert r.json()['strategy']=='popular-fallback'
    assert 'No customer history' in r.json()['explanation']
def test_feed_normalization_rejects_bad_row():
    r=client.post('/feeds/normalize',json=[{'sku':' sku-1 ','name':'  Sample   Product ','price':10,'stock':3},{'name':'broken'}])
    assert r.json()['processed']==1 and r.json()['rejected']==1
