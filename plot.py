import numpy as np
import matplotlib.pyplot as plt             
#область определения
x = np.linspace(0,15,1000)       
#функция           
y = x**3 + x**2 + x - 4     
#график                   
plt.plot(x, y)         
#рисуем его                     
plt.show()          