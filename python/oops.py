# box = [a*a for a in range(1,11)]
# print(box)

#init
class player:
    def __init__(self,name,health=100):
        self.name = name
        self.health = health
        self.score = 0
a = player("anuj")
print(a.health)
print(a.score)