Loops and Iteration (Chapter 5)

REPEATED STEPS

Program:
n=5
(CONDITIONAL STATEMENT) while n>0 :
print(n)
n=n-1
print('Blastoff')
print(n)

n=0
while n>0 :
    print('Lather')
    print('Rinse')
print('Dry off!')

=Dry off!


AN infinite loop:
n=5
while n>0 :
    print('Lather')
    print('Rinse')
print('Dry off!')


Breaking out of a loop
"break statement"

while True:
	line = input ('>')
	if line == 'done' :
		break
	print(line)
print('Done!')


while True:
	line = input ('>')
	if line == '#' :
		continue
	if line == 'done':
		break
	print(line)
print('Done!')

INDEFINITE LOOPS
DEFINITE LOOPS

for i in [5, 4, 3, 2, 1]:
	print(i)
print('Blastoff!')

friends= ['joseph', 'Glenn', 'Sally']
for friend in friends:
	print('happy new year', friend)
print('done')

largest_so_far = -1

print('before', largest_so_far)
for the_num in [3, 41, 12, 9, 74, 15]:
    if the_num > largest_so_far:
        largest_so_far = the_num
    print( largest_so_far, the_num)

print("After", largest_so_far)

zork=0
print('before', zork)
for thing in (9, 41, 12, 3, 74, 15):


COUNTING LOOP
zork = 0
print('before', zork)
for thing in (9, 41, 12, 3, 74, 15):
    zork = zork + 1
print('After', zork)

SUMMING LOOP
zork = 0
print('before', zork)
for thing in (9, 41, 12, 3, 74, 15):
    zork = zork + thing
print('after', zork)

AVERAGE LOOP
sum = 0
count = 0
print('before', sum, count)

for value in (9, 41, 12, 3, 74, 15):
    count = count + 1
    sum = sum + value

print('after sum:', sum, 'count:', count)
print('average:', sum / count)