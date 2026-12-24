from datetime import datetime#012

now = datetime.now()#012

def log(input_string):#함수만들고 입력값이 로그 찍혀서 파라미터 잡아둠 #012
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"{now} : {input_string}\n")

def log_record_error(i) :#수만들고 입력값이 로그 찍혀서 파라미터 잡아둠 #012 #014
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"{now} : {i}\n")