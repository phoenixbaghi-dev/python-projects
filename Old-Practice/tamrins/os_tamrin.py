with open("tamrins/scores.txt", "w") as file:
    file.write (int("15" "18" "20"))
with open("tamrins/scores.txt", "r") as file:
    
    for line in file:
        print(line.strip())
