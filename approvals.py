def required_approvals(discount):
    approvals = []
    if discount > 10:
        approvals.append("Sales Manager")
    if discount > 15:
        approvals.append("Finance")
    return approvals
