import numpy as np
from datetime import datetime

# Generate random numbers using numpy
random_array = np.random.randint(1, 100, 5)
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
print(f"[{current_time}] Generated random numbers: {random_array}")
print(f"Execution completed successfully!")
