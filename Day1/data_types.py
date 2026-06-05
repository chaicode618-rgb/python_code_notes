### Topic Data Types

##  Numeric data type 

## integer (whol numbers without decimal number)

a = 40
b = 50

print(a,b)
print("\n")

## float (numbers with decimals)
kd_ratio = 3.80

print(kd_ratio)
print("\n")

## string type
# description: It is also write in a single or double qoute

name = "suraj"
last = "kumar"

print(name,last)

## You can connect two string with + function
## like this

channel_name = "vortex"
number = "ten"
full_name = "full name: channel_name + " " + number"
print(full_name)
print("\n")

## Boolean >> data type

## It bassically declare true or false
### Examples


is_gyro_on = True
is_gyro_of = False

print("is gyroscope on (is_gyro_on)")
print("is gyroscope of(is_gyro_of)")
print()


print("-- how to creat a dictionary --")
print("\n")

## you can creat dict with the use of curly bracket {}

### i am giving bgmi example


a = {
    "x": 1, "y": 2
    }
print("Game Details:", a)
print("\n")

Game_info = {
    "Game_name" : "bgmi",
    "catogory"  : "battel royal",
    "total_matches" : 150,
    "kd_ratio" : 3.65,
    "kill" : "15",


}
print("\n")


## tuples


print("Game Details:", Game_info)
print("\n")

tup = ()
print(tup)

# Using String
tup = ('sk', 'For')
print(tup)

# Using List
li = [1, 2, 4, 5, 6]
print(tuple(li))

# Using Built-in Function
tup = tuple('suraj')
print(tup)
print("\n")


## Set data type in python 
set1 = {100,22,33,33}
set2={"mango", "Banana","apple",}
set3={
    "fruit","mango",
    "quintity",54,

}
print(set1,set2,set3)
type=(type(set1,set2,set3))


