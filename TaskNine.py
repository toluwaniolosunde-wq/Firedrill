for number in range (1,5):
	if number %4==0: 
		print((number**1)+(number**2)+(number**3)+(number**4)+(number**5), end="  ")
for count in range (5,11):
	if count %4==0: 
		print((count**1)+(count**2)+(count**3)+(count**4)+(count**5), end="  ")
		print(",The sum is ",((number**1)+(number**2)+(number**3)+(number**4)+(number**5)) + ((count**1)+(count**2)+(count**3)+(count**4)+(count**5)), end="  ")
		print(",But the square is ", (((number**1)+(number**2)+(number**3)+(number**4)+(number**5)) + ((count**1)+(count**2)+(count**3)+(count**4)+(count**5)))**2, end="  ")