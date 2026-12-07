from utils.utils import read_input

def decode_it(barcode):
    distinct_chars = list(set(barcode.replace("?", "")))
    if len(distinct_chars) in {0, 1}:
        return 1

    pattern_len = 1
    while True:
        barcode_idx = 0
        if barcode[barcode_idx] == "?":
            



if __name__ == "__main__":
    barcodes = read_input(2026, 4, "sample")

    for barcode in barcodes:
        decode_it(barcode)