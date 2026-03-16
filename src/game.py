from level import *
from block import *
from player import *
from ball import *
from const import *

class Game(object):
    def __init__(self,surface):
        self.surface=surface
        self.Load(1)        #调用Load方法加载第一个关卡(参数为1)
        
    def Load(self,lv):  
        self.level=Level(lv)
        self.isGameOver=False
        self.balls=[]
        self.loadBlockImages()          #调用loadBlockImages方法来加载关卡中的方块图像
        self.loadPlayer()               #加载玩家图像
        self.loadOneBall(self.player.GetRect().x,self.player.GetRect().y-SPRITE_SIZE_H-5,1,-1)          #球的位置和方向为玩家右上角45度
        
    def loadBlockImages(self):
        self.blocks=[]
        for block in self.level.GetBlocks():        #遍历由Level类的GetBlocks方法返回的方块列表
            sp=Block(block[2],block[0],block[1],(0,0))          #对于每一个方块，创建一个新的Block类的实例
            self.blocks.append(sp)
            
    def update(self):
        if self.isGameOver:
            return
        self.player.update()
        [ball.update() for ball in self.balls]                  #更新球的位置
        self.checkBallBlockCollide()
        self.checkBallPlayerCollide()
        if self.isGameWin():
            self.Load(self.level.level+1)                       #下一关
            
        flag=True                                               #如果所有的球都在屏幕外，设置关卡失败
        while flag:
            flag=False
            for ball in self.balls:
                if ball.GetRect().y>GAME_SIZE[1] or ball.GetRect().x<0 or ball.GetRect().x>GAME_SIZE[0]:
                    self.balls.remove(ball)
                    flag=True
                    break
        if len(self.balls)==0:
            self.isGameOver=True
    
    def draw(self):
        if self.isGameOver:
            img=pygame.image.load(GAME_OVER_RES)
            img = pygame.transform.scale(img, (GAME_SIZE[0], GAME_SIZE[1]))             #调整结束图像的大小111
            self.surface.blit(img,img.get_rect())            
            # 检测空格点击事件
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.Load(self.level.level)  # 重载当前关卡
        
            return
        self.player.draw(self.surface)                          #绘制玩家图像
        [block.draw(self.surface) for block in self.blocks]
        [ball.draw(self.surface) for ball in self.balls]
        
    def loadPlayer(self):
        self.player=Player(
            PLAYER_RES,
            (GAME_SIZE[0] - PLAYER_SIZE_W)/2,GAME_SIZE[1] - PLAYER_SIZE_H,              #GAME_SIZE[0] - PLAYER_SIZE_W)/2使玩家位于屏幕中央 GAME_SIZE[1] - PLAYER_SIZE_H使玩家位于屏幕底部
            SPRITE_SIZE_W,GAME_SIZE[0] - PLAYER_SIZE_W - SPRITE_SIZE_W)
        
    def loadOneBall(self,x,y,dirX,dirY):
        ball=Ball(BALL_RES,x,y,dirX,dirY)
        self.balls.append(ball)
        
    def checkBallBlockCollide(self):                    #球与砖块碰撞函数
        for ball in self.balls:
            for block in self.blocks:
                if ball.GetRect().colliderect(block.GetRect()):
                    ball.changeDirection(block.GetRect())
                    self.processBlock(ball,block)           #原先为self.blocks.remove(block)
                    break
    
    def checkBallPlayerCollide(self):                   #玩家与球的碰撞
        for ball in self.balls:
            if ball.GetRect().colliderect(self.player.GetRect()):
                ball.changeYDirection(self.player.GetRect())
                break
                
    def processBlock(self,ball,block):                  #对不同类型砖块的碰撞处理
        if block.GetBlockType()==BlockType.NORMAL:
            self.blocks.remove(block)
        if block.GetBlockType()==BlockType.COPY:
            self.blocks.remove(block)
            self.copyBalls()
        if block.GetBlockType()==BlockType.SPEED_UP:
            self.blocks.remove(block)
            ball.SetSpeed(1.5)
        if block.GetBlockType()==BlockType.SPEED_DOWN:
            self.blocks.remove(block)
            ball.SetSpeed(0.2)
            
    def copyBalls(self):                                #复制篮球
        balls=[ball for ball in self.balls]
        for ball in balls:
            self.loadOneBall(ball.GetRect().x,ball.GetRect().y,1,-1)
            
    def isGameWin(self):                                #所有非墙的砖块消失就算胜利
        for block in self.blocks:
            if block.GetBlockType()!=BlockType.WALL:
                return False
        return True
    