from reg import registration_amount
def test_registration_amount():
    assert registration_amount("student" , 4)==(400)
def test_registration_amount():
    assert registration_amount("faculty",3)==(600)
def test_registration_amount():
    assert registration_amount("industry_paticipants",2)==(700)