try:
    b=int(input("Enter the number:"))
    a=10
    ans=a/b
except ZeroDivisionError:
    print("Enter valid value")
except ValueError:
    print("Plize Enter the int value")
else:
    print("kiya klar rahe ho")

finally:
    print("run karo na bhai")