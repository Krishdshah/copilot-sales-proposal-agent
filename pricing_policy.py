MAX_DISCOUNT = 15  # percent

def validate_discount(discount):
    if discount > MAX_DISCOUNT:
        return False, "Approval required: discount exceeds policy"
    return True, "Discount within policy"
