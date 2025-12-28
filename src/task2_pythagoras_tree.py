import turtle


def draw_pythagoras_tree(t: turtle.Turtle, length: float, level: int) -> None:
    """
    Recursive function that draws a Pythagoras-like tree.
    """
    if level == 0:
        return

    # draw trunk
    t.forward(length)

    # left branch
    t.left(45)
    draw_pythagoras_tree(t, length * 0.7, level - 1)

    # right branch
    t.right(90)
    draw_pythagoras_tree(t, length * 0.7, level - 1)

    # return to original direction and position
    t.left(45)
    t.backward(length)


def get_recursion_level() -> int:
    """
    Ask user for recursion level with validation.
    """
    while True:
        try:
            level = int(input("Enter recursion level (1–7 recommended): "))
            if level < 0:
                raise ValueError
            return level
        except ValueError:
            print("Please enter a non-negative integer.")


def main() -> None:
    print("=== Task 2: Pythagoras Tree (Recursion) ===")

    level = get_recursion_level()

    screen = turtle.Screen()
    screen.title("Pythagoras Tree (Recursive Fractal)")

    t = turtle.Turtle()
    t.speed(0)
    t.pensize(2)
    t.color("brown")

    # initial position
    t.penup()
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    draw_pythagoras_tree(t, length=120, level=level)

    t.hideturtle()
    screen.mainloop()


if __name__ == "__main__":
    main()