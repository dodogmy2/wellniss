def register():
    print("회원가입을 시작합니다.")

    users = load_users()

    username = input("신규 아이디: ").strip()

    print("비밀번호 입력을 시작합니다.")

    password = input("신규 비밀번호: ")

    print("비밀번호 입력 완료!")

    print("입력한 비밀번호:", password)