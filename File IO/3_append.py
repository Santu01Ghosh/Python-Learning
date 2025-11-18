# Append to an existing file called sizuka.txt
# It should contain data about sizuka's Hometown .

f = open("sizuka.txt","a")
string = """
Sizuka initially lived with her parents and freinds in Japan.
But now , sizuka lost her student life and she lives with her husband(Nobita) at South Korea.
And specially nobita is now a Businessman.
"""
f.write(string)
f.close()