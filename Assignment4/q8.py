

class PlayerOne:
    def __init__(self,name,level):
        self.name=name
        self.level=level
        
        print("Playar one \n")
        print(self.name)
        print(self.level,"\n")

class PlayerTwo:
    def __init__(self,name,level):
        self.name=name
        self.level=level
        
        print("Playar  Two\n")
        print(self.name)
        print(self.level,"\n")




class Player(PlayerOne,PlayerTwo):
    player_count =0

    def __init__(self,name,level):

        PlayerOne.__init__(self,name,level)
        PlayerTwo.__init__(self,name,level)

        Player.player_count += 1

    def disply_count(self):
        print(Player.player_count)


p1=Player("shyam",71)
p2=p1=Player("ram",51)
p1.disply_count()