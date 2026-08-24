num = int(input("Enter a number: "))

reverse = int(str(num)[::-1])

if num == reverse:
    print(f"the number {num} is Palindrome number")
else:
    print(f"the number {num} is not palindrome number")
