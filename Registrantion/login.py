from turtledemo.paint import switchupdown


class Personaj:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def punch(self, c):
        if c.hp > 0:
            l = c.hp - 15
            c.hp = max(0, l)

    def tree(self):
        self.hp += 15


class Warrior(Personaj):
    def __init__(self, name, hp, sword):
        super().__init__(name, hp)
        self.sword = sword

    def sword_attack(self, c):
        if c.hp > 0:
            l = c.hp - self.sword
            c.hp = max(0, l)


    def punch(self, c):
        if c.hp > 0:
            l = c.hp - 20
            c.hp = max(0, l)

    def tree(self):
        self.hp += 15


u1 = Personaj('asan', 100)
u2 = Personaj('asan', 100)
w1 = Warrior('aman', 100, 25)

u1.punch(u2)
u1.punch(u2)
w1.sword_attack(u2)
w1.sword_attack(u2)
u2.tree()

print(u1.hp)
print(u2.hp)
print(w1.hp)