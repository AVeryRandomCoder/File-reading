with open("Dante.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
with open("data.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())  # strip() removes extra spaces/newlines
with open("data.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    print(lines)
with open("data.txt", "r", encoding="utf-8") as file:
    part = file.read(10)  # reads first 10 characters
    print(part)

