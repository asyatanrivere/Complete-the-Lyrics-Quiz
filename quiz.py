questions=("So if she's somewhere near me, I hope the God she ... me",
           "Alırım başımı, başım bir deli ...",
           "Endamın yeter, gözlerin yeter, ... sana ne hüzün ne de keder",
           "Ne kadar oldu bu hayata geleli söyle, ne olacaksın ...",
           "Warsaw, city at war, ... from underground, whispers of freedom")

options=("a-hears\nb-feels\nc-sees\nd-answers",
         "a-kazan\nb-çocuk\nc-hüzün\nd-nehir",
         "a-gelmesin\nb-uğramasın\nc-yaklaşmasın\nd-görünmesin",
         "a-evlenince\nb-gelişince\nc-büyüyünce\nd-ilerde",
         "a-call\nb-tears\nc-blood\nd-voices")
answers=("a","d","b","c","d")

def againfunc():
    while True:
        again=input("Wanna try again? (y/n): ").strip().lower()
        if again=="n":
            print("Thanks for playing")
            return False
        elif again=="y":
            return True
        else:
            print("Unvalid entry")
        
condition=True

while condition:
    question_num=0
    true=0
    false=0

    print("----------QUIZ GAME----------")
    for question in questions:
        print(question)
        print(options[question_num])
        
        player_answer=input("Answer: ").strip().lower()
        print("----------------------")

        if player_answer==answers[question_num]:
            print("True!")
            true+=1
        else:
            print("Wrong!")
            false+=1
        
        question_num+=1
    print(f"{true} true answers\n{false} false answers")
   
    condition=againfunc()                 




