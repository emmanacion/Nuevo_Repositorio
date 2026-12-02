def test_login(user, password):
    if user == "admin" and password == "1234":
        print("Login SUCCESS")
    else:
        print("Login FAIL")

test_login("admin", "1234")
test_login("user", "0000")
