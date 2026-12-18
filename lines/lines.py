#import sys
#if len(sys.argv) != 2:
   # print("Usage: python lines.py hello.py")    
   # sys.exit(1)
#with open(sys.argv[1], "r") as file:
 #   for line in file:
      #  if line.strip() == "" or line.lstrip().startswith("#"):
         #   continue
          #  count += 1
          #  print(count)

 #.strip() - checks for blank lines
 #.lstrip() - removes spaces at the beginning
 #.startswith('#') - identifies comments



import sys


with open(sys.argv[1], "r") as file:
    count = 0
    for line in file:
        if line.strip() == "" or line.lstrip().startswith('#'):
            continue
        count += 1
    print(count)