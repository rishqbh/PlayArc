import pygame

class Player:
    def __init__(self,player,x,y,flip,data,s_sheet,animation_steps,sound):
        self.player = player
        self.rect = pygame.Rect((x,y,100,240))
        self.scale = data[1]
        self.size = data[0]
        self.offset = data[2]
        self.animation_list = self.load_img(s_sheet,animation_steps)
        self.action = 0 # action is for determining in which state the player is in || 0 for idle, 1 is run, 2 is jump, 3 is attack1, 4 is attack2, 5 hit, 6 death  
        self.frame_index = 0
        self.image = self.animation_list[self.action][self.frame_index]
        self.update_time = pygame.time.get_ticks() 
        self.vel = 0 
        self.can_jump = True
        self.attacking = False
        self.attacking_type = 0
        self.health = 100
        self.alive = True
        self.flip = flip
        self.running = False
        self.attack_cooldown = 10
        self.hit = False
        self.attack_sound = sound


    def load_img(self,s_sheet,animation_steps):
     animation_list =[]
     for y,animation in enumerate(animation_steps):
        temp_img_list = []
        for x in range(animation):
            temp_img  = s_sheet.subsurface(x * self.size,y * self.size ,self.size,self.size)
            temp_img_list.append(pygame.transform.scale(temp_img,(self.size * self.scale, self.size*self.scale)))
        animation_list.append(temp_img_list)
     return animation_list
                                
    def move(self,s_width,s_height,surface,target,roundover):
        move_speed = 10
        gravity = 4
        dx = 0
        dy = 0 
        self.running = False
        self.attacking_type = 0


        #player sprites flips and the attacking will also flip depending on the position of opp
        if target.rect.centerx > self.rect.centerx:
            self.flip = False
        else:
            self.flip = True

      #can't perform movement while attacking 
        if self.attacking == False and self.alive == True and roundover == False:

            #player movement
            if self.player == 1:
                key = pygame.key.get_pressed()

                if key[pygame.K_a]:
                    dx -= move_speed
                    self.running = True
                if key[pygame.K_d]:
                    dx += move_speed
                    self.running = True

                #jump work on ground 
                if key[pygame.K_w] and self.can_jump:
                    self.vel -= 35
                    self.can_jump = False
                
                #attacking
                if self.attack_cooldown == 0:   
                    if key[pygame.K_r] and not self.attacking:
                        self.attacking_type = 1
                        self.attack(surface,target)
                        self.attack_cooldown = 10
                    if  key[pygame.K_t]:
                        self.attacking_type = 2
                        self.attack(surface,target)
                        self.attack_cooldown = 10  
            if self.player == 2:
                key = pygame.key.get_pressed()

                if key[pygame.K_KP4]:
                    dx -= move_speed
                    self.running = True
                if key[pygame.K_KP6]:
                    dx += move_speed
                    self.running = True

                #jump work on ground 
                if key[pygame.K_KP8] and self.can_jump:
                    self.vel -= 35
                    self.can_jump = False
                
                #attacking
                if self.attack_cooldown == 0:   
                    if key[pygame.K_SEMICOLON] and not self.attacking:
                        self.attacking_type = 1
                        self.attack(surface,target)
                        self.attack_cooldown = 10
                    if  key[pygame.K_QUOTE]:
                        self.attacking_type = 2
                        self.attack(surface,target)
                        self.attack_cooldown = 10                             

        #gravity
        self.vel += gravity
        dy += self.vel

        #screen boundries
        if  self.rect.left + dx < 0:
            dx = -self.rect.left 
        if  self.rect.right + dx > s_width:
            dx = s_width - self.rect.right
        #ground collision 
        if  self.rect.bottom + dy > s_height - 60:
            dy = s_height - 60 - self.rect.bottom
            self.vel = 0 
            self.can_jump = True

        self.rect.x += dx
        self.rect.y += dy 

    def update(self):
        if self.health <= 0 :
            self.alive = False
            self.update_action(6) # death 
        elif self.hit  == True:
            self.update_action(5) # hit
        elif self.attacking == True:
            if self.attacking_type == 1:
                self.update_action(3) # attack 1
            elif self.attacking_type == 2:
                self.update_action(4) # attack 2             
        elif self.vel < 0:
           self.update_action(2) # jump
        elif self.running == True:
           self.update_action(1) # run
        else:
           self.update_action(0) # 0 idle    
        animation_cooldown = 25
        self.image = self.animation_list[self.action][self.frame_index]
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.frame_index += 1
            self.update_time = pygame.time.get_ticks()
        if self.frame_index >= len(self.animation_list[self.action]):
            self.frame_index = 0
            if self.action == 3 or self.action == 4:
                self.attacking = False  
        if self.alive == False:
            self.frame_index = len(self.animation_list[self.action]) - 1
        else:    
            if self.attack_cooldown > 0:
                self.attack_cooldown -= 1
        #checks hits         
            if self.action == 5 :
                self.hit = False
        #when a player attacks and is hit while attacking then the attack stopps!!
                self.attacking = False
                self.attack_cooldown = 20

            
    def attack(self,surface,target):
            self.attack_sound.play()
            self.attacking = True
            if self.attacking_type == 1:
                if self.rect.centerx <= target.rect.centerx:
                    attack_rect = pygame.Rect(self.rect.centerx,self.rect.y, self.rect.width + 150, self.rect.height - 20)       
                    
                else:
                    attack_rect = pygame.Rect(self.rect.centerx - 130 ,self.rect.y, self.rect.width + 150, self.rect.height - 20)      
                
                if attack_rect.colliderect(target.rect):
                            target.health -= 9
                            target.hit = True
                            print(target.health) 
            else:
                if self.rect.centerx <= target.rect.centerx:
                    attack_rect = pygame.Rect(self.rect.centerx,self.rect.y, self.rect.width + 150, self.rect.height - 20)       
                    
                else:
                    attack_rect = pygame.Rect(self.rect.centerx - 130 ,self.rect.y, self.rect.width + 150, self.rect.height - 20)      
                    
                
                if attack_rect.colliderect(target.rect):
                            target.health -= 13
                            target.hit = True
                            print(target.health)                 

    def update_action(self,new_action):
        if self.action in (5,6) and new_action not in (5,6):
            if self.frame_index < len(self.animation_list[self.action]) - 1 :
                return
        if new_action != self.action:
            self.action = new_action
            self.frame_index = 0
            self.update_time = pygame.time.get_ticks()

    def draw(self, surface):
        img = pygame.transform.flip(self.image, self.flip, False)
        #pygame.draw.rect(surface,(255,0,0),self.rect)
        surface.blit(img,(self.rect.x - self.offset[0] * self.scale ,self.rect.y -self.offset[1] * self.scale))
