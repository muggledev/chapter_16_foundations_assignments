
# ********NUMBER 1: HEXIDECIMAL TO DECIMAL CONVERSION************

def hex_to_dec(hex_str):
    dec = 0
    hex_values = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9,
                  'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15}
    hex_powers = [4096, 256, 16, 1]

    for index, x in enumerate(hex_str):
        hex_value = hex_values[x]
        product = hex_value * hex_powers[index]
        dec += product
    return dec

print(hex_to_dec('4BD7'))




# ********NUMBER 2: DECIMAL TO HEXIDECIMAL CONVERSION************

def dec_to_hex(dec_num):
    hex_num = ''
    hex_values = {0: '0', 1: '1', 2: '2', 3: '3', 4: '4', 5: '5', 6: '6', 7: '7', 8: '8', 9: '9',
                  10: 'A', 11: 'B', 12: 'C', 13: 'D', 14: 'E', 15: 'F'}
    
    if dec_num == 0:
        return '0'

    while dec_num > 0:
        remainder = dec_num % 16
        hex_num = hex_values[remainder] + hex_num
        dec_num //= 16

    return hex_num

print(dec_to_hex(4707))


