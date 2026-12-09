import numpy as np
import matplotlib.pyplot as plt

def calculate(x,w,b):
    
    m=len(x)
    f_wb=np.zeros(m)
    for i in range(m):
        f_wb[i]=w*x[i]+b
    return f_wb


area=np.array([800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700,
        1800, 1900, 2000, 2100, 2200, 2300, 2400, 2500, 2600, 2700,
        2800, 2900, 3000, 3100, 3200, 3300, 3400, 3500, 3600, 3800])
price=np.array([25, 35, 42, 48, 65, 55, 78, 60, 85, 92,
         80, 105, 110, 125, 95, 130, 140, 145, 155, 130,
         170, 175, 190, 195, 165, 210, 220, 230, 240, 260])
f_wb=calculate(area,0.08,-50)
plt.scatter(area,price,marker='x',c='r',label='actual pricing')
plt.xlabel("Area in sq feet")
plt.ylabel("Price in 100,000 rs")
plt.title("Area vs Pricing model")
plt.plot(area,f_wb,c='b',label='our prediction')
plt.legend()
plt.show()

