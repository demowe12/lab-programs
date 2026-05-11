import random
data={"karnataka":"banglore","tamilnadu":"chennai"}
states=list(data.keys())
random_states=random.sample(states,2)
quiz=open("quiz.txt","w")
answer=open("answer.txt","w")
for state in random_states:
    quiz.write("what is the capital of "+state+"?\n")
    answer.write("answer "+data[state]+"\n")
quiz.close()
answer.close()
print("quiz created sucessfully")



