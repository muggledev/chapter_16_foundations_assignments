

def bin_inverse(bin_str):
    if len(bin_str) != 8 or not all(x in "01" for x in bin_str):
        print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
        return None
    
    result = []
    
    # Step 1: Invert the binary digits using for loop
    for i in range(len(bin_str) - 1, -1, -1):
        bin_2 = int(bin_str[i])

        if bin_2 == 0:
            result.append('1')
        elif bin_2 == 1:
            result.append('0')

    # Step 2: Add 1 to the inverted binary (two's complement)
    carry = 1
    final_result = []
    
    # Step 3: Perform the addition with carry
    for x in result:
        bit_1 = int(x)
        bit_2 = carry
        
        total = bit_1 + bit_2
        
        if total == 0:
            final_result.append('0')
            carry = 0
        elif total == 1:
            final_result.append('1')
            carry = 0
        elif total == 2:
            final_result.append('0')
            carry = 1
        elif total == 3:
            final_result.append('1')
            carry = 1

    # If there is a carry left, append it
    if carry:
        final_result.append('1')
    
    # Reverse the final result as we were appending from right to left
    final_result.reverse()

    return ''.join(final_result)


bin_str = input("\nEnter Binary Number (8 digits):\n\n")
result = bin_inverse(bin_str)
if result:
    print(f"\nYour inverse binary number (two's complement) is: {result}\n")



