import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    htmlpattern = r'^<iframe\b.*?\bsrc\s*=\s*"(.+)"'
    urlpattern = r"^(?:https?://(?:www\.)?youtube\.com/embed/(.+)+/?$)"

    htmlmatch = re.search(htmlpattern, s, re.IGNORECASE)
    if not htmlmatch:
        return "None"

    urlmatch= re.search(urlpattern,htmlmatch.group(1), re.IGNORECASE)
    if (not urlmatch):
        return "None"

    return f"https://youtu.be/{urlmatch.group(1)}"



if __name__ == "__main__":
    main()
