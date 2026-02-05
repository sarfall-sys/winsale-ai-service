import numpy as np
def simple_model(data):
    
    if len(data) == 0:
        return 0
    
    #avergae
    window = min(3,len(data))
    
    return  round(np.mean(data[-window:]))
    
