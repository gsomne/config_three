from uvm import UVM

uvm = UVM()
uvm.mem[10] = 6      # 110
uvm.mem[20] = 3      # 011

program = [
    ("LOAD", 10),
    ("OR", 20),
    ("STORE", 30),
]

uvm.load_program(program)
uvm.run()

print("OR test:", uvm.mem[30])  # 7
