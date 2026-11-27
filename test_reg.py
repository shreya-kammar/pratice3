from reg import registration_amount
def test_registration_amount_student():
    assert registration_amount("shreya","student" , 4)==("shreya","student" ,4,400)
def test_registration_amount_faculty():
    assert registration_amount("xyz" "faculty",3)==("xyz ","faculty",3 ,600)
def test_registration_amount_industry():
    assert registration_amount("abc","industry_paticipants",2)==("abc","industry_participants",2,700)