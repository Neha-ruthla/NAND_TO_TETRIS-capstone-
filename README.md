# NAND to Tetris Capstone – Make the Computer Draw a Box

## 1. Project Overview

This project is a NAND to Tetris Capstone implementation titled **"Make the Computer Draw a Box."**

The objective is to implement a Hack computer system that executes an assembly language program to draw a rectangular box on the screen. The project combines computer architecture, hardware description language (HDL), Hack assembly programming, machine code generation, and assembler development.

The implementation uses a personalized number **K = 10**, which determines the starting screen row, box dimensions, and an additional assembler feature.

## 2. Project Objectives

- Understand the architecture and working of the Hack computer.
- Implement custom Hack hardware components using HDL.
- Understand CPU, memory, and computer integration.
- Develop an assembly program to draw a box on the screen.
- Generate Hack machine code from assembly instructions.
- Implement a Python-based two-pass assembler.
- Understand symbol tables, labels, variables, and address mapping.
- Test assembler functionality and invalid instruction handling.

## 3. Personalized Project Specifications

The project uses the personal number **K = 10**.

| Parameter | Value |
|---|---:|
| Personal Number (K) | 10 |
| Starting Screen Row | 10 |
| Box Height | 20 rows |
| Box Width | 48 pixels |
| Screen Words | 3 words per row |
| Additional Assembler Feature | K mod 3 = 1 |

### Box Width Calculation

Width = 16 × ((K mod 4) + 1)

= 16 × ((10 mod 4) + 1)

= 16 × (2 + 1)

= **48 pixels**

Therefore, the box width is 48 pixels, equivalent to 3 screen words per row.

### Additional Assembler Feature

K mod 3 = 10 mod 3 = 1

The assembler reports the original source line number when an invalid instruction is encountered.

## 4. Project Structure

The repository is organized into two main directories: `capstone` and `tests`.

```text
Nand2Tetris_K10_Project/
│
├── capstone/
│   ├── Box.asm
│   ├── Box.hack
│   ├── CPU.hdl
│   ├── Computer.hdl
│   ├── Memory.hdl
│   ├── assembler.py
│   └── symbols.txt
│
├── tests/
│   ├── Assembler_Smoke_Test.asm
│   ├── Assembler_Smoke_Test.hack
│   ├── Invalid_Instruction_Test.asm
│   └── smoke_symbols.txt
│
└── README.md
```

## 5. Description of Project Files

### capstone/

| File | Description |
|---|---|
| `Box.asm` | Hack assembly source program for drawing the box. |
| `Box.hack` | Machine code generated from the assembly program. |
| `CPU.hdl` | Custom Hack CPU hardware implementation. |
| `Computer.hdl` | Top-level Hack computer implementation. |
| `Memory.hdl` | Memory hardware implementation. |
| `assembler.py` | Python-based assembler for translating Hack assembly into machine code. |
| `symbols.txt` | Symbol information used by the project. |

### tests/

| File | Description |
|---|---|
| `Assembler_Smoke_Test.asm` | Assembly input for basic assembler testing. |
| `Assembler_Smoke_Test.hack` | Expected machine code output for the smoke test. |
| `Invalid_Instruction_Test.asm` | Test input for checking invalid instruction handling. |
| `smoke_symbols.txt` | Symbol information used for smoke testing. |

## 6. Hardware Implementation

The project includes custom Hack hardware components:

- **CPU:** Executes instructions and controls computer operations.
- **Memory:** Provides the memory interface required by the computer.
- **Computer:** Integrates the CPU and memory components into the Hack computer system.

These HDL files demonstrate the organization and interaction of the main hardware components.

## 7. Assembly Program and Machine Code

The `Box.asm` file contains the assembly language program used for the box-drawing task.

The corresponding `Box.hack` file contains its machine code representation.

The program uses the Hack computer's memory-mapped screen to perform the drawing operation according to the personalized dimensions.

## 8. Python-Based Assembler

The project includes a Python-based assembler implemented in `assembler.py`.

The assembler translates Hack assembly instructions into 16-bit binary machine instructions.

### Two-Pass Assembler

**Pass 1 – Symbol Table Construction**

- Reads the assembly source.
- Identifies label declarations.
- Records label names and their corresponding ROM addresses.
- Maintains instruction address counting.

**Pass 2 – Machine Code Generation**

- Processes A-instructions and C-instructions.
- Resolves labels and symbols.
- Handles variable address allocation.
- Converts instructions into binary machine code.

### Invalid Instruction Handling

The project also includes an additional assembler feature based on the personalized value K.

Since K mod 3 = 1, invalid instructions report their original source line number to make debugging easier.

## 9. Testing

The `tests` directory contains test files to verify assembler functionality.

The smoke test checks basic assembly translation and symbol handling, while the invalid instruction test checks error detection.

These files provide a way to validate the assembler using separate input and expected output files.

## 10. Concepts Demonstrated

- Digital Computer Architecture
- Hack CPU Architecture
- Memory Organization
- Hardware Description Language (HDL)
- Hack Assembly Language
- Hack Machine Language
- Instruction Set Architecture (ISA)
- A-instructions and C-instructions
- Program Counter and Registers
- Memory-Mapped Screen
- Two-Pass Assembler
- Symbol Table Construction
- ROM and RAM Address Mapping
- Machine Code Generation

## 11. Tools and Technologies

- Python
- Hack Assembly Language
- Hack Machine Language
- Hardware Description Language (HDL)
- Nand2Tetris Hardware Simulator
- Nand2Tetris CPU Emulator
- Visual Studio Code
- Git and GitHub

## 12. Learning Outcomes

Through this capstone project, the implementation demonstrates practical understanding of computer architecture and low-level programming.

The key learning outcomes include:

- Understanding the internal organization of a Hack computer.
- Learning how CPU and memory components interact.
- Understanding instruction execution and machine code representation.
- Implementing hardware components using HDL.
- Developing a Python-based assembler.
- Understanding symbol resolution and address allocation.
- Testing assembler functionality and handling invalid instructions.
- Exploring how memory-mapped screen operations produce graphical output.

## 13. Conclusion

The NAND to Tetris Capstone project demonstrates the connection between hardware architecture and software execution through a practical box-drawing task.

By combining custom Hack hardware components, assembly programming, machine code generation, and Python-based assembler development, the project provides hands-on experience with the fundamental concepts of computer organization and low-level programming.

## 14. Author

**Neha**  
B.Tech – Computer Science and Engineering (AI & ML)

## 15. Reference

[Nand2Tetris – The Elements of Computing Systems](https://www.nand2tetris.org/)
