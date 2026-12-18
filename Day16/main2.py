import anothermodule
import turtle
print(anothermodule.anothervariable)

# small_obj = turtle.Turtle()

from prettytable import PrettyTable

table = PrettyTable()
print(table)
print(type(table))
table.add_column("PokeManName",["Pikachu","chespin","pidgey","Goldeen","weedle"])
table.add_column("type",["water","grass","forest","light","light"])
table.align = "c"
print(table)

