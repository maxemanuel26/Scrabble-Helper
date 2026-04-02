scrabble_values = {
    'A': 1, 'E': 1, 'I': 1, 'L': 1, 'N': 1, 'O': 1, 'R': 1, 'S': 1, 'T': 1, 'U': 1,
    'D': 2, 'G': 2,
    'B': 3, 'C': 3, 'M': 3, 'P': 3,
    'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
    'K': 5,
    'J': 8, 'X': 8,
    'Q': 10, 'Z': 10
}


letters = input("enter your letters in the format (a,b,c): ").upper().split(',')
valid_words = []

with open("dictionary.txt") as words:
    for word in words:
        word = word.strip()
        temp_letters = letters[:]
        valid = True
        for letter in word:
            if letter in temp_letters:
                temp_letters.remove(letter)
            else:
                valid = False
                break
        if valid:
            valid_words.append(word)

scores = []
for word in valid_words:
    points = 0
    for letter in word:
        if letter.upper() in scrabble_values:
            points += scrabble_values[letter.upper()]
        else:
            points += 0
    scores.append(points)

if scores:
    highest = max(scores)
    print(f"The folowing will get you {highest} points:")
    for score in range(len(scores)):
        if scores[score] == highest:
            print(f"- {valid_words[score]}")
else:
    print("No valid words found")
