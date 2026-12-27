import re


def main():
    print(convert(input("Hours: ")))


TIME_PATTERN = r"(0?[1-9]|1[0-2])(?::([0-5]\d))?\s(AM|PM)"


def convert_time(time):
    match = re.fullmatch(TIME_PATTERN, time, re.IGNORECASE)
    if match is None:
        raise ValueError("Invalid time")

    hour = int(match.group(1))
    minute = int(match.group(2) or 0)
    period = match.group(3).upper()

    if period == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12

    return f"{hour:02d}:{minute:02d}"


def convert(s):
    timeparts = s.split(" to ")
    if len(timeparts) != 2:
        raise ValueError("Invalid range")

    return f"{convert_time(timeparts[0])} to {convert_time(timeparts[1])}"


if __name__ == "__main__":
    main()