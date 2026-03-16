class Level(object):    #创建一个名为Level的类
    def __init__(self,level):   #__init__是一个类的初始化方法，当创建类的新实例时，这个方法会自动被调用，self参数是对当前实例对象的引用，level参数是传递给构造函数的数据
        self.blocks=[]
        self.level=level
        with open('data/level/' + str(self.level) + '.x','r') as f:     #打开文件，str将self.level转换为字符串，用于拼接成完整的路径
            r=0     #初始化变量，追踪当前行
            for line in f.readlines():      #for line in f:
                col=len(line)       #计算当前行的字符数
                for c in range(col-1):      #遍历当前行,col-1为了避免遍历到'\n'
                    if line[c]!='0':
                        self.blocks.append( (r,c,int(line[c]))  )
                r+=1        #处理下一行
                
    def GetBlocks(self):
        return self.blocks