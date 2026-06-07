class BMW:
    def __init__(self , color="red"):
        self.color = color
        print("obj is created")

    def authentication(self):
        print(f"The product of BMW has been creater in {self.color}color ")

    def __del__(self):
        print("obj is deleted ")


car = BMW("black")
del car


    