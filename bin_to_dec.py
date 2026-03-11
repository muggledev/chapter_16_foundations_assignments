


def bin_to_dec(bin_str):
    dec = 0
    powers = [128, 64, 32, 16, 8, 4, 2, 1]
    
    for index, x in enumerate(bin_str):
        if x == "1":
            dec += powers[index]
    return dec

print(bin_to_dec("01001001"))