import pygame,sys
from pygame.locals import *
from game import *
from const import *

pygame.init()
DISPLAYSURF=pygame.display.set_mode(GAME_SIZE)      #生成一个窗口
game=Game(DISPLAYSURF)                #实例化game对象

while True:                                     #死循环（主循环），处理按键逻辑
    for event in pygame.event.get():            #通过pygame.event.get()获取所有等待处理的事件，Pygame事件队列会保存用户的各种输入操作（比如按键、鼠标移动、窗口关闭等），此函数每次调用都会返回一个事件列表。循环遍历这个列表，检查每个事件的类型
        if event.type == QUIT:                  #当用户尝试关闭窗口时，会生成一个QUIT事件
            pygame.quit()                       #pygame.quit()来清理Pygame使用的资源。这个函数会清理Pygame初始化的所有模块，确保程序正常退出，避免资源泄露
            sys.exit()                          #终止Python解释器运行当前脚本
    game.update()
    DISPLAYSURF.fill((255,255,255))         #每个数字代表红，绿，蓝三种颜色的强度，范围从0到255
    game.draw()
    pygame.display.update()         #更新显示，刷新屏幕内容