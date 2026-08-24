class Player:
    def __init__(self,runs,avarage,centuries,half_centuries,wickets):
        self.runs = runs
        self.avarage = avarage
        self.centuries = centuries
        self.half_centuries = half_centuries
        self.wickets = wickets

    def highest_runs(self):
        pass
        
        

    def highest_wickets(self):
        pass

    def highest_avarage(self):
        pass

player_1 = Player(3000 , 33 , 7 , 15 , 15)
player_2 = Player(3350 , 26 , 9 , 25 , "none")
player_3 = Player(7000 , 47 , 19 , 45 , "none")
player_4 = Player(345 , 15 , "none" , "none" , 278)
player_5 = Player(378 , 17 , "none" , "none" , 367)


print(player_1.centuries)
player_1.highest_run








