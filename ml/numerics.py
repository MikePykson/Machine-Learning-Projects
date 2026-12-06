import numpy as np

def validate_number(value, allow_zero=False,positive=True):
    if isinstance(value, bool) or not isinstance(value, (int, float, np.number)):
        try:
            new = float(value)
            return True, new
        except ValueError, TypeError:
            return False, f"Not a number, type {value.__class__}"
    if np.isnan(value) or np.isinf(value):
        return False, "Not a finite number"
    if value < 0 or (value == 0 and not allow_zero):
        if positive:
            return False, "Must be positive"
    return True, value

def require_number(x,allow_zero=False,positive=True):
    if isinstance(x,list):
        nums = []
        for number in x:
            a,_ = validate_number(number,allow_zero,positive)
            if not a:
                raise ValueError(f"{number}, {_}")
            else:
                nums.append(number)

        return nums
    else:
        a, _ = validate_number(x, allow_zero,positive)
        if not a:
            raise ValueError(f"{x}, {_}")
        return _
import math

def sigmoid(x):
  try:
      return 1 / (1 + math.exp(-x))
  except OverflowError:
      return 0

