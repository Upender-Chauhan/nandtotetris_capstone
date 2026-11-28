#!/usr/bin/env python3
"""
Hack Assembler  (Nand to Tetris capstone, Part B)
Student K = 39  ->  K mod 3 = 0  ->  extra feature: save all labels and
variables with their addresses in symbols.txt

Usage:   python assembler.py Box.asm          -> creates Box.hack and symbols.txt
         python assembler.py Pong.asm Max.asm -> several files at once
"""
import os
import sys

# ---------------------------------------------------------------- tables
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}


def predefined_symbols():
    table = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
             "SCREEN": 16384, "KBD": 24576}
    for i in range(16):
        table["R%d" % i] = i
    return table


def clean(line):
    """Remove comments and all whitespace."""
    if "//" in line:
        line = line[:line.index("//")]
    return "".join(line.split())


# ---------------------------------------------------------------- passes
def first_pass(lines, symbols, labels):
    """Remove comments/blank lines, record each (LABEL) -> ROM address."""
    instructions = []
    for raw in lines:
        line = clean(raw)
        if not line:
            continue
        if line.startswith("(") and line.endswith(")"):
            name = line[1:-1]
            symbols[name] = len(instructions)   # address of next instruction
            labels.append(name)
        else:
            instructions.append(line)
    return instructions


def second_pass(instructions, symbols, variables):
    """Translate each instruction to 16 bits. New variables start at RAM 16."""
    next_var = 16
    out = []
    for line in instructions:
        if line[0] == "@":
            sym = line[1:]
            if sym.isdigit():
                value = int(sym)
            else:
                if sym not in symbols:
                    symbols[sym] = next_var
                    variables.append(sym)
                    next_var += 1
                value = symbols[sym]
            out.append(format(value, "016b"))
        else:
            dest, comp, jump = "", line, ""
            if "=" in comp:
                dest, comp = comp.split("=", 1)
            if ";" in comp:
                comp, jump = comp.split(";", 1)
            out.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
    return out


def write_symbols(path, symbols, labels, variables):
    """Extra feature (K mod 3 = 0): save labels and variables with addresses."""
    with open(path, "w") as f:
        f.write("%-20s %-10s %s\n" % ("SYMBOL", "TYPE", "ADDRESS"))
        f.write("-" * 42 + "\n")
        for name in labels:
            f.write("%-20s %-10s %d\n" % (name, "label", symbols[name]))
        for name in variables:
            f.write("%-20s %-10s %d\n" % (name, "variable", symbols[name]))


def assemble(asm_path):
    with open(asm_path) as f:
        lines = f.read().splitlines()

    symbols = predefined_symbols()
    labels, variables = [], []

    instructions = first_pass(lines, symbols, labels)
    binary = second_pass(instructions, symbols, variables)

    base = os.path.splitext(asm_path)[0]
    with open(base + ".hack", "w") as f:
        f.write("\n".join(binary) + "\n")

    sym_path = os.path.join(os.path.dirname(os.path.abspath(asm_path)), "symbols.txt")
    write_symbols(sym_path, symbols, labels, variables)

    print("%s -> %s.hack  (%d instructions, %d labels, %d variables)"
          % (asm_path, base, len(binary), len(labels), len(variables)))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python assembler.py File.asm [File2.asm ...]")
        sys.exit(1)
    for path in sys.argv[1:]:
        assemble(path)
