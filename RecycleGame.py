import pygame
import random
pygame.init()
#set dimensions of the screen
screen = pygame.display.set_mode((1000,1000))
box = pygame.image.load("Box.png")
pencil = pygame.image.load("Pencil.png")
bag = pygame.image.load("Paper Bag.png")
bag = pygame.transform.scale(bag,(50,50))
image = [box,pencil,bag]
score = 0
font = pygame.font.SysFont("Agency FB",36)
text = font.render("Your Score Is = " + str(score),True,"White")
class Bin(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.image = pygame.image.load("BIn.png")
        self.image = pygame.transform.scale(self.image,(75,100))
        self.rect = self.image.get_rect()
        self.rect.center = self.x, self.y
bin = Bin(300,300)
bingroup = pygame.sprite.Group()
bingroup.add(bin)
class Nonrecycle(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.image = pygame.image.load("Plastic Bag.png")
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect()
        self.rect.center = self.x, self.y
nonrecyclegroup = pygame.sprite.Group()
for i in range(20):
    x = random.randint(50,950)
    y = random.randint(50,950)
    pbag = Nonrecycle(x,y)
    nonrecyclegroup.add(pbag)
class Recycleitems(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.image  = random.choice(image)
        self.rect = self.image.get_rect()
        self.rect.center = self.x, self.y
recyclegroup = pygame.sprite.Group()
for i in range(20):
    x = random.randint(50,950)
    y = random.randint(50,950)
    pbag = Recycleitems(x,y)
    recyclegroup.add(pbag)
run = True
while run:
    screen.fill("Blue")
    screen.blit(text,(20,25))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.MOUSEMOTION:
            pos = pygame.mouse.get_pos()
            x = pos[0]
            y = pos[1]
            bin.rect.center = x,y
    recyclelist = pygame.sprite.spritecollide(bin,recyclegroup,True)
    for items in recyclelist:
        score = score + 1
        text = font.render("Your Score Is = " + str(score),True,"White")
    nonrecyclelist = pygame.sprite.spritecollide(bin,nonrecyclegroup,True)
    for items in nonrecyclelist:
        score = score - 1
        text = font.render("Your Score Is = " + str(score),True,"White")
    bingroup.draw(screen)
    nonrecyclegroup.draw(screen)
    recyclegroup.draw(screen)
    pygame.display.update()
