import math

def calculate_circumference(radius):
  """
  Calculates the circumference of a circle given its radius.

  Args:
    radius: The radius of the circle (can be an integer or a float).

  Returns:
    The circumference of the circle (a float).
  """
  if radius < 0:
    raise ValueError("Radius cannot be negative")
  circumference = 2 * math.pi * radius
  return circumference

# Example Usage:
radius_value = 5
circumference_result = calculate_circumference(radius_value)

print(f"The radius of the circle is: {radius_value}")
print(f"The circumference of the circle is: {circumference_result}")

# Another Example Usage with a float radius:
radius_value_float = 12.5
circumference_result_float = calculate_circumference(radius_value_float)

print(f"\nThe radius of the circle is: {radius_value_float}")
print(f"The circumference of the circle is: {circumference_result_float}")
