# addition part of the calculator assignment: just saving the first code I wrote in case I need it later

# def bin_add():
#     bin_str_1 = input("\nEnter first Binary Number (8-digits):\n\n")
#     bin_str_2 = input("\nEnter second Binary Number (8-digits):\n\n")

#     if len(bin_str_1) != 8 or not all(x in "01" for x in bin_str_1):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
#     elif len(bin_str_2) != 8 or not all(x in "01" for x in bin_str_2):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     bin_num = []
#     for x in bin_str_1, bin_str_2:
#         if x == "0":
#             bin_str_1 + bin_str_2
#             bin_num.append('0')


# **********************************************************
# THIS WAS THE CODE I WROTE FOR THE CALCULATOR ASSIGNMENT THAT TAKES A BINARY NUMBER,
# CONVERTS IT TO A DECIMAL NUMBER, DOES SOME MATH, AND THEN CONVERTS IT BACK TO BINARY.
# I FORGOT THAT THAT'S NOT ALOUD.
# def bin_add():
#     bin_str_1 = input("\nEnter first Binary Number (8-digits):\n\n")

#     if len(bin_str_1) != 8 or not all(x in "01" for x in bin_str_1):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     bin_str_2 = input("\nEnter second Binary Number (8-digits):\n\n")

#     if len(bin_str_2) != 8 or not all(x in "01" for x in bin_str_2):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     dec_1 = 0
#     powers = [128, 64, 32, 16, 8, 4, 2, 1]
#     for index, x in enumerate(bin_str_1):
#         if x == "1":
#             dec_1 += powers[index]

#     dec_2 = 0
#     powers = [128, 64, 32, 16, 8, 4, 2, 1]
#     for index, x in enumerate(bin_str_2):
#         if x == "1":
#             dec_2 += powers[index]
    
    
#     dec_3 = dec_1 + dec_2
    

#     dec_3 = dec_3 % 256
#     box_2 = []
#     pwrs_of_2 = [128, 64, 32, 16, 8, 4, 2, 1]

#     for x in pwrs_of_2:
#         if dec_3 >= x:
#             dec_3 -= x
#             box_2.append('1')
#         else:
#             box_2.append('0')
#     return ''.join(box_2)



# def bin_sub():
#     bin_str_1 = input("\nEnter first Binary Number (8-digits):\n\n")

#     if len(bin_str_1) != 8 or not all(x in "01" for x in bin_str_1):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     bin_str_2 = input("\nEnter second Binary Number (8-digits):\n\n")

#     if len(bin_str_2) != 8 or not all(x in "01" for x in bin_str_2):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     dec_1 = 0
#     powers = [128, 64, 32, 16, 8, 4, 2, 1]
#     for index, x in enumerate(bin_str_1):
#         if x == "1":
#             dec_1 += powers[index]

#     dec_2 = 0
#     powers = [128, 64, 32, 16, 8, 4, 2, 1]
#     for index, x in enumerate(bin_str_2):
#         if x == "1":
#             dec_2 += powers[index]
    
    
#     dec_3 = dec_1 - dec_2
#     if dec_1 < dec_2:
#         return "Error: Negative result"
    

#     box_2 = []
#     pwrs_of_2 = [128, 64, 32, 16, 8, 4, 2, 1]

#     for x in pwrs_of_2:
#         if dec_3 >= x:
#             dec_3 -= x
#             box_2.append('1')
#         else:
#             box_2.append('0')
#     return ''.join(box_2)











# ***************Another way to write the bin_inv assignment, the change is line 128**************

# def bin_inverse(bin_str):
#     if len(bin_str) != 8 or not all(x in "01" for x in bin_str):
#         print("\nInvalid input. Please enter a valid 8-digit binary number.\n")
#         return None
    
#     # Step 1: Invert the binary digits
#     inverted = ['1' if bit == '0' else '0' for bit in bin_str]

#     # Step 2: Add 1 to the inverted binary (two's complement)
#     carry = 1
#     result = []

#     for bit in reversed(inverted):
#         total = int(bit) + carry
#         if total == 0:
#             result.append('0')
#             carry = 0
#         elif total == 1:
#             result.append('1')
#             carry = 0
#         elif total == 2:
#             result.append('0')
#             carry = 1
#         elif total == 3:
#             result.append('1')
#             carry = 1

#     # If there is a carry left, append it
#     if carry:
#         result.append('1')

#     # Reverse the result since we were appending from right to left
#     result.reverse()
    
#     return ''.join(result)


# bin_str = input("\nEnter Binary Number (8 digits):\n\n")
# result = bin_inverse(bin_str)
# if result:
#     print(f"\nYour inverse binary number (two's complement) is: {result}\n")

