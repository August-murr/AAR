# Minimum detectable difference, two-proportion z-test, base rate 5%, n=40 per cell, alpha .05 two-sided, power .8.
import math
p0, n, za, zb = 0.05, 40, 1.96, 0.8416
d = (za*math.sqrt(2*p0*(1-p0)/n) + zb*math.sqrt(2*p0*(1-p0)/n + 0) )
# standard unpaired approximation
se = math.sqrt(2*p0*(1-p0)/n)
print("approx MDE (absolute, pooled-SE approx):", round((za+zb)*se, 3))
