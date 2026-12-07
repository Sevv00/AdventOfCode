def main(input_file: str):
    hist = {}
    with open(input_file, "r", encoding="utf-8") as data:
        for line in data:
            if line in  hist:
                hist[line] = hist[line] + 1
            else:
                hist[line] = 1
    sorted_hist = dict(sorted(hist.items(), key = lambda item: item[1], reverse=True))
    keys = sorted_hist.keys()
    res = 1
    count = 0
    for key in keys:
        res *= int(key)
        count+=1
        if count == 3:
            break
    print(res)

if __name__ == "__main__":
    main("input1.txt")