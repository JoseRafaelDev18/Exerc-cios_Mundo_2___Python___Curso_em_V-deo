contadora = 0
total = 0
for i in range(1, 501):
    if i % 2 != 0:
        if i % 3 == 0:
            total += i
            contadora += 1
print(f'A soma de todos os {contadora} valores é {total}!')
