#for i in range(0, 50, 2):
#    if(i % 2 == 0):
#        print(i)
#    else:
#        break
contadora = 0
for i in range(2, 52, +2):
    print(i, end = ' ')
    contadora += 1
print(f'\nAcabou! Foram {contadora} números.')
