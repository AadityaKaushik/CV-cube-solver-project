from cube_controls import rubix_cube

cube = rubix_cube()
print("Greetings fellow Rubix cube enthusiast! Welcome to the Rubix cube solver.\n")
print("Just so that we're on the same page here, make sure that: -\nI. The centre piece on the top side is WHITE.\nII. The centre piece on the front side is BLUE.\nIII. The colour schemes are as follows: -\n\ta) 1 ---> White\n\tb) 2 ---> Blue\n\tc) 3 ---> Orange\n\td) 4 ---> Yellow\n\te) 5 ---> Green\n\tf) 6 ---> Red.\nIV. Put a space after entering each number.")
cube.set_faces("whi")
cube.set_faces("blu")
cube.set_faces("ora")
cube.set_faces("yel")
cube.set_faces("gre")
cube.set_faces("red")

cube.rig_clockwise()
cube.top_clockwise()
cube.cube_printer()