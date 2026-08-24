questions = ("Q.1 WHAT IS THE LARGEST ORGAN OF HUMAN BEING",
             "Q.2 HOW MANY PERIODIC ELEMENTS ARE PRESENT IN PERIODIC TABLE",
             "Q.3 Which animal is known to LAUGH when tickled? ",
             "Q.4 Which fruit was once so rare in Europe that people would rent it to show off at parties?")

options = (("A. SKIN","B. LIVER","C. LUNGS","D.STOMACH"),# har kisi ke liye alg alg tupple banane padte
           ("A.118","B.111","C.114","D.201"),
           ("A.CAT","B.WHALE","C.PENGUIN","D.RATS"),
           ("A.APPLE","B.MANGO","C.PINEAPPLE","D.COCONUT"))  

# THROUGH INDEXING WE CAN USE OPTION ON SUITABLE QUERSTIONS
question_num = 0
correct_ans = ["A","B","D","C"]
guesses = []
score = 0

for question in questions :
    print("----------------------------------")
    print(question)
    for option in options[question_num]:
          print(option)
    guess = (input("CHOOSE AMONG A , B , C , D")).upper()
    guesses.append(guess)
    if guess == correct_ans[question_num]:
         score += 1
         print("correct")
    else :
         print("incorrect")
         print(f"THE CORRECT ANSWER IS {correct_ans[question_num]} : ")
         

      
    question_num += 1
print(f"you score is {(score/4) * 100} % " )   


print("-----------------------------------------------")
print("\nRESULT")
print("-----------------------------------------------")
print("YOUR RESPONSE",end=" ")
for guess in guesses :
   print(guess,end = " ")
print()         
print("CORRECT ANSWERS", end=" ")
for right in correct_ans:
     print(right,end = " ")       
print()       


# to use f string with (end="")-->
"""for guess in guesses:
     print(f"YOUR RESPONSE : {guess} , end = " " ")
print()
for right in correct_ans:
     print(f"CORRECT ANSWERS : {right} , end = " "")    """




    
