# NAND2Tetris Capstone Project – Hack Computer Box Drawing (K10)

## 1. Project Overview

This project is developed as part of the **NAND2Tetris Capstone Project**. It demonstrates the working of the Hack Computer architecture through Hack Assembly Language and hardware description files.

The main objective is to implement a box-drawing program that interacts with the Hack Computer's screen and keyboard. The project also includes an assembler implemented in Python, which translates Hack Assembly instructions into binary machine code.

This project provides practical experience with computer architecture, assembly programming, memory management, CPU operations, and hardware-software interaction.

## 2. Project Objectives

- Understand the internal working of the Hack Computer.
- Implement a box-drawing program using Hack Assembly Language.
- Understand the interaction between the CPU, memory, screen, and keyboard.
- Learn how assembly instructions are translated into binary machine code.
- Implement and understand the role of an assembler.
- Explore HDL files representing computer hardware components.
- Test assembly programs using test files.
- Understand registers, memory addresses, loops, and jump instructions.

## 3. Technologies and Tools Used

| Technology / Tool | Purpose |
|---|---|
| Hack Assembly Language | Writing the box-drawing program |
| Python | Implementing the assembler |
| HDL | Describing hardware components |
| NAND2Tetris Software Suite | Running and testing Hack programs |
| CPU Emulator | Executing Hack machine code |
| Hardware Simulator | Working with hardware description files |
| GitHub | Project storage and version control |

## 4. Project Directory Structure

The project contains the following main files and folders:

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
│   ├── symbols.txt
│   │
│   └── tests/
│       ├── Assembler_Smoke_Test.asm
│       ├── Assembler_Smoke_Test.hack
│       ├── Invalid_Instruction_Test.asm
│       └── smoke_symbols.txt
│
└── README.md
```



## 5. Description of Project Files

### A. Box.asm

This is the main Hack Assembly Language source file.

It contains the instructions used to control the Hack Computer and perform the box-drawing operation.

The program uses:
- Keyboard input
- Screen memory
- Memory pointers
- Registers
- Loop counters
- Conditional and unconditional jump instructions

### B. Box.hack

This file contains the binary machine-code representation of the assembly program.

It is generated from the assembly source and can be loaded into the Hack CPU Emulator for execution.

### C. CPU.hdl

This file describes the CPU hardware component using Hardware Description Language.

The CPU is responsible for executing instructions and performing arithmetic and logical operations.

### D. Computer.hdl

This file describes the overall Hack Computer architecture.

It connects the CPU, memory, and input/output components.

### E. Memory.hdl

This file describes the memory component of the Hack Computer.

Memory stores program data and supports interaction with the computer's screen and keyboard.

### F. assembler.py

This Python file implements the assembler.

An assembler translates Hack Assembly Language instructions into their corresponding 16-bit binary machine-code instructions.

### G. symbols.txt

This file contains symbol-related information used in the assembler project.

### H. tests Folder

The tests folder contains files used for checking assembler functionality.

| File | Purpose |
|---|---|
| `Assembler_Smoke_Test.asm` | Assembly test input |
| `Assembler_Smoke_Test.hack` | Corresponding Hack machine-code test file |
| `Invalid_Instruction_Test.asm` | Test input containing invalid instructions |
| `smoke_symbols.txt` | Symbol-related test data |

## 6. Hack Computer Architecture

The Hack Computer is a 16-bit computer architecture introduced in the NAND2Tetris course.

Important components include:

- **A Register:** Stores an address or a value.
- **D Register:** Stores data and intermediate computational results.
- **Memory (M):** Represents the memory location selected by the A register.
- **CPU:** Executes instructions.
- **Screen:** Displays graphical output.
- **Keyboard:** Provides user input.

### Important Memory Addresses

| Memory Address | Description |
|---|---|
| `16384` | Screen base address |
| `24576` | Keyboard memory-mapped address |

### Screen Specifications

- Screen resolution: 512 × 256 pixels.
- Each memory word represents 16 horizontal pixels.
- Each screen row contains 32 memory words.

## 7. Working Principle of Box Drawing

The box-drawing program works through screen memory manipulation.

1. The program reads keyboard input through the keyboard memory-mapped address.
2. It accesses the screen memory using the screen base address.
3. It uses memory pointers to identify the locations where pixels must be changed.
4. Loop counters control the drawing dimensions.
5. The program writes values into screen memory to draw or erase pixels.
6. Jump instructions control the repetition and termination of operations.

### Pixel Representation

- `M = -1`: Sets all 16 bits of the selected screen word to 1, making the corresponding pixels black.
- `M = 0`: Sets all 16 bits to 0, making the corresponding pixels white.

The repeated execution of these operations creates the rectangular shape on the screen.

## 8. Assembler Working

The assembler converts Hack Assembly Language instructions into binary machine code.

The general process involves:

1. Reading the assembly source file.
2. Processing symbols and labels.
3. Translating A-instructions and C-instructions.
4. Converting instructions into their 16-bit binary representations.
5. Producing the `.hack` machine-code output file.

The Python implementation is available in `assembler.py`.

## 9. Testing

The project includes separate test files in the `tests` directory.

Testing covers:
- Assembly input processing.
- Generation of Hack machine-code output.
- Symbol-related test data.
- Handling of invalid assembly instructions.

The test files help verify the assembler's behaviour with different types of input.

## 10. How to Run the Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/Neha-ruthla/NAND_TO_TETRIS-capstone.git
```

### Step 2: Open the Project

Navigate to the project directory and locate the `Nand2Tetris_K10_Project/capstone/` folder.

### Step 3: Open the Assembly Program

Open `Box.asm` using a text editor or Visual Studio Code.

### Step 4: Generate or Load Machine Code

Use the assembler implementation to translate the assembly source into Hack machine code. The corresponding `Box.hack` file is included in the project.

### Step 5: Run the Program

1. Open the NAND2Tetris CPU Emulator.
2. Load the `Box
