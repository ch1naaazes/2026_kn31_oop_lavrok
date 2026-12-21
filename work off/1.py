# Дослідження значень та типів вбудованих констант у Python

print("=== Дослідження вбудованих констант ===")

# 1. Логічні константи
print(f"True:      значення = {True}, тип = {type(True)}")
print(f"False:     значення = {False}, тип = {type(False)}")

# 2. Відсутність значення
print(f"None:      значення = {None}, тип = {type(None)}")

# 3. Спеціальна константа Ellipsis (також можна записати як ...)
print(f"Ellipsis:  значення = {Ellipsis}, тип = {type(Ellipsis)}")

# 4. Прапорець відлагодження
print(f"__debug__: значення = {__debug__}, тип = {type(__debug__)}")