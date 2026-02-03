palindrome = input("Write A Number Having Same Sequence From Left Or From Right :")
n = len(palindrome)
i = -1
p = 0
palindrome_value = True
while abs(i) < int((n/2) + 1):
    if palindrome[i] != palindrome[p]:
        palindrome_value = False
        break
    p += 1
    i -= 1
if  palindrome_value:
    print(f"The Value You Have Given {palindrome} Is A Palindrome")
else:
    print(f"The Value You Have Given {palindrome} Is Not A Palindrome")

 