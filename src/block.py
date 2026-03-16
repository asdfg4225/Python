import pygame
from const import *

class Block(pygame.sprite.Sprite):      #Block类继承自pygame的sprite.Sprite模块
    def __init__(self,blockType,rowIdx,colIdx,relativePos):
        super(Block,self).__init__()
        self.blockType=blockType        #设置方块类型
        self.image=pygame.image.load( BLOCK_RES_FMT % blockType )       #根据方块类型加载相应的图像资源
        self.iamge=pygame.transform.scale(self.image,(SPRITE_SIZE_W,SPRITE_SIZE_H))         #调整图像大小
        self.rect=self.image.get_rect()             #self.image是一个Pygame的Surface对象，surface是pygame里的一个类，表示一个位图       
                                                    #get_rect()是Surface类的一个方法，用于获取当前Surface对象的矩形区域，这个矩形区域是一个Rect对象，表示图像的位置和尺寸信息
                                                    #Rect是pygame中的一个类，表示一个矩形区域，主要有x,y,width和height 4个属性
        self.rect.x=relativePos[1]+colIdx * self.rect.width         #设置矩形的x坐标，relativePos是一个包含2个元素的列表，表示基于某个基准点的偏移量，relativePos[0]是x方向上的相对位置偏移量
        self.rect.y=relativePos[0]+rowIdx * self.rect.height        #设置矩形的y坐标，relativePos[1]是y方向上的相对位置偏移量
    def draw(self,surface):         #绘制方块
        surface.blit(self.iamge,self.rect)
        
    def GetBlockType(self):            #返回方块类型
        return self.blockType
    
    def GetRect(self):              #返回方块的矩形区域
        return self.rect
    