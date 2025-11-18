questions = [
    ["Who is the PM of India ?", "Rahul Gandhi", "Mamta Banerjee", "Narendra Modi", "Mahendra Singh Dhoni", 2],
    ["Which planet is known as the Red Planet ?", "Venus", "Mars", "Jupiter", "Saturn", 2],
    ["What is the capital of Australia ?", "Sydney", "Melbourne", "Canberra", "Perth", 3],
    ["Who wrote the national anthem of India ?", "Rabindranath Tagore", "Bankim Chandra Chatterjee", "Mahatma Gandhi", "Subhash Chandra Bose", 1],
    ["Which gas do humans exhale ?", "Oxygen", "Carbon Dioxide", "Nitrogen", "Helium", 2],
    ["Which is the largest ocean in the world ?", "Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean", 4],
    ["Who invented the light bulb ?", "Alexander Graham Bell", "Thomas Alva Edison", "Nikola Tesla", "Isaac Newton", 2],
    ["What is the national sport of India ?", "Cricket", "Hockey", "Football", "Kabaddi", 2],
    ["Which is the smallest continent ?", "Asia", "Australia", "Europe", "Antarctica", 2],
    ["Which organ purifies blood in the human body ?", "Heart", "Liver", "Kidney", "Lungs", 3]    

    ]
price_value = [505488,1000000,2500000,6412543,500000,1100000,2100000,4320000,2900000,6570000]
i=0
for question in questions:
    print(question[0]) 
    print(f"a. {question[1]}") 
    print(f"b. {question[2]}") 
    print(f"c. {question[3]}") 
    print(f"d. {question[4]}") 

    #check the answer :
    a = int(input("Enter your answer : 1 for a , 2 for b, 3 for c, 4 for d\n"))
    if(question[5]==a):
        print("You entered correct answer\n")
        print(f"You Won : {price_value[i]}")
        i+=1

    else:
        print("Best luck next time")

    
