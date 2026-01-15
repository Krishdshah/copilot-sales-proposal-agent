from crm_mock import get_deal
from pricing_policy import validate_discount
from approvals import required_approvals

def generate_proposal(deal_id, discount):
    deal = get_deal(deal_id)
    if not deal:
        return "Deal not found."

    pricing_ok, pricing_msg = validate_discount(discount)
    approvals = required_approvals(discount)

    proposal = f"""
    Proposal for {deal['customer']}

    Industry: {deal['industry']}
    Products: {', '.join(deal['products'])}
    Deal Size: ₹{deal['deal_size']}

    Discount Offered: {discount}%
    Pricing Status: {pricing_msg}

    Required Approvals: {', '.join(approvals) if approvals else 'None'}
    """

    return proposal
