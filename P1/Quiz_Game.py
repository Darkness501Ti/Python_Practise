def quiz_game():
    ###Score
    score = 0

    quiz_1 = input("\nWhat is 9 + 10? :")
    answer_1 = "19"                     #use "" for number quiz, because when is checking answer input is string. else you can do           vvv
    if quiz_1 == answer_1:              #                                                                                          quiz_1 = int(input("\nWhat is 9 + 10? :")) 
        print("correct")                #                                                                                          answer_1 = 19                               
        score += 1
    else:
        print("Worng answer!")
    

    quiz_2 = input("\nWhat is capital of thailand? :")
    answer_2 = "BANGKOK"                  #Use lowercase letter for string answer
    if quiz_2.lower() == answer_2:        #Use .lower() for string quiz
        print("correct")
        score += 1
    else:
        print("Worng answer!")
    

    quiz_3 = input("\nwhat year is 'Y2K'")
    answer_3 = "2000"
    if quiz_3 == answer_3:
        print("correct")
        score += 1
    else:
        print("Worng answer!")
    

    ###Score and Try again?
     
    print(f"\nYou got {score} correct anwser")
    Try_again = input("Try again? ")
    if Try_again.lower() == "yes":
        quiz_game()
    else:
        print("\nExit")

    ### You can add more quiz
    '''quiz_4 = ????
    answer_4 = ????
    answer_check(quiz_4, answer_4)
    if quiz_4 == answer_4:
        print("correct")
        score += 1
    else:
        print("Worng answer!")'''
    

####Start here
print("welcome to quiz game!")
quiz_game()