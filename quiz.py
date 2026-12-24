print("time to take a quiz")
score = 0

answer = str(input("frist question, what is the capital of belgium"))

if answer == "brussels":
    print ("correct")
    score = score+1
else:
    print("incorrect")

answer = str(input("second question, bella has a math test. she starts at 10:00 am. 5 questions take 20 sec each, 6 questions that take 30 secs each and 2 questions that take 2 min each and 1 question takes 5 min. she sharpens her pencil twice, each taking 20 sec, and pauses 5 secs after each question. how much tim deos it take and when will she finish(first time to finish, add comma, then time it is, if seconds then put a comma, use full words)"))

if answer == "15 minutes 30 seconds, 10:15,30":
    print ("correct")
    score = score+1
else:
    print("incorrect")
print(score)


