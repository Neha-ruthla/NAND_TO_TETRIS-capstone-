#!/usr/bin/env python3
"""Two-pass assembler for the Hack machine language (Nand2Tetris)."""
import argparse
import re
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010", "D-A":"0010011",
    "D-M":"1010011", "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000", "D|A":"0010101",
    "D|M":"1010101",
}
DEST = {"": "000", "M":"001", "D":"010", "MD":"011",
        "A":"100", "AM":"101", "AD":"110", "AMD":"111"}
JUMP = {"":"000", "JGT":"001", "JEQ":"010", "JGE":"011",
        "JLT":"100", "JNE":"101", "JLE":"110", "JMP":"111"}

def clean_source(path):
    result = []
    for line_no, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            result.append((line_no, re.sub(r"\s+", "", line)))
    return result

def assemble(source_path):
    lines = clean_source(source_path)
    symbols = dict(PREDEFINED)
    rom = 0
    # Pass 1: labels.
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]
            if not label or not re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", label):
                raise ValueError(f"Line {line_no}: invalid label declaration: {line}")
            if label in symbols:
                raise ValueError(f"Line {line_no}: duplicate or reserved label: {label}")
            symbols[label] = rom
        else:
            rom += 1
            if rom > 32768:
                raise ValueError(f"Line {line_no}: program exceeds 32K instructions")

    # Pass 2: instructions and variables.
    output = []
    next_variable = 16
    for line_no, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        if line.startswith("@"):
            token = line[1:]
            if token.isdigit():
                value = int(token)
                if not 0 <= value <= 32767:
                    raise ValueError(f"Line {line_no}: A-instruction value out of range: {token}")
            elif token in symbols:
                value = symbols[token]
            elif re.fullmatch(r"[A-Za-z_.$:][\w.$:]*", token):
                if next_variable > 16383:
                    raise ValueError(f"Line {line_no}: variable address space exhausted")
                value = next_variable
                symbols[token] = value
                next_variable += 1
            else:
                raise ValueError(f"Line {line_no}: invalid symbol: {token}")
            output.append(f"{value:016b}")
        else:
            if line.count("=") > 1 or line.count(";") > 1:
                raise ValueError(f"Line {line_no}: invalid C-instruction: {line}")
            if "=" in line:
                dest, rest = line.split("=", 1)
            else:
                dest, rest = "", line
            if ";" in rest:
                comp, jump = rest.split(";", 1)
            else:
                comp, jump = rest, ""
            if dest not in DEST:
                raise ValueError(f"Line {line_no}: invalid destination: {dest}")
            if comp not in COMP:
                raise ValueError(f"Line {line_no}: invalid computation: {comp}")
            if jump not in JUMP:
                raise ValueError(f"Line {line_no}: invalid jump: {jump}")
            output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
    return output, symbols

def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm source into .hack binary.")
    parser.add_argument("source", help="input .asm file")
    parser.add_argument("-o", "--output", help="output .hack file")
    parser.add_argument("--symbols", default="symbols.txt", help="symbol table output (default: symbols.txt)")
    args = parser.parse_args()
    source = Path(args.source)
    target = Path(args.output) if args.output else source.with_suffix(".hack")
    try:
        machine_code, symbols = assemble(source)
        target.write_text("\n".join(machine_code) + "\n", encoding="utf-8")
        Path(args.symbols).write_text(
            "\n".join(f"{name}={address}" for name, address in sorted(symbols.items(),
                      key=lambda item: (item[1], item[0]))) + "\n", encoding="utf-8")
        print(f"Assembled {source} -> {target} ({len(machine_code)} instructions)")
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
