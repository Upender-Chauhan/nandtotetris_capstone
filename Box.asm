// Box.asm  -  Capstone Part C,  K = 39
// While any key is pressed a black box is drawn; when released it disappears.
//
//   start row  = K               = 39
//   height     = 20 rows         -> rows 39..58
//   width      = 16*((K mod 4)+1)= 16*((39 mod 4)+1) = 16*4 = 64 pixels = 4 words
//   start addr = SCREEN + 32*39  = 16384 + 1248 = 17632
//   after each row of 4 words, jump to next row: +32-4 = +28

(LOOP)
    @KBD
    D=M
    @PRESSED
    D;JNE           // key pressed -> black
    @color
    M=0             // no key -> white (erase box)
    @PAINT
    0;JMP
(PRESSED)
    @color
    M=-1            // all 16 bits set = black
(PAINT)
    @17632          // SCREEN + 32*39
    D=A
    @addr
    M=D
    @20             // 20 rows
    D=A
    @rows
    M=D
(ROWLOOP)
    @4              // 4 words per row = 64 pixels
    D=A
    @cols
    M=D
(COLLOOP)
    @color
    D=M
    @addr
    A=M
    M=D             // RAM[addr] = color
    @addr
    M=M+1
    @cols
    M=M-1
    D=M
    @COLLOOP
    D;JGT
    @28             // 32 - 4 : jump to start of next row
    D=A
    @addr
    M=D+M
    @rows
    M=M-1
    D=M
    @ROWLOOP
    D;JGT
    @LOOP
    0;JMP
