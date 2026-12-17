import math

print("===== Reading Time Calculator =====")

text = input("Enter your paragraph: ")

words = text.split()
word_count = len(words)

if word_count == 0:
    print("Please enter some text.")
else:
    reading_speed = 200

    reading_seconds = math.ceil(
        (word_count / reading_speed) * 60
    )

    reading_minutes = math.ceil(
        word_count / reading_speed
    )

    print("\n----- Reading Result -----")
    print("Total words:", word_count)
    print("Estimated reading time:", reading_minutes, "minute(s)")
    print("Reading time in seconds:", reading_seconds, "seconds")
