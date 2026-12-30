class shop:
    naan="they is all kind of naan available"
    def __init__(self,sidedish,maincourse,desert):
        self.sidedish=sidedish
        self.maincourse=maincourse
        self.desert=desert
    def juice(self,cooldrinks):
        print("the",cooldrinks,"i want :")
    def drink(self,hotdrinks):
        print("the",hotdrinks,"i want")
    @classmethod
    def course(cls):
        return cls.naan
    @staticmethod
    def chips():
        print("i wanna banana chips")


order=shop("paneergravy","biriyani","vanila icecream")
print(order.sidedish,order.maincourse,order.desert)
print(order.juice("7up"))
print(order.drink("tea"))
print(shop.course())
print(order.chips())