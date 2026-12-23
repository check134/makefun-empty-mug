LINE = "hey. ur mug here. empty since 11, just cold dregs and a brown ring. u've read that email 4 times. it's 3pm. refill me or i retire as a pen holder. i HATE pens"

def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

if __name__ == "__main__":
    main()
