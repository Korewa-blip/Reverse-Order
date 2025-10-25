#I did not know how to do this so I got some help from Someone
s = input("Enter a number: ").strip()

if s == "":
    print("No input entered.")
else:
    digit_count = sum(1 for ch in s if ch.isdigit())
    print(f"Total digits in the input: {digit_count}")
