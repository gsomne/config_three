def assemble(source_lines):
    program = []

    for line in source_lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        parts = line.split()
        cmd = parts[0]

        if cmd == "LOAD_CONST":
            program.append(("LOAD_CONST", int(parts[1])))

        elif cmd == "LOAD":
            program.append(("LOAD", int(parts[1])))

        elif cmd == "STORE":
            program.append(("STORE", int(parts[1])))

        elif cmd == "OR":
            program.append(("OR", int(parts[1])))

        else:
            raise ValueError(f"Неизвестная команда: {cmd}")

    return program
