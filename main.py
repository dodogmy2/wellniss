from charic.charic import *
from log import log

import json
import getpass


# =================================
# 1. 회원 정보 관리
# =================================

# 회원 정보 불러오기
def load_users():
    with open("user.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return data["users"]


# 회원 정보 저장하기
def save_users(users):
    data = {"users": users}

    with open("user.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


# 로그인 기능
def login():
    username = input("아이디 입력: ")
    password = input("비밀번호: ")

    users = load_users()

    for user in users:
        if (user["username"] == username
                and user["password"] == password):

            print("로그인 성공!")
            print("환영합니다,", username)
            return True

    print("아이디 또는 비밀번호가 틀렸습니다.")
    return False


# 회원가입 기능
def register():
    print("회원가입을 시작합니다.")

    users = load_users()

    username = input("신규 아이디: ").strip()
    print("아이디 입력 완료!")

    password = input("신규 비밀번호: ")
    print("비밀번호 입력 완료!")

    if not username or not password:
        print("아이디와 비밀번호를 입력하세요.")
        return

    # 아이디 중복 확인
    for user in users:
        if user["username"] == username:
            print("이미 사용 중인 아이디입니다.")
            return

    print("회원정보 확인 완료!")

    users.append({
        "username": username,
        "password": password
    })

    save_users(users)

    print("회원가입이 완료되었습니다!")


# 회원 관리 메뉴
def member_menu():

    while True:

        print("\n===== 회원 관리 프로그램 =====")
        print("1. 기존 아이디로 로그인")
        print("2. 신규 아이디 회원가입")
        print("3. 프로그램 종료")

        choice_num = input("메뉴 선택: ")

        if choice_num == "1":

            if login():
                return True

        elif choice_num == "2":

            register()

        elif choice_num == "3":

            print("프로그램을 종료합니다.")
            return False

        else:
            print("잘못된 선택입니다.")


# =================================
# 2. 캐릭터 선택
# =================================

def choice():

    while True:

        i = input("캐릭터를 선택해주세요: ")

        log(i)

        if i == '데몬어벤져':
            return DemonAvenger()

        elif i == '레테':
            return Lete()

        elif i == '렌':
            return Len()

        elif i == '아크':
            return Arch()

        else:
            print("다시 입력해주세요")


# =================================
# 3. 게임 실행
# =================================

def game_main(charic):

    print("입력을 해주세요")
    i = input()

    log(i)

    if i == '1':
        print("전진")

    elif i == '2':
        print("후진")

    elif i == '3':
        print("점프")

    elif i == '4':
        print("하단 점프")

    elif i == '5':
        print("공격")

    elif i == 'q':
        charic._1st_skill()

    elif i == 'w':
        charic._2nd_skill()

    elif i == 'e':
        charic._3rd_skill()

    elif i == 'r':
        charic._4th_skill()

    elif i == '0':
        return 0


# =================================
# 4. 프로그램 시작
# =================================

if __name__ == '__main__':

    # 로그인 및 회원가입 메뉴
    if member_menu():

        # 로그인 성공 후 캐릭터 선택
        charic = choice()

        # 게임 실행
        flag = True

        while flag:

            main_result = game_main(charic)

            if main_result == 0:
                flag = False

        print("게임을 종료합니다")