# Test program for matrix_selection_sort.s: sorts each row and prints it.
        .data
matrix: .half 3, 1, 2, -5, 0, 7, 4, 4, 9, 8, 7, 6    # 3 rows and 4 columns
space:  .asciiz " "
line:   .asciiz "\n"

        .text
        .globl main
main:   li   $s5, 0                 # row
rows:   beq  $s5, 3, done
        la   $a0, matrix
        li   $a1, 4
        move $a2, $s5
        jal  bucle2
        li   $s6, 0                 # column
cols:   beq  $s6, 4, end_row
        mul  $t0, $s5, 4
        add  $t0, $t0, $s6
        sll  $t0, $t0, 1
        lh   $a0, matrix($t0)
        li   $v0, 1
        syscall
        la   $a0, space
        li   $v0, 4
        syscall
        addi $s6, $s6, 1
        j    cols
end_row:
        la   $a0, line
        li   $v0, 4
        syscall
        addi $s5, $s5, 1
        j    rows
done:   li   $v0, 10
        syscall
