#loops 

#range() function
    #generates a sequence of numbers, commonly used with loops.
    #range(start, stop, step)


#for loop
#A for loop repeats code for every value in a sequence.

for item in range(2,10,2):
    print(item)

for i in range(2,10):
        print(i)


for i in range(1, 20):  #output(1,2,3,4,5,6)
      if i % 7 == 0:
           break        #break immediatelystops the loop.
      print(i)

for i in range (1,15): #output (1,2,3,4,5,6,8,9,10,11,12,13)
     if i%7 == 0:
        continue       #continue skips the current repetition and moves to the next one
     print(i)



