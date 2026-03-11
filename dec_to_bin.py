

def dec_to_bin(dec_num):
    box = []
    pwrs_of_2 = [128, 64, 32, 16, 8, 4, 2, 1]

    for x in pwrs_of_2:
        if dec_num >= x:
            dec_num -= x
            box.append('1')
        else:
            box.append('0')
    

    return ''.join(box)

print(dec_to_bin(47)) 
