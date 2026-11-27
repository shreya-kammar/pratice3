import sys 
def registration_amount (c,no):
     if c=="student":
          total_entry_fee = no*100
     elif c=="faculty":
         total_entry_fee = no*200
     elif c=="industry_participants":
          total_entry_fee = no * 350
     else :
          return 0 
     return total_entry_fee



if __name__ == "__main__":
     name = sys.argv[1]
     category = sys.argv[2]
     number_of_participant = int(sys.argv[3])
     total = registration_amount( category,number_of_participant)
     print("Name: \n",name,"\ncategory:\n",category,"\nnumber of participants: \n",number_of_participant,"\nTotal entry fees: \n",total)