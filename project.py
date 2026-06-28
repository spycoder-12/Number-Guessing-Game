import random

print("----> NUMBER GUESSING GAME <----")


num = random.randint(1,100)
tries = 0

while True:
	guess = int(input("Guess your number : "))
	if num == guess:
		tries += 1
		print(f"You are right, You are tries in {tries} tries")
		break
	elif(num < guess):
		print("Little bit lower")
		tries += 1

	elif(num > guess):
		print("Little bit higher")
		tries += 1
	else:
		tries += 1
		print("Sorry You are wrong")
		