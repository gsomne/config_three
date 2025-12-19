from assembler import assemble
from uvm import UVM

uvm = UVM()

v1 = [5, 12, 7, 3, 10, 6, 9]
v2 = [2, 8, 1, 4, 5, 3, 12]

v1_base = 100
v2_base = 200

# загрузка в память
for i in range(7):
    uvm.mem[v1_base + i] = v1[i]
    uvm.mem[v2_base + i] = v2[i]

# ассемблерный код
asm = []
for i in range(7):
    asm += [
        f"LOAD {v2_base + i}",
        f"OR {v1_base + i}",
        f"STORE {v2_base + i}",
    ]

program = assemble(asm)
uvm.load_program(program)
uvm.run()

print("Результат:")
for i in range(7):
    print(uvm.mem[v2_base + i], end=" ")
print()
