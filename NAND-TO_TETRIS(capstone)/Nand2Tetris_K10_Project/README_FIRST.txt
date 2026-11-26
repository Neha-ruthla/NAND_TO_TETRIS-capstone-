NAND TO TETRIS CAPSTONE — K=10

capstone/: CPU.hdl, Memory.hdl, Computer.hdl, assembler.py, Box.asm, Box.hack, symbols.txt
tests/: assembler smoke test and invalid instruction test
documentation/: report template and run guide

Personal values: K=10, start row=10, height=20 rows, width=48 pixels (3 screen words).
Extra feature: K mod 3 = 1, invalid instructions include original source line number.

Windows command to rebuild Box.hack:
py capstone\assembler.py capstone\Box.asm -o capstone\Box.hack --symbols capstone\symbols.txt

Python assembler was run and its output checked for 16-bit binary format. Official HDL
tests and graphical execution still require the official Nand2Tetris tools and must be
run locally before submission.
