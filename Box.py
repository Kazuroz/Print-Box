# Fixed Layout
h = 11
w = 11

# Generates rows
for i in range(1, h + 1):
    # Generates columns
    for j in range(1, w + 1):
        # (i == 1) prints the first row
        # (i == h) prints the last row
        # (j == 1) prints the left side
        # (j == w) prints the right side
        if i == 1 or i == h or j == 1 or j == w:
            # end="" to avoid a newline
            print("[ ]", end="")  
        else:
            print("   ", end="")  
    print()  # Goes to the next line
