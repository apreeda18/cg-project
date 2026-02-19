import pygame, random, math
pygame.init()

# ----------------------------
# Screen setup
# ----------------------------
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Garden Street Scene with Sun/Moon")
clock = pygame.time.Clock()

# ----------------------------
# Classes
# ----------------------------
class Tree:
    def __init__(self, x, ground_y):
        self.x = x
        self.ground_y = ground_y

    def draw(self, surface):
        # trunk
        pygame.draw.rect(surface, (101,67,33),(self.x,self.ground_y-50,20,50))
        # leaves
        pygame.draw.circle(surface,(34,139,34),(self.x+10,self.ground_y-60),25)
        pygame.draw.circle(surface,(34,139,34),(self.x-10,self.ground_y-40),20)
        pygame.draw.circle(surface,(34,139,34),(self.x+30,self.ground_y-40),20)

class Monkey:
    def __init__(self, x, ground_y):
        self.x = x
        self.ground_y = ground_y
        self.tail_dir = 1
        self.tail_offset = 0

    def update(self):
        self.tail_offset += self.tail_dir*0.5
        if abs(self.tail_offset)>5:
            self.tail_dir*=-1

    def draw(self, surface):
        # body (sit on tree branch)
        pygame.draw.circle(surface,(139,69,19),(self.x,self.ground_y-40),10)
        # head
        pygame.draw.circle(surface,(160,82,45),(self.x,self.ground_y-52),7)
        # tail
        pygame.draw.line(surface,(139,69,19),(self.x,self.ground_y-35),(self.x+self.tail_offset,self.ground_y-25),3)
        # eyes
        pygame.draw.circle(surface,(0,0,0),(self.x-2,self.ground_y-53),1)
        pygame.draw.circle(surface,(0,0,0),(self.x+2,self.ground_y-53),1)

class Vehicle:
    def __init__(self,x,y,color,speed,width=50,height=30):
        self.x = x
        self.y = y
        self.color = color
        self.speed = speed
        self.width = width
        self.height = height

    def update(self):
        self.x += self.speed
        if self.x>WIDTH+50: self.x=-50

    def draw(self,surface):
        pygame.draw.rect(surface,self.color,(self.x,self.y,self.width,self.height))
        pygame.draw.circle(surface,(0,0,0),(int(self.x+10),int(self.y+self.height)),7)
        pygame.draw.circle(surface,(0,0,0),(int(self.x+self.width-10),int(self.y+self.height)),7)

class Pedestrian:
    def __init__(self,x,y,color=(255,200,200),speed=1):
        self.x = x
        self.y = y
        self.color = color
        self.speed = speed

    def update(self):
        self.x += self.speed
        if self.x>WIDTH+20: self.x=-20

    def draw(self,surface):
        pygame.draw.circle(surface,self.color,(int(self.x),int(self.y)),10)
        pygame.draw.rect(surface,self.color,(int(self.x)-5,int(self.y),10,15))

class TrafficLight:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.state = "red"
        self.timer=0

    def update(self):
        self.timer+=1
        if self.state=="red" and self.timer>120:
            self.state="green"
            self.timer=0
        elif self.state=="green" and self.timer>120:
            self.state="yellow"
            self.timer=0
        elif self.state=="yellow" and self.timer>30:
            self.state="red"
            self.timer=0

    def draw(self,surface):
        pygame.draw.rect(surface,(50,50,50),(self.x,self.y,20,60))
        # red, yellow, green lights
        pygame.draw.circle(surface,(255,0,0) if self.state=="red" else (100,0,0),(self.x+10,self.y+10),7)
        pygame.draw.circle(surface,(255,255,0) if self.state=="yellow" else (100,100,0),(self.x+10,self.y+30),7)
        pygame.draw.circle(surface,(0,255,0) if self.state=="green" else (0,100,0),(self.x+10,self.y+50),7)

