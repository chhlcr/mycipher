import sys
def main():
    if len(sys.argv) < 2:
        return
    shift = int(sys.argv[1])
    raw_input_data = sys.stdin.read()
    encoded_chars = []
    for char in raw_input_data.upper():
        if 'A' <= char <= 'Z'
        shifted_index = (ord(char) - 65 + shift) % 26
        encoded_chars.append(chr(shifted_index + 65))
    output = ""
    block_count = 0

    for i, char in enumerate(encoded_chars):
        output += char

        if (i + 1) % 5 == 0:
            output += " "
            block_count += 1
            if block_count % 10 == 0:
                output = output.strip() + "\n"
                block_count = 0
    print(output.strip())

if __name__ == "__main__":
    main()
