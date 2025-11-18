# Write to a file called sizuka.txt
# It should contain data about sizuka

f = open("sizuka.txt","w")
string = """
Hey i am sizuka .
I believe you all know about me .
I am now a mature girl.
You all guys saw me as a immature girl, right?
But now i'm wife of Nobita .
"""
f.write(string)
f.close()