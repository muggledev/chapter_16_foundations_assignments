

def bin_to_dec(bin_str):
    
    dec = 0
    powers = [128, 64, 32, 16, 8, 4, 2, 1]
    for index, x in enumerate(bin_str):
        if x == "1":
            dec += powers[index]
    return dec



def dec_to_bin(dec_num):

    dec_num = int(dec_num)
    box = []
    pwrs_of_2 = [128, 64, 32, 16, 8, 4, 2, 1]

    for x in pwrs_of_2:
        if dec_num >= x:
            dec_num -= x
            box.append('1')
        else:
            box.append('0')
    return ''.join(box)



def bin_add(bin_str_1, bin_str_2):

    if len(bin_str_1) != 8 or not all(x in "01" for x in bin_str_1):
        print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
        return None
    
    if len(bin_str_2) != 8 or not all(x in "01" for x in bin_str_2):
        print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
        return None
    
    carry = 0
    result = []

    for i in range(7, -1, -1):
        bit_1 = bin_str_1[i]
        bit_2 = bin_str_2[i]
        
        total = (bit_1 == '1') + (bit_2 == '1') + carry
        
        if total == 0:
            result.append('0')
            carry = 0
        elif total == 1:
            result.append('1')
            carry = 0
        elif total == 2:
            result.append('0')
            carry = 1
        elif total == 3:
            result.append('1')
            carry = 1

    if carry:
        result.append('1')
    
    result_str = ''.join(result[::-1])
    
    return result_str



def bin_sub(bin_str_1, bin_str_2):

    if len(bin_str_1) != 8 or not all(x in "01" for x in bin_str_1):
            print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
            return None
    
    if len(bin_str_2) != 8 or not all(x in "01" for x in bin_str_2):
            print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
            return None
    
    borrow = 0
    result = []
    
    # Subtract binary numbers from right to left
    for i in range(7, -1, -1):
        bit_1 = int(bin_str_1[i])
        bit_2 = int(bin_str_2[i]) + borrow
        
        if bit_1 < bit_2:
            bit_1 += 2  # Borrowing from the next higher bit
            borrow = 1
        else:
            borrow = 0
        
        result_bit = bit_1 - bit_2
        result.append(str(result_bit))
    
    # Since we were appending bits from right to left, reverse the result
    result.reverse()
    
    # Join the result list into a string and print
    result_str = ''.join(result)
    
    return result_str



def bin_mul(bin_str_1, bin_str_2):

    if not all(x in "01" for x in bin_str_1):
        print("\nInvalid input. Please enter a valid binary number.\n")
        return None
    
    if not all(x in "01" for x in bin_str_2):
        print("\nInvalid input. Please enter a valid binary number.\n")
        return None
    
    len1 = len(bin_str_1)
    len2 = len(bin_str_2)
    
    # Initializing a list with a specific size
    result = [0] * (len1 + len2)

    num1 = [int(digit) for digit in bin_str_1]
    num2 = [int(digit) for digit in bin_str_2]
    
    for i in range(len1 - 1, -1, -1):
        carry = 0
        for j in range(len2 - 1, -1, -1):
            new_bin = num1[i] * num2[j] + result[i + j +1] + carry
            result[i + j + 1] = new_bin % 2
            carry = new_bin // 2
        result[j] += carry
    
    result_str = ''.join(map(str, result)).lstrip('0')
    if not result_str:
        return '0'
    return result_str



def bin_div(bin_str_1, bin_str_2):

    if not all(x in "01" for x in bin_str_1):
        print("\nInvalid input. Please enter a valid binary number.\n")
        return None
    
    if not all(x in "01" for x in bin_str_2):
        print("\nInvalid input. Please enter a valid binary number.\n")
        return None
    
    quotient = ''
    remainder = ''

    for bit in bin_str_1:
        remainder += bit
        if int(remainder, 2) >= int(bin_str_2, 2):
            quotient += '1'
            remainder = bin(int(remainder, 2) - int(bin_str_2, 2))[2:]
        else:
            quotient += '0'
        remainder = remainder.lstrip('0')
    if remainder == '':
        remainder = '0'

    return quotient, remainder




print("*** Binary Calculator ***\n------------------------------------------")
while True:
    person = input("""

(B)inary to Decimal Conversion
(D)ecimal to Binary Conversion
(A)dd two Binary Numbers
(S)ubtract two Binary Numbers
(M)ultiply two Binary Numbers
D(i)vide two Binary Numbers
(Q)uit
""").lower()

    if person not in ["b", "d", "a", "s", "m", "i", "q"]:
        print("\nInvalid entry. Please enter B, D, A, S, M, I, or Q\n")
        continue
    
    elif person == "b":
        bin_str = input("\nEnter Binary Number (8-digits):\n\n")

        if len(bin_str) != 8 or not all(x in "01" for x in bin_str):
            print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
        else:
            result = bin_to_dec(bin_str)

            print(f"\nBinary to Decimal Result: {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")


    elif person == "d":
        dec_num = input("\nEnter a Decimal Number (0-255):\n\n")

        if not dec_num.isdigit() or not (0 <= int(dec_num) <= 255):
            print("\nInvalid input. Please enter a valid decimal number (0-255).\n")

        result = dec_to_bin(dec_num)

        if result is None:
            print("\nReturning to main menu...\n")
        else:
            print(f"\nDecimal to Binary Result: {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")

    elif person == "a":
        bin_str_1 = input("\nEnter first Binary Number (8-digits):\n\n")
        bin_str_2 = input("\nEnter second Binary Number (8-digits):\n\n")
        
        result = bin_add(bin_str_1, bin_str_2)

        if result is None:
            print("\nReturning to main menu...\n")
        else:
            print(f"\nAdd two Binary numbers Result: {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")

    elif person == "s":
        bin_str_1 = input("\nEnter first Binary Number (8-digits):\n\n")
        bin_str_2 = input("\nEnter second Binary Number (8-digits):\n\n")
            
        result = bin_sub(bin_str_1, bin_str_2)

        if result is None:
            print("\nReturning to main menu...\n")
        else:
            print(f"\nSubtract two Binary numbers Result: {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")

    elif person == "m":
        bin_str_1 = input("\nEnter first Binary Number:\n\n")
        bin_str_2 = input("\nEnter second Binary Number:\n\n")

        result = bin_mul(bin_str_1, bin_str_2)

        if result is None:
            print("\nReturning to main menu...\n")
        else:
            print(f"\nMultiply two Binary numbers Result: {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")

    elif person == "i":
        bin_str_1 = input("\nEnter first Binary Number:\n\n")
        bin_str_2 = input("\nEnter second Binary Number:\n\n")

        result = bin_div(bin_str_1, bin_str_2)

        if result is None:
            print("\nReturning to main menu...\n")
        else:
            print(f"\nDivide two Binary numbers Result (quotient, remainder): {result}")
            input("\nPress Enter to return to the main menu\n-----------------------------------------")
            print("\nReturning to main menu...\n")

    elif person == "q":
            print("\nGoodbye!")
            break