GAME_SIZE=(1060,850)   #窗口的宽高,宽800,高600
PLAYER_SIZE_W=96
PLAYER_SIZE_H=128   #玩家的尺寸
SPRITE_SIZE_W=55    #砖块和篮球的宽度都是40
SPRITE_SIZE_H=55    #砖块和篮球的高度都是40

PLAYER_RES=(    #玩家的资源文件路径
    'res/player/0.png',
    'res/player/1.png',
    'res/player/2.png',
    'res/player/3.png',
    'res/player/4.png',
    'res/player/5.png',
    'res/player/6.png',
)

BALL_RES="res/ball.png"     #篮球的资源文件路径
BLOCK_RES_FMT="res/block/%d.png"       #砖块的资源文件路径     #%d是一个占位符，表示一个整数，可以替换%d来引用不同的砖块图片
GAME_OVER_RES="res/lose.png"

class BlockType:
    NULL=0
    SPEED_UP=1
    NORMAL=2
    COPY=3
    SPEED_DOWN=6
    WALL=9
    
class SoundRes:
    JNTM='snd/jntm.WAV'
    NGM='snd/niganma.WAV'