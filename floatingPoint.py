num = 13.25

# Integer and fraction
integer_part = int(num)
fraction_part = num - integer_part

# Integer to binary
binary_int = ""

while integer_part > 0:

    rem = integer_part % 2
    binary_int = str(rem) + binary_int

    integer_part = integer_part // 2

# Fraction to binary
binary_frac = ""

for i in range(5):

    fraction_part *= 2

    bit = int(fraction_part)

    binary_frac += str(bit)

    fraction_part -= bit

# Full binary
binary = binary_int + "." + binary_frac

print("Binary =", binary)

# Normalize
shift = len(binary_int) - 1

mantissa = binary_int[1:] + binary_frac

print("Normalized Form:")
print(f"1.{mantissa} * 2^{shift}")