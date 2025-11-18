# Break, Continue, and Pass Statements
# Break, Continue, and Pass Statements
# Break
# The break statement is used to exit a loop prematurely.

l1 = ["apple","banana","mango","jackfruit","coconut"]
for i in l1:
    if(i=="mango"):
        break
    print(i) 
print("loop terminated by \'break' statement")



print("Now its time for \'continue' statement : ")
# Continue
# The continue statement skips the rest of the code in the current iteration and moves to the next iteration.
l2 = ["apple","banana","mango","jackfruit","coconut"]
for i in l2:
    if(i=="mango"):
        continue
    print(i) 
print("Skips \'mango'")



# Pass
# The pass statement is a placeholder that does nothing. It is used when syntax requires a statement but no action is needed.

i=3
if i >5:
    pass
print("End of this chapter")