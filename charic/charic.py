
# 캐릭터 관련된 거것을 모아둠 #010
from log import log_record_error #014




def ini_read(name): #ini파일을 읽어오는 함수
    try:#시도
        with open(f"charic/{name}.ini", "r", encoding="utf-8") as f: #007
                    damage = f.readlines()
                    damagel = [int(x.strip()) for x in damage]
        return damagel #리스트가 들어감
    except FileNotFoundError as e : #014
        log_record_error(e)
        with open(f"charic/{name}.ini", "w", encoding="utf-8") as f:
             for i in range(4):
                 f.write("0\n") 

        return [0, 0, 0, 0] #기본값 반환

4


class Interface(): #인터페이스 밑에 함수 명을 똑같이 써서 함수 이름을 정의해서 상속시킴
    #008
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self): #009
        pass
    def _4th_skill(self): #009
        pass
    

class DemonAvenger(Interface): #005

    def __init__(self): #007

        self.damagelist = ini_read("DemoAvenger") #원하는 ini을 불러올 수 있음

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}") #007

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}") #007

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self): #009
             for i in range(5):
                 print(f"데미지 {self.damagelist[3]}")         

class Lete(Interface):

    def __init__(self): #007

        self.damagelist = ini_read("Lete")


    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self):#009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}") 

    def _4th_skill(self): #009
        for i in range(5):
            print(f"데미지 {self.damagelist[3]}") 

class Len(Interface):#011

    def __init__(self): #007

        self.damagelist = ini_read("Len")


    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self):#009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")    

    def _4th_skill(self): #009
             for i in range(5):
                 print(f"데미지 {self.damagelist[3]}")                     

class Arch(Interface):#011  #015

    def __init__(self): #007

        self.damagelist = ini_read("Arch")


    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self):#0
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self): #009
             for i in range(5):
                 print(f"데미지 {self.damagelist[3]}")                      