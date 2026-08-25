def is_prime(number):
  prime_factors = []
  devisor = 2
  while devisor <= number:
    if number % devisor == 0:
      prime_factors.append(devisor)
      number = number // devisor 
    else:
      devisor += 1
  return prime_factors
print(is_prime(1000))