class Building:
    def __init__(self,x,ground_y,width,height,color):
        self.x=x
        self.ground_y = ground_y
        self.width=width
        self.height=height
        self.color=color

    def draw(self,surface,night=False):
        pygame.draw.rect(surface,self.color,(self.x,self.ground_y-self.height,self.width,self.height))
        if night:
            for i in range(0,self.width,15):
                for j in range(0,self.height,20):
                    if random.random()>0.5:
                        pygame.draw.rect(surface,(255,255,200),(self.x+i,self.ground_y-self.height+j,10,15))

class Cloud:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.speed=random.uniform(0.1,0.3)
    def update(self):
        self.x+=self.speed
        if self.x>WIDTH+50:self.x=-50
    def draw(self,surface):
        pygame.draw.ellipse(surface,(255,255,255),(self.x,self.y,60,30))
        pygame.draw.ellipse(surface,(255,255,255),(self.x+20,self.y-10,50,25))
        pygame.draw.ellipse(surface,(255,255,255),(self.x+40,self.y,60,30))

class DayNight:
    def __init__(self):
        self.time=0
    def update(self):
        self.time=(self.time+0.5)%1000
    def bg_color(self):
        t=self.time/1000
        r=int(135*(1-t)+20*t)
        g=int(206*(1-t)+24*t)
        b=int(235*(1-t)+82*t)
        return (r,g,b)
    def is_night(self):
        return self.time/1000>0.5
    def sun_moon_pos(self):
        t=self.time/1000
        x=int(WIDTH//2 + math.cos(t*2*math.pi)*300)
        y=int(150 - math.sin(t*2*math.pi)*100)
        return x,y

# ----------------------------
# Initialize scene objects
# ----------------------------
ground_y = 500  # Road y-position
trees=[Tree(50,ground_y),Tree(150,ground_y),Tree(250,ground_y)]
monkey=Monkey(50,ground_y-40)
vehicles=[Vehicle(random.randint(0,WIDTH),ground_y,(255,0,0),2),
          Vehicle(random.randint(0,WIDTH),ground_y+40,(0,0,255),3),
          Vehicle(random.randint(0,WIDTH),ground_y+20,(255,200,0),1.5)]
pedestrians=[Pedestrian(random.randint(0,WIDTH),ground_y+30,speed=random.choice([0.5,1])) for _ in range(5)]
traffic_lights=[TrafficLight(400,ground_y-50)]
# Buildings behind trees
buildings=[
    Building(500,ground_y,50,120,(150,150,150)),
    Building(570,ground_y,40,100,(180,180,180)),
    Building(630,ground_y,60,150,(100,100,100)),
    Building(700,ground_y,50,110,(120,120,120)),
    Building(760,ground_y,40,90,(160,160,160)),
    Building(820,ground_y,60,130,(140,140,140))
]
clouds=[Cloud(random.randint(0,WIDTH),random.randint(50,150)) for _ in range(5)]
daynight=DayNight()

# ----------------------------
# Main loop
# ----------------------------
running=True
while running:
    screen.fill(daynight.bg_color())

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    # Update
    daynight.update()
    monkey.update()
    for v in vehicles: v.update()
    for p in pedestrians: p.update()
    for tl in traffic_lights: tl.update()
    for c in clouds: c.update()

    # Draw sun and moon
    sun_x, sun_y = daynight.sun_moon_pos()
    if not daynight.is_night():
        pygame.draw.circle(screen,(255,255,0),(sun_x,sun_y),30) # sun
    else:
        pygame.draw.circle(screen,(200,200,255),(sun_x,sun_y),25) # moon

    # Draw clouds
    for c in clouds: c.draw(screen)

    # Draw buildings
    for b in buildings: b.draw(screen,night=daynight.is_night())

    # Draw trees and monkey
    for t in trees: t.draw(screen)
    monkey.draw(screen)

    # Draw road
    pygame.draw.rect(screen,(50,50,50),(0,ground_y,WIDTH,100))
    for i in range(0,WIDTH,40):
        pygame.draw.rect(screen,(255,255,255),(i,ground_y+45,20,5))

    # Draw vehicles and pedestrians
    for v in vehicles: v.draw(screen)
    for p in pedestrians: p.draw(screen)

    # Draw traffic lights
    for tl in traffic_lights: tl.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
