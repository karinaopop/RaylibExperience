import pyray as rl

rl.init_window(800, 450, "Color Picker - Raylib Python")
rl.set_target_fps(60)

red = 255
green = 255
blue = 255

while not rl.window_should_close():

    if rl.is_key_down(rl.KeyboardKey.KEY_Q):
        red -= 2
    if rl.is_key_down(rl.KeyboardKey.KEY_W):
        red += 2

    if rl.is_key_down(rl.KeyboardKey.KEY_A):
        green -= 2
    if rl.is_key_down(rl.KeyboardKey.KEY_S):
        green += 2

    if rl.is_key_down(rl.KeyboardKey.KEY_Z):
        blue -= 2
    if rl.is_key_down(rl.KeyboardKey.KEY_X):
        blue += 2

    red = max(0, min(red, 255))
    green = max(0, min(green, 255))
    blue = max(0, min(blue, 255))

    current_color = rl.Color(red, green, blue, 255)

    hex_color = f"#{red:02X}{green:02X}{blue:02X}"

    rl.begin_drawing()

    rl.clear_background(rl.RAYWHITE)

    rl.draw_text("Color Picker", 30, 25, 35, rl.BLACK)

    rl.draw_rectangle(300, 90, 220, 220, current_color)
    rl.draw_rectangle_lines(300, 90, 220, 220, rl.BLACK)

    rl.draw_text(f"RGB: {red}, {green}, {blue}", 280, 330, 25, rl.DARKGRAY)
    rl.draw_text(f"HEX: {hex_color}", 300, 365, 25, rl.DARKGRAY)

    rl.draw_text("Q/W - RED", 30, 110, 20, rl.RED)
    rl.draw_text("A/S - GREEN", 30, 145, 20, rl.GREEN)
    rl.draw_text("Z/X - BLUE", 30, 180, 20, rl.BLUE)

    rl.end_drawing()

rl.close_window()