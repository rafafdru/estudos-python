import math

angulo = float(input('Digite o ângulo em graus: '))

sin = math.sin(math.radians(angulo))
cos = math.cos(math.radians(angulo))
tan = math.tan(math.radians(angulo))

print('O seno do ângulo de {} é {:.2f}'.format(angulo, sin))
print('O cosseno do ângulo de {} é {:.2f}'.format(angulo, cos))
print('A tangente do ângulo de {} é {:.2f}'.format(angulo, tan))
