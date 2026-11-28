# Capstone: Make the Computer Draw a Box  (K = 39)

K = 39 -> K mod 3 = 0 (extra feature: symbols.txt) | K mod 4 = 3 -> width = 16 x 4 = 64 px (4 words)
Box: starts at row 39, 20 rows tall (rows 39-58), start address = 16384 + 32*39 = 17632.

## Files
| File | Part | Where to run |
|---|---|---|
| CPU.hdl, Memory.hdl, Computer.hdl | A | Nand2Tetris **Hardware Simulator** |
| assembler.py | B | Terminal / VS Code with Python 3 |
| Box.asm, Box.hack | C | Nand2Tetris **CPU Emulator** |

## Part A - Hardware Simulator
1. Open the Hardware Simulator (nand2tetris/tools/HardwareSimulator.bat or .sh).
2. Put CPU.hdl, Memory.hdl, Computer.hdl in the same folder as the official CPU.tst, CPU.cmp,
   Memory.tst, Memory.cmp, ComputerAdd.tst, ComputerMax.tst, ComputerRect.tst (+ .cmp, .asm/.hack).
3. File > Load Chip... choose CPU.hdl, then Load Script CPU.tst, Run. Expect "End of script - Comparison ended successfully". Screenshot.
4. Repeat for Memory.tst, ComputerAdd.tst, ComputerMax.tst, ComputerRect.tst.
5. These files use built-in ALU, Register, PC, RAM16K, Screen, Keyboard, ROM32K. If you built
   your own versions, keep them in the same folder (same names) and the simulator uses yours.
   If one of yours fails, delete it and use the built-in; mention that in the report.

## Part B - Assembler (command line)
    cd capstone
    python assembler.py Box.asm          # creates Box.hack and symbols.txt
    python assembler.py Add.asm Max.asm Rect.asm Pong.asm
Compare with the official assembler (Assembler tool): load Max.asm, translate, save as Max_official.hack,
then   `fc Max.hack Max_official.hack` (Windows)  or  `diff Max.hack Max_official.hack` (Linux/Mac).
No difference = correct. Do it for all four programs.

## Part C - CPU Emulator
1. Run `python assembler.py Box.asm` (your own assembler - not the official one).
2. Open CPU Emulator. File > Load Program > Box.hack.
3. View menu > Screen (set animation to "No animation" or "Program flow" is slow; use "No animation" and press Run).
4. Click the keyboard box, hold any key -> black box (64 px wide, rows 39-58). Release -> disappears. Screenshot while held.

## Report (3-4 pages on ZOSIMA)
Name, roll no, K = 39, box size 64 x 20 px, 5 test screenshots, box screenshot, one paragraph on one mistake you fixed.
(Write your own real mistake, e.g. forgetting that the jump goes to the old A value, or using +32 instead of +28.)

## Viva - key points to be able to explain
- Row r starts at SCREEN + 32*r, so 16384 + 32*39 = 17632.
- 4 words per row, so after the inner loop add 32 - 4 = 28 to move to the next row.
- -1 = 1111111111111111 = 16 black pixels; 0 = white.
- Move box down: change @17632 (add 32 per row). Wider box: change @4 (and @28 to 32 - width_in_words).
- Two passes: pass 1 records labels (ROM address of next instruction); pass 2 translates and assigns variables from RAM 16.
- To change K: start = 16384 + 32*K, width words = (K mod 4) + 1, offset = 32 - width words.
