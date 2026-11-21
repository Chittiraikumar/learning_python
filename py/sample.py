print("=" *40)
print("Python Program output")
print("-" * 40)
print("1. Python - Variables and data types ")
print("-" * 40)
name = "Qwen"
parameters = 8
learning_rate = 0.0001
is_training =True

print(name)
print(parameters)
print(learning_rate)
print(is_training)

print(type(name))
print(type(parameters))
print(type(learning_rate))
print(type(is_training))

print("-" * 40)
print("2. Conditions — if, elif, else")
print("-" * 40)

if parameters <=1:
    print("Small Module")
elif parameters <=8:
    print("Medium size Module")
else:
    print("Large Module")

print("-" * 40)
print("3. Loops — for and while")
print("-" * 40)

print("3.1 for Loops — Print Array")

models = ["Qwen", "Llama", "GPT"]
for model in models:
  print(model)

print("3.2 for Loops — Print 1 to 10 ")

for i in range(1,10, 1):
    print(i, end=", ")
print(" ")

for i in range(10, 0, -1):
    print(i, end=", ")

print(" ")
print("=" * 40)
a=80
b=90
c=a+b
print("Addition of A + B = ",c)

print("======================")