# Initial Justice League list
justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]

print("Original List:", justice_league)

# 1. Calculate number of members
print("1. Number of members:", len(justice_league))


# 2. Add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("2. After adding Batgirl & Nightwing:", justice_league)


# 3. Move Wonder Woman to beginning (leader)
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("3. Wonder Woman becomes leader:", justice_league)


# 4. Insert Superman between Aquaman and Flash
justice_league.remove("Superman")

aquaman_index = justice_league.index("Aquaman")
flash_index = justice_league.index("Flash")

insert_pos = min(aquaman_index, flash_index) + 1
justice_league.insert(insert_pos, "Superman")

print("4. After separating Aquaman and Flash:", justice_league)


# 5. Replace with new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("5. New team:", justice_league)


# 6. Sort alphabetically
justice_league.sort()
print("6. Sorted team:", justice_league)

print("New Leader:", justice_league[0])