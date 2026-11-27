from reg import registration_amount
def test_registration_amount_student():
    assert registration_amount("student" , 4)==(400)
def test_registration_amount_faculty():
    assert registration_amount( "faculty",3)==(600 )
def test_registration_amount_industry():
    assert registration_amount("industry_participants",2)==(700)