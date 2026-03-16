import pygame
from pygame.locals import *
from utils import *
from const import *

class Ball(pygame.sprite.Sprite):
    def __init__(self,imgPath,x,y,dirX,dirY):
        super(Ball,self).__init__()
        self.posX=x
        self.posY=y
        self.dirX=dirX
        self.dirY=dirY
        self.speed=0.5                             #分别存储位置，方向与速度
        img=pygame.image.load(imgPath)
        img=pygame.transform.scale(img,(SPRITE_SIZE_W,SPRITE_SIZE_H))
        self.image=img
        self.rect=img.get_rect()
        self.preRotateTime=0
        #self.jntmSound=pygame.mixer.Sound(SoundRes.JNTM)
        #self.ngmSound=pygame.mixer.Sound(SoundRes.NGM)
        
    def update(self):                               #更新球的位置
        self.posX+=self.speed * self.dirX
        self.posY+=self.speed * self.dirY
        self.rect.x=self.posX
        self.rect.y=self.posY
        
        if getCurrentTime()-self.preRotateTime>50:
            self.preRotateTime=getCurrentTime()
            self.image=pygame.transform.rotate(self.image,(getCurrentTime()%4-2)*90)        #旋转的角度取决于当前时间与4取模的结果减去2后乘以90度 #(getCurrentTime()%4)会得到当前时间除以4的余数，结果范围是0到3 #减去2之后，结果范围变成了-2到1 #再乘以90，最终的旋转角度会在-180度到90度之间
        
    def GetRect(self):                              #返回球的矩形区域
        return self.rect
    
    def draw(self,surface):
        surface.blit(self.image,self.GetRect())
        
    def changeDirection(self,rect):                         #改变球的运动方向
        #self.jntmSound.play()
        if abs(self.GetRect().x-rect.x)<=abs(self.GetRect().y-rect.y):
            self.dirY *=-1
        else:
            self.dirX*=-1
            
    def changeYDirection(self,rect):
        #self.ngmSound.play()
        if abs(self.GetRect().x-rect.x)<=abs(self.GetRect().y-rect.y):              #球碰撞玩家后改变方向
            self.dirY*=-1
        else:
            self.dirX*=-1
            if self.dirY>0:
                self.dirY*=-1
                
    def SetSpeed(self,speed):               #控制速度
        self.speed=speed