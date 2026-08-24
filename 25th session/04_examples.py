# multiple inheritance
class Prey():
    def killed(self):
        print("this animal get eaten")
class Predator():
    def kill(self):
        print("this animal eats")
class Rabbit(Prey):  # multiple inheritance
    pass
class Hawk(Predator):
    pass
class Fish(Prey , Predator):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

 
rabbit.killed()
# rabbit.kill() nahi kam karega since multiple inheritance mai --> 'rabbit' is child and parent is 'Prey'