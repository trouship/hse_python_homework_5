from datetime import datetime

while True:
    inp = input("Введите газету и дату или q: ")
    if inp == "q":
        break

    try:
        strDate = inp.split("—")[1].strip()
    except:
        continue

    try:
        date = datetime.strptime(strDate, "%A, %B %d, %Y")
    except:
        try:
            date = datetime.strptime(strDate, "%A, %d.%m.%y")
        except:
            try:
                date = datetime.strptime(strDate, "%A, %d %B %Y")
            except:
                continue

    print(date.date())

print("end")