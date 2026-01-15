CRM_DB = {
    "ACME-001": {
        "customer": "Acme Corp",
        "industry": "Manufacturing",
        "deal_size": 250000,
        "products": ["Analytics Platform", "Support Package"],
        "region": "India"
    }
}

def get_deal(deal_id):
    return CRM_DB.get(deal_id)
