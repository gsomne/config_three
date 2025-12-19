class UVM:
    def __init__(self, mem_size=1024):
        self.mem = [0] * mem_size
        self.acc = 0
        self.pc = 0
        self.program = []

    def load_program(self, program):
        self.program = program
        self.pc = 0

    def step(self):
        instr = self.program[self.pc]
        op = instr[0]

        if op == "LOAD_CONST":
            self.acc = instr[1]

        elif op == "LOAD":
            self.acc = self.mem[instr[1]]

        elif op == "STORE":
            self.mem[instr[1]] = self.acc

        elif op == "OR":
            self.acc = self.acc | self.mem[instr[1]]

        self.pc += 1

    def run(self):
        while self.pc < len(self.program):
            self.step()
