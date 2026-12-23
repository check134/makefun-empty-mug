LINE = "hey. ur mug. empty since 11, cold dregs + a brown ring. u yawned thru that 2pm call. it's 3pm. refill me or i retire as a pen holder. i HATE pens. they leak"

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
