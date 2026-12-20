print('')
print("Production Time Analysis")
print('----------------------------------')

def data_input(z, w):
    while True :
        z = input(w)
        try:
            z = float(z)
        except :
            print("Amount is not valid")
            continue
        if z > 0 :
            break
        else :
            print("Can not be zero!")
            continue
    return z

mn_t = 0
mn_tx = "Minimum production time: " 
min_time = data_input(mn_t, mn_tx)

mx_t = 0
mx_tx = "Maximum production time: " 
max_time = data_input(mx_t, mx_tx)

sh_t = 0
sh_tx = "Shift duration: " 
shift_time = data_input(sh_t, sh_tx)

tg = 0
tg_tx = "Production target: " 
target = data_input(tg, tg_tx)

print('')
print('Production Information')
print('----------------------------------')
print( 'Minimum production time: ', min_time, " Miniutes")
print( 'Maximum production time: ', max_time, " Miniutes")
print( 'Shift duration: ', shift_time,  " Miniutes")
print( 'Production target: ', target,  " Pieces")
print('')

expected_time = (min_time + max_time) / 2
variance = ((max_time - min_time) ** 2) / 12
std_dev = variance ** 0.5
capacity = shift_time / expected_time
total_exp = target * expected_time
total_var = target * variance
total_std_dev = total_var ** 0.5
z_score = (shift_time - total_exp) / total_std_dev

from statistics import NormalDist
probability = NormalDist().cdf(z_score)

print('')
print('Production Analysis')
print('----------------------------------')
print(f'Expected production time [per unit]: {expected_time:.2f} Miniutes')
print(f'Variance [per unit]: {variance:.2f}')
print(f'Standard deviation [per unit]: {std_dev:.2f} Miniutes')
print('')
print(f'Expected production time [total]: {total_exp:.2f} Miniutes')
print(f'Variance [total]: {total_var:.2f}')
print(f'Standard deviation [total]: {total_std_dev:.2f} Miniutes')
print('')
print(f'Z score : {z_score:.2f}')
print(f'Probability of Meeting Production Target : {probability * 100:.2f}%')
print('')
   

