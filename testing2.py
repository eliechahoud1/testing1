# Import the math module for mathematical operations
import math

def draw_square(length_of_side):
    """
    This function draws a filled square composed of asterisk (*) characters.
    The length of the sides of the square is specified by the user.
    
    Parameters:
    length_of_side (int): The length of each side of the square.
    
    Returns:
    None
    """
    for current_row in range(length_of_side):
        row_string = ""
        for current_column in range(length_of_side):
            row_string += "*"
        print(row_string)

def draw_circle(diameter_of_circle):
    """
    This function draws an approximate ASCII representation of a circle using asterisks.
    It uses the midpoint circle algorithm to determine which characters fall on the boundary.
    
    Parameters:
    diameter_of_circle (int): The diameter of the circle to be drawn.
    
    Returns:
    None
    """
    radius = diameter_of_circle / 2.0  # Compute the radius
    for vertical_position in range(diameter_of_circle):
        row_string = ""
        for horizontal_position in range(diameter_of_circle):
            # Calculate horizontal and vertical distances from the center
            horizontal_distance = horizontal_position - radius + 0.5
            vertical_distance = vertical_position - radius + 0.5
            # Compute the Euclidean distance from the center
            distance_to_center = math.sqrt(horizontal_distance**2 + vertical_distance**2)
            # Print '*' if the point lies close to the circle boundary
            if abs(distance_to_center - radius) < 0.7:
                row_string += "*"
            else:
                row_string += " "
        print(row_string)

def draw_square_inside_circle(length_of_square_side):
    """
    This function draws a square positioned inside a circle.
    The square is drawn using asterisks, and it is centered within the circle boundary.
    
    Parameters:
    length_of_square_side (int): The length of the side of the square to be placed inside the circle.
    
    Returns:
    None
    """
    # Determine appropriate diameter of the circle to fully enclose the square
    circle_diameter = length_of_square_side + 2
    circle_radius = circle_diameter / 2.0
    circle_center = circle_radius - 0.5

    for vertical_index in range(circle_diameter):
        line_output = ""
        for horizontal_index in range(circle_diameter):
            # Compute distance from the center of the circle
            delta_x = horizontal_index - circle_center
            delta_y = vertical_index - circle_center
            euclidean_distance = math.sqrt(delta_x**2 + delta_y**2)

            # Determine if current position falls inside square boundaries
            is_inside_square_x = (circle_center - length_of_square_side / 2 <= horizontal_index <= circle_center + length_of_square_side / 2)
            is_inside_square_y = (circle_center - length_of_square_side / 2 <= vertical_index <= circle_center + length_of_square_side / 2)

            if is_inside_square_x and is_inside_square_y:
                line_output += "*"
            elif abs(euclidean_distance - circle_radius) < 0.6:
                line_output += "*"
            else:
                line_output += " "
        print(line_output)

# Only run the following block if this file is the main program
if __name__ == "__main__":
    print("Drawing a square of side length 5:\n")
    draw_square(5)
    
    print("\nDrawing a circle with diameter 11:\n")
    draw_circle(11)
    
    print("\nDrawing a square inside a circle (square side length = 7):\n")
    draw_square_inside_circle(7)
