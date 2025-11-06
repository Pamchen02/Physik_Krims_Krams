import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patch
import matplotlib.animation as animation

time_step = 10e-6
masse = 10 ** 6
nachkommastellen = 6



class Block:
    def __init__(self, mass, speed, position, radius):
        self.mass = mass
        self.speed = speed
        self.position = position
        self.radius = radius # Halbe kantenlänge des Quadratblocks

    def collision_test(self, other_block):
        if np.abs(self.position - other_block.position) < self.radius + other_block.radius:
            self.collision(other_block)
            return 1
        return 0

    def collision(self, other_block):
        pre_collsion_speed_1 = self.speed
        pre_collsion_speed_2 = other_block.speed
        self.speed = (self.mass*pre_collsion_speed_1 + other_block.mass*(2*pre_collsion_speed_2 - pre_collsion_speed_1))/(self.mass+other_block.mass)
        other_block.speed = (other_block.mass*pre_collsion_speed_2 + self.mass*(2*pre_collsion_speed_1 - pre_collsion_speed_2))/(self.mass+other_block.mass)
        self.move()
        other_block.move()

    def collision_wall_test(self):
        if self.position-self.radius < 0:
            self.speed = -self.speed
            return 1
        return 0


    def move(self):
        self.position += self.speed*time_step

block_1 = Block(1,0,5,1)
block_2 = Block(masse,-1,10,1)

def simulation(block_1, block_2):
    collisions = 0
    block1_pos_speed = []
    block2_pos_speed = []
    current_collisions = []
    a = 0
    print("Simulation Start")
    while True:
        #print(a)
        if a%1000==0:
            block1_pos_speed.append([block_1.position, block_1.speed])
            block2_pos_speed.append([block_2.position, block_2.speed])
            current_collisions.append(collisions)

        a += 1
        block_1.move()
        block_2.move()
        collisions += block_1.collision_test(block_2)
        collisions += block_1.collision_wall_test()
        collisions += block_2.collision_wall_test()
        if block_2.speed >= np.abs(block_1.speed):
            break
        if block_2.position >= 20:
            pass
    print("Simulation Ende")
    return collisions, block1_pos_speed, block2_pos_speed, current_collisions


def diff_pi():
    time_step = 10e-7
    collisions = []
    masses = [10**(2*zahl) for zahl in range(nachkommastellen)]
    print(masses)
    for mass in masses:
        block_1 = Block(1, 0, 1, 1)
        block_2 = Block(mass, -1, 3, 1)
        colli, _, _, _=(simulation(block_1, block_2))
        collisions.append(colli)

    delta_pi = [np.pi-(collisions[i]/10**i) for i in range(nachkommastellen)]
    plt.scatter(masses, delta_pi)
    plt.loglog()
    plt.grid()
    plt.xlabel("Masse Block 2")
    plt.ylabel(r"Difference zu $\pi$")
    plt.title("Jonathan wollte nen Titel, deshalb habe ich Philipp Alexander Mayer gebürtiger Seesener dem Oldenburgen seinen Wunsch erfüllt und diesen nun folgenden Titel verfasst um seinem Wunsch nachzukommen und um die Schande der fehelenden titel aller Praktikumsprotokolle wieder aufzuheben. Nun blicken sie auf den Titel: TODO")
    print(collisions)
    plt.show()


def animation_test():
    _, block_1_list, block_2_list, current_collisions = (simulation(block_1, block_2))

    fig = plt.figure()
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 20)
    ax.set_ylim(-1, 10)
    ax.grid()
    block1 = patch.Rectangle((float(block_1_list[0][0]-1), 0), 2, 1, fill=True, color="brown")
    block2 = patch.Rectangle((float(block_2_list[0][0]-1), 0), 2, 1, fill=True, color="blue")

    def init():
        ax.add_patch(block1)
        ax.add_patch(block2)
        return block1, block2,

    def animate(i):
        block1.set_x(block_1_list[i][0]-1)
        block2.set_x(block_2_list[i][0]-1)
        return block1, block2,



    ani = animation.FuncAnimation(fig, animate,
                                   init_func=init,
                                   frames=len(block_1_list),
                                   interval=1,
                                   blit=True)
    plt.show()


# diff_pi()
animation_test()
