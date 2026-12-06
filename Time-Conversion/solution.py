s = input().strip()

period = s[-2:]
hour = int(s[:2])

if period == "AM":
    if hour == 12:
        hour = 0
else:
    if hour != 12:
        hour += 12

print(f"{hour:02d}{s[2:8]}")
