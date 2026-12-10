keyboard = [{"q":0, "w":1, "e":2, "r":3, "t":4, "y":5, "u":6, "i":7, "o":8, "p":9},
            {"a":0, "s":1, "d":2, "f":3, "g":4, "h":5, "j":6, "k":7, "l":8},
            {"z":0, "x":1, "c":2, "v":3, "b":4, "n":5, "m":6}]

keyboard_list = [["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
                 ["a", "s", "d", "f", "g", "h", "j", "k", "l"],
                 ["z", "x", "c", "v", "b", "n", "m"]]
logic = 0
while True:
  mode = input("Enter action (e/d): ")
  if mode == "e":
    logic = 1
    break
  elif mode == "d":
    logic = -1
    break
text = input("Enter text: ")

answer = ""
row = -1
for char in text:
    for i in range(3):
        if char in keyboard[i]:
            row = i
    if row != -1:
        temp = keyboard[row][char] + logic
        if temp >= len(keyboard[row]):
            temp = 0
        elif temp < 0:
            temp = len(keyboard[row]) - 1
        answer += keyboard_list[row][temp]
    else:
        answer += char

    row = -1

print(answer)