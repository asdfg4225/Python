import pygame
from pygame.locals import *
from utils import *
from const import *

class Player(pygame.sprite.Sprite):
    def __init__(self,imgPaths,x,y,xMin,xMax):          #imgPaths是一个列表，其中包含了玩家角色的不同图像文件路径 #x和y定义了玩家角色的初始位置 #xMin和xMax分别定义了玩家角色可以移动的最左和最右边界
        super(Player,self).__init__()                   #调用了父类 Sprite 的构造函数，确保任何必要的初始化步骤都被执行 #super() 函数在 Python 中用于调用基类（父类）的一个方法
        self.images=[]                                  #存储玩家角色的图像
        self.imageIndex=0                               #跟踪当前显示的图像索引
        self.posX=x                                     
        self.posY=y                                     #存储玩家角色的位置坐标
        self.posXMin=xMin
        self.posXMax=xMax                               #存储玩家角色的水平移动边界
        self.preChangeTime=getCurrentTime()
        for path in imgPaths:
            img=pygame.image.load(path)                                                     #加载图像文件
            img=pygame.transform.scale(img,(PLAYER_SIZE_W,PLAYER_SIZE_H))                   #调整玩家图像大小
            self.images.append(img)
            
    def GetRect(self):
        image = self.images[self.imageIndex]                    #选择当前要使用的图像
        rect=image.get_rect()
        rect.x=self.posX
        rect.y=self.posY
        return rect
    
    def draw(self,surface):
        image=self.images[self.imageIndex]
        surface.blit(image,self.GetRect())
        
    def update(self):
        if getCurrentTime()-self.preChangeTime>100:
            self.preChangeTime=getCurrentTime()                             #设置延时，只有当两次执行之间的时间间隔超过了50毫秒，才会更新self.preChangeTime
            self.imageIndex=(self.imageIndex+1)%len(self.images)            #让玩家动起来
            
        pressed=pygame.key.get_pressed()                                    #这一行代码获取了所有按键的状态。pygame.key.get_pressed() 返回一个元组，其中每个元素对应一个键位的状态（按下或未按下）。每个键位都有一个对应的索引，如果键位被按下，则该位置上的值为True，否则为False
        if pressed[K_LEFT]:                                                 #pressed[K_LEFT] 检查左箭头键是否被按下。如果左箭头键被按下，pressed[K_LEFT] 的值将是 True，条件成立，进入 if 语句块
            if self.posX>self.posXMin:
                self.posX-=3
        if pressed[K_RIGHT]:
            if self.posX<self.posXMax:
                self.posX+=3
        