import requests
r = requests.get('https://api.github.com/users/Santu01Ghosh')

with open("SantuGhosh.txt","w") as f:
    f.write(r.text)