from order import determine_order


def test_good_credit_sufficient_stock():
    assert determine_order("Good", "No", "Sufficient") == "Accept"


def test_good_credit_insufficient_stock():
    assert determine_order("Good", "No", "Insufficient") == "Wait"



def test_bad_credit_star_client_sufficient_stock():
    assert determine_order("Bad", "Yes", "Sufficient") == "Accept"


def test_bad_credit_start_client_insufficient_stock():
    assert determine_order("Bad", "Yes", "Insufficient") == "Wait"


def test_bad_credit_not_star_client():
    assert determine_order("Bad", "No", "Sufficient") == "Reject"