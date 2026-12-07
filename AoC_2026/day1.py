def main(input_file: str, list_desc: bool):
    hist = {}
    with open(input_file, "r", encoding="utf-8") as data:
        for line in data:
            formated_line = int(line)
            if formated_line in  hist:
                hist[formated_line] = hist[formated_line] + 1
            else:
                hist[formated_line] = 1
    sorted_hist = dict(sorted(hist.items(), key = lambda item: item[1], reverse=list_desc))
    print(sorted_hist)
    keys = sorted_hist.keys()
    res = 1
    count = 0
    for key in keys:
        res *= key
        count+=1
        if count == 3:
            break
    print(res)

if __name__ == "__main__":
    main("input1.txt", True)
    main("input1.txt", False)