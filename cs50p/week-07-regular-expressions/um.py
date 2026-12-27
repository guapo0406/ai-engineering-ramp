import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    umpattern = r"(\bum\b)"
    cnt = re.findall(umpattern, s, re.IGNORECASE)
    return len(cnt)


if __name__ == "__main__":
    main()