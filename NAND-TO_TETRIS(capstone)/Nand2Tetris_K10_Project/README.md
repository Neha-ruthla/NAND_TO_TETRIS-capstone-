# NAND to Tetris Capstone — Make the Computer Draw a Box

Personal number K = 10 (the last two digits supplied by the student).
- Starting screen row: 10
- Height: 20 rows
- Width: 16 × ((10 mod 4) + 1) = 48 pixels = 3 screen words
- Assembler extra feature: K mod 3 = 1, so invalid instructions report the original source line number.

## Files
- `capstone/CPU.hdl`, `Memory.hdl`, `Computer.hdl`: custom Hack computer chips.
- `capstone/assembler.py`: two-pass Hack assembler with predefined symbols, labels, variables and line-numbered errors.
- `capstone/Box.asm`: draws/clears the personalized rectangle based on keyboard state.
- `capstone/Box.hack`: generated machine code.
- `capstone/symbols.txt`: generated symbol table.
- `tests/`: put official Nand2Tetris test scripts and compare files here.
- `screenshots/`: save genuine screenshots of your simulator test results here.
- `report/`: report outline.

## Run the assembler
From the project root:
```bash
python capstone/assembler.py capstone/Box.asm -o capstone/Box.hack --symbols capstone/symbols.txt
```

## Important testing notes
Use the official Nand2Tetris tools and official test files (`CPU.tst`, `Memory.tst`,
`Computer.tst`, and the assembler sample programs Add, Max, Rect and Pong).
Copy official test files into `tests/` if you want to keep them with this project.
Run the HDL chips in HardwareSimulator. Run the assembler against the official
sample `.asm` programs and compare the generated `.hack` files with the official
expected output. Do not claim tests passed until you have run them in your environment.

For the box demo, load the Computer chip with the ROM contents from `Box.hack`
using the HardwareSimulator/CPU emulator workflow used in your course. Hold a key
to draw the box; release it to clear the rectangle.
