s = "Ravi Kumar, ravi@MAIL.com, chennai"

name, email, city = s.strip() .split (",")

print(email.lower(), city.title(), name.upper())

print (name[0], name[-5:], name [ ::- 1])

print("Order " + str(1001), f"{2449.5:,.2f}", "{} paid {}".format("Ravi", 540))

print("MAIL" in email, email.startswith("ravi"), email. replace ("MAIL", "gmail"))

print("-".join(["2026", "12", "15"]), "abc".isalpha(), "42".isdigit ())