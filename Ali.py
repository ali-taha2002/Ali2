#علي طه محمد (كروب B)

import hashlib
import requests
import getpass

def check_password_stolen(password: str) -> int:
    """إرجاع عدد المرات التي ظهرت فيها كلمة المرور في قاعدة pwnedpasswords (أو 0 إذا لم توجد)."""
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    for line in resp.text.splitlines():
        h, count = line.split(':')
        if h == suffix:
            return int(count)
    return 0

if __name__ == "__main__":
    try:
        username = input("اسم المستخدم (اضغط Enter لاستخدام 'your_username'): ").strip() or "your_username"
        # استخدم getpass حتى لا تظهر كلمة المرور على الشاشة
        password_to_check = getpass.getpass("أدخل كلمة المرور للفحص (لن تظهر أثناء الكتابة): ")

        if not password_to_check:
            print("لم تدخل كلمة مرور. الخروج.")
        else:
            count = check_password_stolen(password_to_check)
            if count:
                print(f" المستخدم '{username}': كلمة المرور المدخلة ظهرت {count} مرة في التسريبات.")
            else:
                print(f" المستخدم '{username}': كلمة المرور المدخلة لم تُعثر في قواعد التسريبات.")
    except requests.RequestException as e:
        print("حدث خطأ أثناء الاتصال بالإنترنت أو API:", e)
    except Exception as e:
        print("حدث خطأ غير متوقع:", e)
