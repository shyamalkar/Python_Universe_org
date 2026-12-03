#What is Arithmetic ?
#Arithmetic operators means Operators for performing mathematical operations on numbers.


a_input = int(input("Enter a number:"))
b_input = int(input("Enter 2nd number:"))

print("Addition is:", a_input + b_input) # addition , it is used for addition  .

print("Subtraction is :", a_input - b_input) # subtraction, it is used for subtraction .

print("Multiplication is :",a_input * b_input) # Multiplication, it is used for multiplication.


print("10 + 2 = ", a_input + b_input) # addition 
print("10 - 2 = ",a_input - b_input) # subtraction
print("10 * 2 = ",a_input * b_input) # Multiplication

print("10 / 2 = ",a_input / b_input) # division , # it's always return float number result, even if the  result is a whole number. if anyone don't want to got result in 0.5 then they can use only // for single number output . 
print("float number only convert to int 10 // 2 = ", a_input // b_input) #floor division means, The integer part of the quotient. and it also give int full number not a float number.

print("% help us to measure the reminder.", a_input % b_input) # modulus (%) quotient, Quotient and remainder ,It help us to measure it is a odd or a even number ?  and It always shows the remainder.
#        5
#     --------
#   2 ) 10
#       10
   #   ----
    #    0  # That's why the output is 0 
print('Output should be 100 :- ',a_input ** b_input) # Exponent use for multiply the oposite number . help of using double star. 

# Why output is 100 ? Reson was 10 * 10 = 100 , because first number always multiply by second number , second number is 2 so that's why , double 10 . 

# Why output is 1000 ? Reson of 10 * 10 * 10 = 1000 
